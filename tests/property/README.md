# pipen-report property tests

Property tests (pytest + Hypothesis) encoding general invariants restored by
historical bug fixes in pipen-report: datatable shaping, rendering and HTML
escaping, path/URL conversion, preprocessing (anchors, paging, tags, images),
utils caching/copying, ReportManager ordering, caching, npm logging/setup,
plugin hooks, and CLI update manifest copying.

Run from the worktree root:

    /home/pwwang/github/pipen-report/.venv/bin/python -m pytest tests/property -p no:cacheprovider -o addopts="" -q

Hypothesis settings: `max_examples=50`, `deadline=None`, `database=None`,
with function-scoped-fixture health check suppressed because `tmp_path` and
`monkeypatch` are intentionally reused across generated examples. Tests are
offline and deterministic; finite input classes use `pytest.mark.parametrize`
or `st.sampled_from`, and filesystem work is confined to `tmp_path`.
