# Implicit invariants — `pipen-report`

Scope: `pipen-report` preprocessing and disk cache (`cache_fun`). The cache key is directly relevant to the optimization task.

Status legend: **proven** = step-by-step argument from cited lines (plus tests where noted); **argued-only** = argued from cited lines and/or a bounded hypothesis search, not a proof; **counterexample found** = minimized failing case saved as an `xfail` test in `tests/test_invariants.py`; **unverified** = not established.

| ID | Invariant | Location | Status | Opt-relevant | Evidence |
|----|-----------|----------|--------|--------------|----------|
| INV-1 | `cache_fun`'s key uniquely identifies semantically distinct calls: `_stringify` must distinguish distinct objects | `pipen_report/utils.py:94-106, 134-178` | counterexample found | YES — cache-key completeness; `cache_fun` hashes `_stringify(args)` + `_stringify(kwargs)` | Argument: `_stringify` falls back to `repr(obj)` (106); two distinct objects/classes (or large DataFrames whose repr is identical in different ways/context) can share a repr, so the md5 key at 142-150 collides. Minimized `xfail` test `test_stringify_distinguishes_distinct_objects`. |
| INV-2 | `cache_fun` cache key covers the wrapped function's own implementation/version, not only call args and two helper modules | `pipen_report/utils.py:142-150` | argued-only | YES — high-risk caching invariant: key hashes `preprocess.py` and `utils.py` sources but not the decorated function source, filters.py, plugin options, or package version | Argument: sig = md5(f'{str_args}\n{str_kwargs}\n{str_preprocess}\n{str_utils}') (148-150); only `preprocess.py` (145) and `utils.py` (147) are read. Changing a `@cache_fun`-decorated function body (e.g. in report_manager.py) does not invalidate entries; entries are in the system temp dir and survive upgrades. Flagged for the optimization/caching review; not reproduced because callers are async report code paths. |
| INV-3 | `get_cloudpath` is the inverse of `get_fspath` for cloud paths under `cachedir` | `pipen_report/utils.py:109-131` | proven | No | Argument: `get_fspath` joins `[cachedir, parts[0].replace(':',''), *parts[1:]]` (111-117); `get_cloudpath` requires the cachedir prefix, strips it and replaces the first `/` with `://` (125-131), restoring `scheme://bucket/...`. Passing hypothesis test `test_get_cloudpath_roundtrip` (100 examples). |
| INV-4 | `cache_fun` is safe under concurrent calls for the same key | `pipen_report/utils.py:151-174` | argued-only | YES — no locking/atomic write; concurrent workers can read a partially written JSON or race `os.remove` | Argument: `os.path.exists` then `open(sigfile,'w')` (156-174) without a temp-file+rename or lock; two processes with the same signature can interleave write/remove. Argued from code (concurrency not exercised); flagged for caching review. |
| INV-5 | `_path_to_url` copies an external resource to `data/<stem>.<sha256[:8]><suffix>`, truncated to 8 hex chars (32 bits) | `pipen_report/preprocess.py:187-194` | argued-only | YES — filename collision risk in cached report assets | Argument: `suffix = hashlib.sha256(str(apath).encode()).hexdigest()[:8]` (188) then `url = f'data/{apath.stem}.{suffix}{apath.suffix}'` (189). 32-bit truncation can collide for large numbers of assets; no collision check before copy (191-192). Argued-only. |

## Details
### INV-1
- Invariant: `cache_fun`'s key uniquely identifies semantically distinct calls: `_stringify` must distinguish distinct objects
- Location: `pipen_report/utils.py:94-106, 134-178`
- Status: **counterexample found**
- Optimization relevance: YES — cache-key completeness; `cache_fun` hashes `_stringify(args)` + `_stringify(kwargs)`
- Evidence: Argument: `_stringify` falls back to `repr(obj)` (106); two distinct objects/classes (or large DataFrames whose repr is identical in different ways/context) can share a repr, so the md5 key at 142-150 collides. Minimized `xfail` test `test_stringify_distinguishes_distinct_objects`.

### INV-2
- Invariant: `cache_fun` cache key covers the wrapped function's own implementation/version, not only call args and two helper modules
- Location: `pipen_report/utils.py:142-150`
- Status: **argued-only**
- Optimization relevance: YES — high-risk caching invariant: key hashes `preprocess.py` and `utils.py` sources but not the decorated function source, filters.py, plugin options, or package version
- Evidence: Argument: sig = md5(f'{str_args}\n{str_kwargs}\n{str_preprocess}\n{str_utils}') (148-150); only `preprocess.py` (145) and `utils.py` (147) are read. Changing a `@cache_fun`-decorated function body (e.g. in report_manager.py) does not invalidate entries; entries are in the system temp dir and survive upgrades. Flagged for the optimization/caching review; not reproduced because callers are async report code paths.

### INV-3
- Invariant: `get_cloudpath` is the inverse of `get_fspath` for cloud paths under `cachedir`
- Location: `pipen_report/utils.py:109-131`
- Status: **proven**
- Optimization relevance: No
- Evidence: Argument: `get_fspath` joins `[cachedir, parts[0].replace(':',''), *parts[1:]]` (111-117); `get_cloudpath` requires the cachedir prefix, strips it and replaces the first `/` with `://` (125-131), restoring `scheme://bucket/...`. Passing hypothesis test `test_get_cloudpath_roundtrip` (100 examples).

### INV-4
- Invariant: `cache_fun` is safe under concurrent calls for the same key
- Location: `pipen_report/utils.py:151-174`
- Status: **argued-only**
- Optimization relevance: YES — no locking/atomic write; concurrent workers can read a partially written JSON or race `os.remove`
- Evidence: Argument: `os.path.exists` then `open(sigfile,'w')` (156-174) without a temp-file+rename or lock; two processes with the same signature can interleave write/remove. Argued from code (concurrency not exercised); flagged for caching review.

### INV-5
- Invariant: `_path_to_url` copies an external resource to `data/<stem>.<sha256[:8]><suffix>`, truncated to 8 hex chars (32 bits)
- Location: `pipen_report/preprocess.py:187-194`
- Status: **argued-only**
- Optimization relevance: YES — filename collision risk in cached report assets
- Evidence: Argument: `suffix = hashlib.sha256(str(apath).encode()).hexdigest()[:8]` (188) then `url = f'data/{apath.stem}.{suffix}{apath.suffix}'` (189). 32-bit truncation can collide for large numbers of assets; no collision check before copy (191-192). Argued-only.
