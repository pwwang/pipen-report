"""Property tests for pipen_report.filters invariants."""

from __future__ import annotations

import html
import json
import re
import asyncio
from pathlib import Path

from hypothesis import HealthCheck, given, settings, strategies as st
from panpath import PanPath

from pipen_report.filters import (
    datatable,
    render_component,
    render_job,
    _render_table,
)


SETTINGS = settings(max_examples=50, deadline=None, database=None, suppress_health_check=[HealthCheck.function_scoped_fixture])


def _write_tsv(path: Path, rows, header=None) -> Path:
    lines = []
    if header is not None:
        lines.append("\t".join(header))
    lines.extend("\t".join(str(v) for v in row) for row in rows)
    path.write_text("\n".join(lines) + "\n")
    return path


@given(
    nrows=st.integers(1, 5),
    ncols=st.integers(1, 5),
    values=st.lists(st.integers(-1000, 1000), min_size=1, max_size=25),
)
@SETTINGS
def test_datatable_unnamed_integer_columns_and_id(tmp_path, nrows, ncols, values):
    rows = [
        [values[(i * ncols + j) % len(values)] for j in range(ncols)]
        for i in range(nrows)
    ]
    path = _write_tsv(tmp_path / "data.tsv", rows)
    result = json.loads(
        datatable(
            path,
            sep="\t",
            header=None,
            nrows=nrows,
            ncols=ncols,
        )
    )
    assert len(result) == nrows
    expected_keys = {f"Column{j + 1}" for j in range(ncols)} | {"id"}
    for i, record in enumerate(result):
        assert set(record) == expected_keys
        assert record["id"] == i
        for j in range(ncols):
            assert record[f"Column{j + 1}"] == rows[i][j]


@given(
    nrows_actual=st.integers(1, 5),
    ncols_actual=st.integers(1, 5),
    nrows_req=st.integers(0, 9),
    ncols_req=st.integers(0, 9),
)
@SETTINGS
def test_datatable_nrows_ncols_bounds(
    tmp_path, nrows_actual, ncols_actual, nrows_req, ncols_req
):
    header = [f"c{j}" for j in range(ncols_actual)]
    rows = [
        [i * 10 + j for j in range(ncols_actual)] for i in range(nrows_actual)
    ]
    path = _write_tsv(tmp_path / "data.tsv", rows, header=header)
    result = json.loads(
        datatable(path, sep="\t", nrows=nrows_req, ncols=ncols_req)
    )
    assert len(result) == min(nrows_req, nrows_actual)
    if result:
        assert len(result[0]) == min(ncols_req, ncols_actual) + 1  # + id
        assert set(result[0]) == {
            f"c{j}" for j in range(min(ncols_req, ncols_actual))
        } | {"id"}


@given(
    ncols=st.integers(1, 6),
    suffixes=st.lists(
        st.sampled_from([".", " ", "-", "/", "(", ")", ":", "中文", "_1"]),
        min_size=1,
        max_size=6,
    ),
)
@SETTINGS
def test_datatable_column_names_are_word_sanitized(tmp_path, ncols, suffixes):
    names = [
        f"col{i}" + suffixes[i % len(suffixes)] + str(i)
        for i in range(ncols)
    ]
    rows = [[i + j for i in range(ncols)] for j in range(2)]
    path = _write_tsv(tmp_path / "data.tsv", rows, header=names)
    result = json.loads(datatable(path, sep="\t"))
    assert len(result) == 2
    keys = set(result[0]) - {"id"}
    assert len(keys) == ncols
    assert all(re.fullmatch(r"\w+", key) for key in keys)
    assert all("." not in key for key in keys)
    expected = {re.sub(r"[^\w]+", "_", name) for name in names}
    assert keys == expected
    assert [r["id"] for r in result] == [0, 1]


@given(
    labels=st.lists(
        st.from_regex(r"[ab]{1,3}", fullmatch=True),
        min_size=1,
        max_size=6,
        unique=True,
    ),
)
@SETTINGS
def test_datatable_reset_index_rows(tmp_path, labels):
    rows = [[lbl, idx] for idx, lbl in enumerate(labels)]
    path = _write_tsv(tmp_path / "data.tsv", rows, header=["label", "value"])
    result = json.loads(datatable(path, sep="\t", index_col=0))
    assert len(result) == len(labels)
    for rec, lbl in zip(result, labels):
        assert rec["ROWNAMES"] == lbl
        assert rec["value"] == labels.index(lbl)
        assert rec["id"] == labels.index(lbl)


@given(
    heading=st.text(
        alphabet=st.characters(categories=("L", "N", "P", "S")),
        min_size=1,
        max_size=20,
    )
)
@SETTINGS
def test_render_job_escapes_headings(tmp_path, heading):
    text = heading.replace("#", "x").strip() or "x"
    toc = {text: {text: {text: {"flat": []}}}}
    job = {"outdir": PanPath(tmp_path), "index": 0}
    (tmp_path / "report.json").write_text(json.dumps(toc))
    out = render_job(job, report_file="report.json")
    escaped = html.escape(text)
    assert f"<h1>{escaped}</h1>" in out
    assert f"<h2>{escaped}</h2>" in out
    assert f"<h3>{escaped}</h3>" in out
    if "<" in text or ">" in text:
        assert f"<h1>{text}</h1>" not in out


@given(rel=st.from_regex(r"[a-z][a-z0-9_]{0,8}", fullmatch=True))
@SETTINGS
def test_render_job_uses_outdir_spec_for_relative_report(tmp_path, rel):
    from xqute.path import MountedPath

    local = tmp_path / "local"
    spec = tmp_path / "spec"
    local.mkdir(exist_ok=True)
    spec.mkdir(exist_ok=True)
    toc = {f"Title {rel}": {"sub": {}}}
    (spec / "report.json").write_text(json.dumps(toc))
    outdir = MountedPath(str(local), spec=PanPath(spec))
    out = render_job({"outdir": outdir, "index": 0}, report_file="report.json")
    assert f"<h1>Title {rel}</h1>" in out


@given(rel=st.from_regex(r"[a-z][a-z0-9_]{0,8}", fullmatch=True))
@SETTINGS
def test_render_table_src_is_string(tmp_path, rel):
    csv_path = tmp_path / "data.tsv"
    csv_path.write_text("a\tb\n1\t2\n")
    outdir = PanPath(tmp_path)
    cont = {"data": {"file": str(csv_path)}}
    out = _render_table(cont, {"outdir": outdir, "index": 0}, 0)
    assert f'src="{csv_path}"' in out
    assert 'src={' not in out


@given(rel=st.from_regex(r"[a-z][a-z0-9_]{0,8}", fullmatch=True))
@SETTINGS
def test_render_table_preserves_explicit_src_attr(tmp_path, rel):
    csv_path = tmp_path / "data.tsv"
    csv_path.write_text("a\tb\n1\t2\n")
    outdir = PanPath(tmp_path)
    cont = {"src": f"custom-{rel}", "data": {"file": str(csv_path)}}
    out = _render_table(cont, {"outdir": outdir, "index": 0}, 0)
    assert f'src="custom-{rel}"' in out
