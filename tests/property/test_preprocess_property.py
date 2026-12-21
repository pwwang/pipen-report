"""Property tests for preprocessing and path utility invariants."""

from __future__ import annotations

import asyncio
import json
import math
import re
from pathlib import Path

from hypothesis import HealthCheck, given, settings, strategies as st
from panpath import PanPath
from PIL import Image

import pipen_report.utils as report_utils
from pipen_report.utils import (
    a_copy_all,
    cache_fun,
    get_cloudpath,
    get_fspath,
)
from pipen_report.preprocess import (
    RELPATH_TAGS,
    TAG_RE,
    _cached_assets_present,
    _path_to_url,
    _preprocess_relpath_tag,
    preprocess,
)
from pipen_report.filters import render_component

SETTINGS = settings(max_examples=50, deadline=None, database=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
DEFAULT_CACHE = "/tmp/pipen-report-cache"


def _run(coro):
    return asyncio.run(coro)


def _run_meta(tmp_path, *, workdir=None, outdir=None, mounted_outdir=None, mounted_workdir=None):
    return {
        "outdir": outdir if outdir is not None else PanPath(tmp_path / "REPORTS"),
        "workdir": workdir if workdir is not None else PanPath(tmp_path / "workdir"),
        "mounted_outdir": mounted_outdir,
        "mounted_workdir": mounted_workdir,
    }


@given(x=st.one_of(st.integers(), st.text(max_size=8), st.lists(st.integers(), max_size=3)))
@SETTINGS
def test_cache_fun_validator_and_cached_assets(tmp_path, monkeypatch, x):
    cache_dir = tmp_path / "cache"
    cache_dir.mkdir(exist_ok=True)
    monkeypatch.setattr(report_utils, "gettempdir", lambda: str(cache_dir))
    for p in cache_dir.glob("*"):
        p.unlink()

    calls = 0

    @cache_fun(validator=lambda result, value: True)
    async def accepted(value):
        nonlocal calls
        calls += 1
        return value

    assert _run(accepted(x)) == x
    assert _run(accepted(x)) == x
    assert calls == 1

    calls2 = 0
    verdicts = iter([False, True, True])

    @cache_fun(validator=lambda result, value: next(verdicts))
    async def invalidated(value):
        nonlocal calls2
        calls2 += 1
        return {"value": value, "calls": calls2}

    first = _run(invalidated(x))
    second = _run(invalidated(x))
    third = _run(invalidated(x))
    assert calls2 == 2
    assert first != second
    assert second == third

    # _cached_assets_present mirrors cached asset references against outdir.
    outdir = tmp_path / "out"
    data_dir = outdir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    for p in data_dir.glob("*"):
        p.unlink()
    names = [f"pic{i}.deadbeef.txt" for i in range(3)]
    for i, name in enumerate(names):
        if i % 2 == 0:
            (data_dir / name).write_text("x")
    pages = ["".join(f'<img src="data/{n}" />' for n in names)]
    result = _run(
        _cached_assets_present(
            (pages, []),
            "",
            {"outdir": PanPath(outdir)},
        )
    )
    assert result is False
    (data_dir / names[1]).write_text("x")
    result = _run(
        _cached_assets_present(
            (pages, []),
            "",
            {"outdir": PanPath(outdir)},
        )
    )
    assert result is True


@given(content=st.binary(max_size=40))
@SETTINGS
def test_a_copy_all_resolves_missing_cached_source(tmp_path, monkeypatch, content):
    cachedir = tmp_path / "cachedir"
    real = tmp_path / "real_source.txt"
    real.write_bytes(content)
    missing = cachedir / "gs" / "bucket" / "source.txt"
    dst = tmp_path / "dest.txt"
    seen = {}

    def fake_get_cloudpath(path, cd):
        seen["path"] = str(path)
        seen["cachedir"] = str(cd)
        return PanPath(real)

    monkeypatch.setattr(report_utils, "get_cloudpath", fake_get_cloudpath)
    _run(a_copy_all(PanPath(missing), PanPath(dst), str(cachedir)))
    assert dst.read_bytes() == content
    assert seen == {"path": str(missing), "cachedir": str(cachedir)}
    cloud = "gs://bucket/dir/source.txt"
    fs = get_fspath(PanPath(cloud), str(cachedir))
    assert str(get_cloudpath(PanPath(fs), str(cachedir))) == cloud


@given(
    rel=st.lists(
        st.from_regex(r"[a-z]{1,5}\.[a-z]{1,3}", fullmatch=True),
        min_size=1,
        max_size=3,
    )
)
@SETTINGS
def test_path_to_url_silent(tmp_path, capsys, rel):
    path = "/".join(part for part in rel)
    meta = _run_meta(tmp_path)
    capsys.readouterr()
    url, capath = _run(_path_to_url(path, meta, "TAG", DEFAULT_CACHE, lambda *a: None))
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""
    assert url == path
    assert str(capath) == path


@given(
    scheme=st.sampled_from(["http://", "https://", "data:", "mailto:", "ftp://"]),
    tail=st.from_regex(r"[A-Za-z0-9._~:/?#@!$&'()*+,;=-]{0,20}", fullmatch=True),
)
@SETTINGS
def test_path_to_url_urls_unchanged(tmp_path, scheme, tail):
    url_in = scheme + tail
    meta = _run_meta(tmp_path)
    url, capath = _run(
        _path_to_url(url_in, meta, "TAG", DEFAULT_CACHE, lambda *a: None)
    )
    assert url == url_in
    assert str(capath) == url_in


@given(
    stem=st.from_regex(r"[a-z][a-z0-9_]{0,8}", fullmatch=True),
    content=st.binary(max_size=30),
)
@SETTINGS
def test_path_to_url_returns_content_path_and_copies(tmp_path, stem, content):
    base = tmp_path / "base"
    outdir = PanPath(base / "REPORTS")
    workdir = PanPath(base / "workdir")
    meta = _run_meta(tmp_path, outdir=outdir, workdir=workdir)
    external = tmp_path / "external" / f"{stem}.dat"
    external.parent.mkdir(parents=True, exist_ok=True)
    external.write_bytes(content)
    result = _run(
        _path_to_url(str(external), meta, "TAG", str(tmp_path / "cache"), lambda *a: None)
    )
    assert isinstance(result, tuple) and len(result) == 2
    url, capath = result
    assert url.startswith("data/")
    dest = outdir.joinpath(url)
    assert dest.is_file()
    assert dest.read_bytes() == content
    assert Path(capath).read_bytes() == content


@given(token=st.from_regex(r"[a-z]{1,8}", fullmatch=True))
@SETTINGS
def test_path_to_url_mounted_preserves_proc_name(tmp_path, token):
    from xqute.path import MountedPath, SpecPath

    root = PanPath(tmp_path) / "mnt"
    # mounted outdir
    m_out = root / ".pipen-P-output"
    s_out = SpecPath("s3://bucket/proj/P-output", mounted=str(m_out))
    proc_export = s_out / "SomeProc"
    basedir = MountedPath(str(m_out / "REPORTS"), spec=s_out / "REPORTS")
    path_out = m_out / "SomeProc" / "someid.some_proc" / f"{token}.png"
    meta_out = {
        "outdir": basedir,
        "workdir": PanPath(tmp_path),
        "mounted_outdir": proc_export.mounted,
        "mounted_workdir": None,
    }
    out, _ = _run(
        _path_to_url(str(path_out), meta_out, "TAG", DEFAULT_CACHE, lambda *a: None)
    )
    assert out == f"../SomeProc/someid.some_proc/{token}.png"

    # mounted workdir keeps its <proc.name> level too
    m_work = root / ".pipen-P-workdir"
    s_work = SpecPath("s3://bucket/proj/P-workdir", mounted=str(m_work))
    proc_work = s_work / "SomeProc"
    basedir2 = MountedPath(str(m_work / "REPORTS"), spec=s_work / "REPORTS")
    path_work = m_work / "SomeProc" / "someid.some_proc" / f"{token}.png"
    meta_work = {
        "outdir": basedir2,
        "workdir": MountedPath(str(m_work / "REPORTS"), spec=s_work / "REPORTS"),
        "mounted_outdir": None,
        "mounted_workdir": proc_work.mounted,
    }
    out2, _ = _run(
        _path_to_url(str(path_work), meta_work, "TAG", DEFAULT_CACHE, lambda *a: None)
    )
    assert out2 == f"../SomeProc/someid.some_proc/{token}.png"


@given(
    attr_name=st.sampled_from(["title", "data-x", "aria-label", "class"]),
    val=st.text(alphabet="abcXYZ123 _-", max_size=10),
)
@SETTINGS
def test_preprocess_preserves_non_relpath_attributes(tmp_path, attr_name, val):
    tagstr = f'<div {attr_name}="{val}" data-other="ok" />'
    matching = TAG_RE.match(tagstr)
    meta = _run_meta(tmp_path)
    out = _run(
        _preprocess_relpath_tag(
            matching, meta, None, DEFAULT_CACHE, lambda *a, **k: None
        )
    )
    assert out == tagstr


@given(
    tag_attr=st.sampled_from(
        [
            ("a", "href"),
            ("img", "src"),
            ("iframe", "src"),
            ("Image", "src"),
            ("Download", "href"),
        ]
    ),
    val=st.text(alphabet="abc123_-", max_size=8),
)
@SETTINGS
def test_preprocess_empty_attr_value(tmp_path, tag_attr, val):
    tag, attr = tag_attr
    tagstr = f'<{tag} {attr}="" title="{val}" />'
    matching = TAG_RE.match(tagstr)
    meta = _run_meta(tmp_path)
    out = _run(
        _preprocess_relpath_tag(
            matching, meta, None, DEFAULT_CACHE, lambda *a, **k: None
        )
    )
    assert out == tagstr


@given(
    headings=st.lists(
        st.sampled_from(["Same", "α β", "a.b", "x-y", "Title 1"]),
        min_size=1,
        max_size=4,
    ),
    paging=st.sampled_from([1, 2, False]),
)
@SETTINGS
def test_preprocess_heading_anchors_and_paging(tmp_path, headings, paging):
    source = "".join(f"<h1>{h}</h1><p>body-{i}</p>" for i, h in enumerate(headings))
    meta = _run_meta(tmp_path)
    pages, toc = _run(
        preprocess(source, meta, True, paging, None, DEFAULT_CACHE, lambda *a, **k: None)
    )
    n = len(headings)
    expected_pages = 1 if not paging else math.ceil(n / paging)
    assert len(pages) == expected_pages
    assert len(toc) == n
    slugs = [item["slug"] for item in toc]
    assert len(set(slugs)) == n
    all_text = "".join(pages)
    for i, item in enumerate(toc):
        assert item["text"] == headings[i]
        assert f'id="{item["slug"]}"' in all_text
        assert item["children"] == []
        expected_page = 0 if not paging else i // paging
        assert item["page"] == expected_page
        assert headings[i] in pages[expected_page]


@given(
    h2_texts=st.lists(
        st.sampled_from(["Sub A", "B", "αβ"]), min_size=1, max_size=4
    ),
    plain=st.text(alphabet="abcXYZ123 .-", max_size=12),
)
@SETTINGS
def test_preprocess_no_h1_preprocesses_and_preserves_text(tmp_path, h2_texts, plain):
    source = plain + "".join(f"<h2>{t}</h2><p>p{i}</p>" for i, t in enumerate(h2_texts))
    meta = _run_meta(tmp_path)
    pages, toc = _run(
        preprocess(source, meta, True, False, None, DEFAULT_CACHE, lambda *a, **k: None)
    )
    assert len(pages) == 1
    assert toc == []
    assert plain in pages[0]
    ids = []
    for i, text in enumerate(h2_texts):
        slug = f"prt-h2-{i}-"
        assert slug in pages[0]
        ids.append(slug)
    assert len(set(ids)) == len(h2_texts)


@given(
    width=st.integers(1, 60),
    height=st.integers(1, 60),
    stem=st.from_regex(r"[a-z]{1,6}", fullmatch=True),
)
@SETTINGS
def test_image_components_missing_and_valid_dimensions(tmp_path, width, height, stem):
    meta = _run_meta(tmp_path, workdir=PanPath(tmp_path / "workdir"))
    valid = tmp_path / f"{stem}.png"
    Image.new("RGB", (width, height)).save(valid)
    tagstr = f'<Image src="{valid}" />'
    matching = TAG_RE.match(tagstr)
    out = _run(
        _preprocess_relpath_tag(
            matching, meta, None, DEFAULT_CACHE, lambda *a, **k: None
        )
    )
    assert f"width={{{width}}}" in out
    assert f"height={{{height}}}" in out

    missing = tmp_path / f"missing_{stem}.png"
    missing.unlink(missing_ok=True)
    tag_missing = f'<Image src="{missing}" />'
    out_missing = _run(
        _preprocess_relpath_tag(
            TAG_RE.match(tag_missing),
            meta,
            None,
            DEFAULT_CACHE,
            lambda *a, **k: None,
        )
    )
    assert f'src="../missing_{stem}.png"' in out_missing
    assert "width={" not in out_missing and "height={" not in out_missing

    empty = '<Image src="" />'
    out_empty = _run(
        _preprocess_relpath_tag(
            TAG_RE.match(empty), meta, None, DEFAULT_CACHE, lambda *a, **k: None
        )
    )
    assert out_empty == empty

    rendered_missing = render_component(
        {"kind": "img", "src": str(missing)}, job={"index": 0}
    )
    assert "width={" not in rendered_missing
    rendered_valid = render_component(
        {"kind": "img", "src": str(valid)}, job={"index": 0}
    )
    assert re.search(rf"width=\{{\s*{width}\s*\}}", rendered_valid)
    assert re.search(rf"height=\{{\s*{height}\s*\}}", rendered_valid)
