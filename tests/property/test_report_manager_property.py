"""Property tests for ReportManager, plugin hooks and CLI helpers."""

from __future__ import annotations

import asyncio
import json
import os
import shutil
from pathlib import Path
from types import SimpleNamespace

import pytest
from hypothesis import HealthCheck, given, settings, strategies as st
from panpath import PanPath
from pipen.defaults import ProcInputType, ProcOutputType
from pipen_report import cli as cli_mod
from pipen_report import report_manager as rm_mod
from pipen_report import report_plugin as rp_mod
from pipen_report.report_manager import ReportManager

SETTINGS = settings(max_examples=50, deadline=None, database=None, suppress_health_check=[HealthCheck.function_scoped_fixture])


def _run(coro):
    return asyncio.run(coro)


class _SpecObj:
    def __init__(self, spec: str, local: str):
        self.spec = spec
        self.local = local


class _FakeJob:
    def __init__(self, index, input_values, output_values, out_types, in_types):
        self.index = index
        self.input = input_values
        self.output = output_values
        self._output_types = out_types
        self.template_data = {
            "job": {"index": index, "name": f"job{index}"},
            "in": {},
            "in_": {},
            "out": {},
        }
        self._in_types = in_types


class _FakeProc:
    def __init__(self, jobs, in_types):
        self.jobs = jobs
        self.envs = {"E": "1"}
        self.input = SimpleNamespace(type=in_types)


@given(
    indices=st.lists(st.integers(0, 30), unique=True, min_size=2, max_size=6)
)
@SETTINGS
def test_rendering_data_sorts_jobs_by_index(tmp_path, indices):
    manager = ReportManager(
        {"report_nobuild": True},
        tmp_path / "out",
        tmp_path / "work",
        cachedir_for_cloud=str(tmp_path / "cache"),
        page_chat=False,
    )
    in_types = {"v": ProcInputType.VAR}
    jobs = []
    for idx in sorted(indices, reverse=True):
        jobs.append(
            _FakeJob(
                idx,
                {"v": [idx]},
                {},
                {},
                in_types,
            )
        )
    proc = _FakeProc(jobs, in_types)
    data = manager._rendering_data(proc)
    got = [job["index"] for job in data["jobs"]]
    assert got == sorted(indices)
    assert data["job"] == data["jobs"][0]
    assert data["job0"] == data["jobs"][0]
    assert data["job"]["index"] == min(indices)


@given(
    spec=st.from_regex(r"[a-z]{1,6}", fullmatch=True),
    local=st.from_regex(r"[A-Z]{1,6}", fullmatch=True),
    var=st.integers(-100, 100),
)
@SETTINGS
def test_rendering_data_uses_spec_paths(tmp_path, spec, local, var):
    manager = ReportManager(
        {"report_nobuild": True},
        tmp_path / "out",
        tmp_path / "work",
        cachedir_for_cloud=str(tmp_path / "cache"),
        page_chat=False,
    )
    in_types = {
        "var": ProcInputType.VAR,
        "file": ProcInputType.FILE,
        "dir": ProcInputType.DIR,
        "files": ProcInputType.FILES,
        "dirs": ProcInputType.DIRS,
    }
    in_vals = {
        "var": var,
        "file": _SpecObj(f"/spec/{spec}.txt", f"/local/{local}"),
        "dir": _SpecObj(f"/spec/{spec}_dir", f"/local/{local}_dir"),
        "files": [
            _SpecObj(f"/spec/{spec}_a.txt", f"/local/{local}_a"),
            _SpecObj(f"/spec/{spec}_b.txt", f"/local/{local}_b"),
        ],
        "dirs": [_SpecObj(f"/spec/{spec}_d", f"/local/{local}_d")],
    }
    out_types = {"v": ProcOutputType.VAR, "f": ProcOutputType.FILE}
    out_vals = {
        "v": var,
        "f": _SpecObj(f"/spec/{spec}.out", f"/local/{local}.out"),
    }
    job = _FakeJob(0, in_vals, out_vals, out_types, in_types)
    data = manager._rendering_data(_FakeProc([job], in_types))["job"]
    assert data["in"] == data["in_"]
    assert data["in"]["var"] == var
    assert data["in"]["file"] == f"/spec/{spec}.txt"
    assert data["in"]["dir"] == f"/spec/{spec}_dir"
    assert [p.spec for p in []] == []
    assert data["in"]["files"] == [f"/spec/{spec}_a.txt", f"/spec/{spec}_b.txt"]
    assert data["in"]["dirs"] == [f"/spec/{spec}_d"]
    assert data["out"]["v"] == var
    assert data["out"]["f"] == f"/spec/{spec}.out"


def _make_manager(tmp_path, plugin_opts=None, monkeypatch=None):
    opts = {"report_nobuild": True}
    opts.update(plugin_opts or {})
    manager = ReportManager(
        opts,
        tmp_path / "out",
        tmp_path / "work",
        cachedir_for_cloud=str(tmp_path / "cache"),
        page_chat=False,
    )
    src = Path(str(manager.workdir)) / "src"
    src.mkdir(parents=True, exist_ok=True)
    return manager


class _PG:
    def __init__(self, name):
        self.name = name


class _P:
    def __init__(self, name, order, pg=None, has_report=True):
        self.name = name
        self.desc = f"desc-{name}"
        self.plugin_opts = {"report": has_report, "report_order": order}
        self.__meta__ = {"procgroup": pg} if pg is not None else {}


@given(
    items=st.lists(
        st.tuples(
            st.integers(0, 3),
            st.sampled_from([None, "g1", "g2"]),
            st.booleans(),
        ),
        min_size=2,
        max_size=6,
    )
)
@SETTINGS
def test_init_pipeline_data_orders_entries_and_groups(tmp_path, monkeypatch, items):
    monkeypatch.setattr(
        rm_mod, "desc_from_docstring", lambda obj, base: "group-desc"
    )
    manager = _make_manager(tmp_path)
    groups = {name: _PG(name) for name in ("g1", "g2")}
    procs = []
    raw_order = {}
    for i, (order, gname, has_report) in enumerate(items):
        pg = groups.get(gname)
        proc = _P(f"p{i}", order, pg=pg, has_report=has_report)
        procs.append(proc)
        raw_order[proc.name] = order * 1000 + i
    fake_pipen = SimpleNamespace(name="pipe", desc="pdesc", procs=procs)
    _run(manager.init_pipeline_data(fake_pipen))
    entries = manager.pipeline_data["entries"]
    assert [e["order"] for e in entries] == sorted(e["order"] for e in entries)
    seen = []
    for entry in entries:
        if "procs" in entry:
            names = [p["name"] for p in entry["procs"]]
            assert all(n in raw_order for n in names)
            expected_group_order = min(raw_order[n] for n in names)
            assert entry["order"] == expected_group_order
            seen.extend(names)
        else:
            assert entry["name"] in raw_order
            assert entry["order"] == raw_order[entry["name"]]
            seen.append(entry["name"])
    expected_names = [
        p.name for p in procs if p.plugin_opts.get("report")
    ]
    assert sorted(seen) == sorted(expected_names)
    assert len(seen) == len(set(seen))


@given(
    order1=st.integers(0, 3),
    order2=st.integers(0, 3),
    group=st.sampled_from([None, "g1", "g2"]),
)
@SETTINGS
def test_init_pipeline_data_rewrites_only_on_change(tmp_path, monkeypatch, order1, order2, group):
    monkeypatch.setattr(
        rm_mod, "desc_from_docstring", lambda obj, base: "group-desc"
    )
    manager = _make_manager(tmp_path)
    pg = _PG(group) if group else None
    proc = _P("p0", order1, pg=pg)
    fake_pipen = SimpleNamespace(name="pipe", desc="pdesc", procs=[proc])
    _run(manager.init_pipeline_data(fake_pipen))
    datafile = Path(str(manager.workdir)) / "src" / "init_data.json"
    old_time = 1_000_000_000
    os.utime(datafile, (old_time, old_time))
    before = datafile.read_text()
    _run(manager.init_pipeline_data(fake_pipen))
    assert datafile.read_text() == before
    assert datafile.stat().st_mtime_ns == int(old_time * 1_000_000_000)

    proc.plugin_opts["report_order"] = order2 + 4
    _run(manager.init_pipeline_data(fake_pipen))
    assert datafile.stat().st_mtime_ns != int(old_time * 1_000_000_000)
    assert datafile.read_text() != before


class _FakeUlogger:
    def __init__(self):
        self.infos = []
        self.warnings = []
        self.errors = []
        self.debugs = []

    def info(self, msg, *a, **k):
        self.infos.append(msg)

    def warning(self, msg, *a, **k):
        self.warnings.append(msg)

    def error(self, msg, *a, **k):
        self.errors.append(msg)

    def debug(self, msg, *a, **k):
        self.debugs.append(msg)


class _FakeStream:
    def __init__(self, lines):
        self._lines = [l if isinstance(l, bytes) else l.encode() for l in lines]
        self._i = 0

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self._i >= len(self._lines):
            raise StopAsyncIteration
        line = self._lines[self._i]
        self._i += 1
        return line


class _FakeSubproc:
    def __init__(self, lines, ret=0):
        self.stdout = _FakeStream(lines)
        self.ret = ret
        self.terminated = False

    async def wait(self):
        return self.ret

    def terminate(self):
        self.terminated = True

    def kill(self):
        pass


def _patch_subproc(monkeypatch, lines, calls):
    async def fake_exec(*args, **kwargs):
        calls.append(list(args))
        return _FakeSubproc(lines)

    monkeypatch.setattr(rm_mod.asyncio, "create_subprocess_exec", fake_exec)


@given(
    group=st.from_regex(r"[a-z]{1,6}", fullmatch=True),
    mode=st.sampled_from(["true", "include", "exclude", "empty"]),
)
@SETTINGS
def test_npm_build_no_collapse_procs(tmp_path, monkeypatch, group, mode):
    opts = {}
    if mode == "true":
        opts["report_no_collapse_pgs"] = True
    elif mode == "include":
        opts["report_no_collapse_pgs"] = [group]
    elif mode == "exclude":
        opts["report_no_collapse_pgs"] = ["other"]
    else:
        opts["report_no_collapse_pgs"] = []
    manager = _make_manager(tmp_path, opts)
    calls = []
    _patch_subproc(monkeypatch, ["built ok\n"], calls)
    ulog = _FakeUlogger()
    _run(
        manager._npm_run_build(
            cwd=Path(str(manager.workdir)),
            proc="proc",
            ulogger=ulog,
            force_build=True,
            cached=False,
            procgroup=group,
        )
    )
    expected = "proc" if mode in ("true", "include") else f"{group}/proc"
    assert any(f"--configProc={expected}" in args for args in calls)


@given(
    suffix=st.text(alphabet="abcXYZ0123 /_.-", max_size=20),
)
@SETTINGS
def test_npm_build_error_handling(tmp_path, monkeypatch, suffix):
    manager = _make_manager(tmp_path)
    work = Path(str(manager.workdir))
    srcfile = work / "src" / "pages" / "proc" / "proc.svelte"
    srcfile.parent.mkdir(parents=True, exist_ok=True)
    srcfile.write_text("x")
    dest = Path(str(manager.outdir)) / "pages" / "proc.js"
    if dest.exists():
        dest.unlink()
    calls = []
    _patch_subproc(
        monkeypatch,
        ["(!) node_modules/zod/" + suffix + "\n"],
        calls,
    )
    ulog = _FakeUlogger()
    _run(
        manager._npm_run_build(
            cwd=Path(str(manager.workdir)),
            proc="proc",
            ulogger=ulog,
            force_build=True,
            cached=False,
        )
    )
    assert any("Brought by zod" in w for w in ulog.warnings)
    assert ulog.errors == []
    logfile = Path(str(manager.workdir)) / "pipen-report.log"
    assert logfile.exists()
    assert "(!) node_modules/zod/" in logfile.read_text()

    dest = Path(str(manager.outdir)) / "pages" / "proc.js"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("old")
    calls2 = []
    _patch_subproc(monkeypatch, ["(!) real failure\n"], calls2)
    ulog2 = _FakeUlogger()
    with pytest.raises(SystemExit):
        _run(
            manager._npm_run_build(
                cwd=Path(str(manager.workdir)),
                proc="proc",
                ulogger=ulog2,
                force_build=True,
                cached=False,
            )
        )
    assert not dest.exists()
    assert ulog2.errors


@given(offset=st.integers(1, 100))
@SETTINGS
def test_npm_build_home_page_cache_checks_dest(tmp_path, monkeypatch, offset):
    manager = _make_manager(tmp_path)
    work = Path(str(manager.workdir))
    ini = work / "src" / "init_data.json"
    ini.parent.mkdir(parents=True, exist_ok=True)
    ini.write_text("{}")
    dest = Path(str(manager.outdir)) / "pages" / "_index.js"
    if dest.exists():
        dest.unlink()
    calls = []
    _patch_subproc(monkeypatch, ["built\n"], calls)
    ulog = _FakeUlogger()
    _run(
        manager._npm_run_build(
            cwd=work,
            proc="_index",
            ulogger=ulog,
            force_build=False,
            cached=True,
        )
    )
    assert len(calls) == 1

    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("built")
    now = 1_000_000_000 + offset
    os.utime(ini, (now, now))
    os.utime(dest, (now + 50, now + 50))
    calls2 = []
    _patch_subproc(monkeypatch, ["built\n"], calls2)
    _run(
        manager._npm_run_build(
            cwd=work,
            proc="_index",
            ulogger=_FakeUlogger(),
            force_build=False,
            cached=True,
        )
    )
    assert calls2 == []


def test_setup_dirs_extlibs_and_symlinks(tmp_path, monkeypatch):
    monkeypatch.setattr(rm_mod.shutil, "which", lambda cmd: cmd)
    for state in ["missing", "file", "symlink", "broken_symlink", "dir"]:
        base = tmp_path / state
        base.mkdir()
        nm_dir = base / "nmdir"
        (nm_dir / "node_modules").mkdir(parents=True)
        (nm_dir / "rollup.config.js.jinja").write_text("extlibs={{ extlibs }}")
        (nm_dir / "public").mkdir()
        (nm_dir / "public" / "index.html").write_text("index")
        (nm_dir / "src").mkdir()
        (nm_dir / "src" / "keep.txt").write_text("src")
        (nm_dir / "package.json").write_text("{}")
        (nm_dir / "package-lock.json").write_text("{}")
        extdir = base / "extlibs"
        extdir.mkdir()
        (extdir / "Component.svelte").write_text("hello")

        real_base = base / "real"
        real_base.mkdir()
        link_base = base / "link"
        link_base.symlink_to(real_base)
        out_arg = link_base / "out"
        out_arg.mkdir(parents=True)
        manager = ReportManager(
            {
                "report_nobuild": True,
                "report_npm": "npm",
                "report_nmdir": str(nm_dir),
                "report_extlibs": str(extdir),
            },
            out_arg,
            base / "work",
            cachedir_for_cloud=str(base / "cache"),
            page_chat=False,
        )
        work = Path(str(manager.workdir))
        nm_link = work / "node_modules"
        work.mkdir(parents=True)
        if state == "file":
            nm_link.write_text("not a dir")
        elif state == "symlink":
            target = base / "old_nm"
            target.mkdir()
            nm_link.symlink_to(target)
        elif state == "broken_symlink":
            nm_link.symlink_to(base / "nonexistent_nm")
        elif state == "dir":
            nm_link.mkdir()
            (nm_link / "leftover").write_text("x")

        _run(manager.check_npm_and_setup_dirs())

        assert nm_link.is_symlink()
        assert nm_link.resolve() == (nm_dir / "node_modules").resolve()
        pubdir = work / "public"
        assert pubdir.is_symlink()
        out_path = Path(str(manager.outdir))
        assert Path(os.readlink(str(pubdir))) == out_path.resolve()
        exdir = work / "src" / "extlibs"
        exlink = exdir / extdir.name
        assert exlink.is_symlink()
        assert exlink.resolve() == extdir.resolve()
        rollup = work / "rollup.config.js"
        assert rollup.exists()
        assert str(extdir) in rollup.read_text()
        assert (work / "package-lock.json").exists()


@given(
    name=st.sampled_from(["index", "_index", "proc", "α-proc"]),
    text=st.text(alphabet="abc123 中文", max_size=10),
)
@SETTINGS
def test_render_page_writes_toc_json_for_every_page(tmp_path, monkeypatch, name, text):
    manager = _make_manager(tmp_path)

    def fake_run_copy(tpl_dir, dest_dir, **kwargs):
        Path(str(dest_dir)).mkdir(parents=True, exist_ok=True)

    monkeypatch.setattr(rm_mod, "run_copy", fake_run_copy)
    toc = [
        {
            "slug": f"prt-h1-0-{text}",
            "text": text,
            "children": [
                {"slug": f"prt-h2-0-{text}", "text": text, "children": [], "page": 0}
            ],
            "page": 0,
        }
    ]
    for page in (0, 1):
        rendered = f"<p>page {page} {text}</p>"
        _run(manager._render_page(rendered, name, page, toc))
        page_dir = (
            Path(str(manager.workdir))
            / "src"
            / "pages"
            / (name if page == 0 else f"{name}-{page}")
        )
        tocfile = page_dir / "toc.json"
        assert tocfile.exists()
        assert not tocfile.is_symlink()
        assert json.loads(tocfile.read_text()) == toc
        assert (page_dir / "proc.svelte").read_text() == rendered


@given(
    export=st.sampled_from([None, True, False]),
    report=st.sampled_from([None, False, "tpl"]),
    force_proc=st.sampled_from([None, True, False]),
    force_pipe=st.sampled_from([True, False]),
)
@SETTINGS
def test_plugin_force_export_sets_export_only_when_wanted(
    export, report, force_proc, force_pipe
):
    plugin = rp_mod.PipenReport()
    pipe_opts = {"report_force_export": force_pipe}
    proc_opts = {"report": report}
    if force_proc is not None:
        proc_opts["report_force_export"] = force_proc
    config = {"plugin_opts": pipe_opts}
    proc = SimpleNamespace(
        pipeline=SimpleNamespace(config=config),
        plugin_opts=proc_opts,
        export=export,
    )
    plugin.on_proc_create(proc)
    effective_force = (
        force_proc if force_proc is not None else force_pipe
    )
    expected = export
    if expected is None and effective_force and report:
        expected = True
    assert proc.export is expected


@given(
    pkg=st.text(alphabet="{}\"abc 0123\n", max_size=20),
    lock=st.text(alphabet="{}\"abc 0123\n", max_size=20),
)
@SETTINGS
def test_cli_update_copies_manifest_files(tmp_path, monkeypatch, pkg, lock):
    frontend = tmp_path / "frontend"
    frontend.mkdir(exist_ok=True)
    (frontend / "package.json").write_text(pkg)
    (frontend / "package-lock.json").write_text(lock)
    (frontend / "extra.txt").write_text("should not be copied")
    nmdir = tmp_path / "custom_nmdir"
    if nmdir.exists():
        shutil.rmtree(nmdir)
    monkeypatch.setattr(cli_mod, "NMDIR", str(frontend))
    monkeypatch.setattr(
        cli_mod,
        "get_config",
        lambda key, runtime_value=None: str(nmdir) if key == "nmdir" else "npm",
    )

    class _Popen:
        stdout = iter([])

        def wait(self):
            return 0

    monkeypatch.setattr(cli_mod.sp, "Popen", lambda *a, **k: _Popen())
    cli_mod.PipenCliReport._update(None, None)
    assert (nmdir / "package.json").read_text() == pkg
    assert (nmdir / "package-lock.json").read_text() == lock
    assert not (nmdir / "extra.txt").exists()
