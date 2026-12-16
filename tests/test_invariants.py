import pytest
from hypothesis import given, settings, strategies as st
from panpath import PanPath

from pipen_report.utils import _stringify, get_fspath, get_cloudpath


@given(st.dictionaries(st.text(max_size=4), st.integers(), max_size=4))
@settings(max_examples=100, deadline=None)
def test_stringify_dict_order_independent(d):
    d1 = dict(d)
    d2 = dict(reversed(list(d.items())))
    assert _stringify(d1) == _stringify(d2)


@given(st.text(alphabet="abc", min_size=1, max_size=5),
       st.text(alphabet="abc", min_size=1, max_size=5),
       st.text(alphabet="abc", min_size=1, max_size=5))
@settings(max_examples=100, deadline=None)
def test_get_cloudpath_roundtrip(bucket, seg, name):
    p = PanPath(f"gs://{bucket}/{seg}/{name}")
    cachedir = "/tmp/xqute_cloud_cache_inv"
    fspath = get_fspath(p, cachedir)
    back = get_cloudpath(fspath, cachedir)
    assert str(back) == str(p)


@pytest.mark.xfail(strict=True, reason=(
    "_stringify falls back to repr(obj) without type identity, so two "
    "distinct objects with the same repr yield the same cache key in "
    "cache_fun (pipen_report/utils.py:94-106,142-150)."
))
def test_stringify_distinguishes_distinct_objects():
    class A:
        def __repr__(self): return "SAME"
    class B:
        def __repr__(self): return "SAME"
    assert _stringify(A()) != _stringify(B())
