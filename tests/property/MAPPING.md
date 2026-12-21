# Fix -> property test mapping: pipen-report

- **Repo:** pipen-report
- **Branch:** property-tests
- **Base:** origin/master
- **Command:** `/home/pwwang/github/pipen-report/.venv/bin/python -m pytest tests/property -p no:cacheprovider -o addopts="" -q`
- **Fix commits mined:** 85; **property tests:** 30; **mapped commits:** 51

## Property tests (invariant families)

### `tests/property/test_filters_property.py::test_datatable_unnamed_integer_columns_and_id`

- **Invariant:** For any headerless numeric-column table, datatable returns records keyed Column1..ColumnN plus sequential ids.
- **Primary fix:** `df54e1b5b28ec3d452ca20d1fa95cbf286e9f4eb` (2025-12-17 - fix: improve filter 'datatable' column handling when column names are integers (no column names))
- **Pre-fix commit checked:** `3398f9b109f895e1ef1e941587ca80d7d2773f4b`
- **Related fix commits:** `df54e1b5b28ec3d452ca20d1fa95cbf286e9f4eb`

### `tests/property/test_filters_property.py::test_datatable_nrows_ncols_bounds`

- **Invariant:** For any table and row/column limits, datatable clamps selection to the actual dimensions without swapping rows and columns.
- **Primary fix:** `48c6f855615777b95a0e06b5a5dca9c2d12b8b06` (2021-11-18 - 🐛 Fix min ncols wrongly using number of rows of df in datatable filter)
- **Pre-fix commit checked:** `d463a81648100fe6e1b86ca69aa20756b172af82`
- **Related fix commits:** `48c6f855615777b95a0e06b5a5dca9c2d12b8b06`, `bbda53bb63e2f5d32f2e41d0c0949217dc68d8ff`

### `tests/property/test_filters_property.py::test_datatable_column_names_are_word_sanitized`

- **Invariant:** For any column labels, datatable rewrites non-word characters to underscores deterministically and preserves unique word-only keys.
- **Primary fix:** `edb8ed6ead6bbe4b34347f5ed5702a123f8b2ff2` (2021-11-15 - 🐛 Fix issues when dot in column names at frontend for `DataTable` ⬆️ Upgrade frontend dependencies)
- **Pre-fix commit checked:** `7336af10ae66635262e7d80fac875399770466c9`
- **Related fix commits:** `edb8ed6ead6bbe4b34347f5ed5702a123f8b2ff2`

### `tests/property/test_filters_property.py::test_datatable_reset_index_rows`

- **Invariant:** When the CSV index is not a default RangeIndex, datatable exposes the original index values in a ROWNAMES column.
- **Primary fix:** `087ca1295e122c02c365595f3c7b3d733bfed406` (2023-12-28 - fix: show index in datatable filter if any)
- **Pre-fix commit checked:** `ad89ea45076b4dcdb631ef9b490738c6045c3ae8`
- **Related fix commits:** `087ca1295e122c02c365595f3c7b3d733bfed406`

### `tests/property/test_filters_property.py::test_render_job_escapes_headings`

- **Invariant:** render_job always HTML-escapes every heading text at all heading levels.
- **Primary fix:** `24366fff4e9f57dc1378811ca9d234995d60a98d` (2025-09-12 - fix: escape HTML in render_job headings)
- **Pre-fix commit checked:** `763f66f76828bb8cc0d1e273231c1d13810f10df`
- **Related fix commits:** `24366fff4e9f57dc1378811ca9d234995d60a98d`

### `tests/property/test_filters_property.py::test_render_job_uses_outdir_spec_for_relative_report`

- **Invariant:** render_job resolves a relative report file against the outdir spec path rather than the local mount path.
- **Primary fix:** `1b27179ddea4f6a60f4dce79d0efb46bcedec746` (2025-08-11 - fix: update path handling in render_job and _render_table functions)
- **Pre-fix commit checked:** `31ae6770af006dd51b0dbc3d509b7fac80c7e980`
- **Related fix commits:** `8850a90b72be8d70c5a6795cb17b67dda14cad5f`, `1b27179ddea4f6a60f4dce79d0efb46bcedec746`

### `tests/property/test_filters_property.py::test_render_table_src_is_string`

- **Invariant:** _render_table always renders the DataTable src attribute as a string path.
- **Primary fix:** `c6fd9c7de600f1c4f1681877909d5c729f049a9d` (2025-08-11 - fix: ensure path is converted to string in _render_table)
- **Pre-fix commit checked:** `e680b41ec50471b29dcb28989c4ae3bb4544d027`
- **Related fix commits:** `c6fd9c7de600f1c4f1681877909d5c729f049a9d`

### `tests/property/test_filters_property.py::test_render_table_preserves_explicit_src_attr`

- **Invariant:** _render_table preserves an explicitly supplied src attribute in the rendered DataTable output.
- **Primary fix:** `4db827be7275c2331821af1c7ed959a58b9a0626` (2024-02-29 - fix: fix download button for DataTable)
- **Pre-fix commit checked:** `e5c78d73359249f1ac079071748ee703f4fec72f`
- **Related fix commits:** `4db827be7275c2331821af1c7ed959a58b9a0626`

### `tests/property/test_preprocess_property.py::test_cache_fun_validator_and_cached_assets`

- **Invariant:** cache_fun returns cached results only when the validator accepts them and recomputes when validation fails or referenced assets are missing.
- **Primary fix:** `08fda802ee7d59bea0eea6762556392e18350522` (2026-11-22 - fix(cache): recompute when cached report assets are gone)
- **Pre-fix commit checked:** `d20f86b18633b7b0f2b58bcde9f31047e9a0e409`
- **Related fix commits:** `08fda802ee7d59bea0eea6762556392e18350522`

### `tests/property/test_preprocess_property.py::test_a_copy_all_resolves_missing_cached_source`

- **Invariant:** a_copy_all resolves a missing source through cachedir cloud-path mapping while cachedir cloud paths round-trip through get_fspath and get_cloudpath.
- **Primary fix:** `678979d8b57153f3c17bc4a700bc9079a4451086` (2026-01-03 - fix: enhance a_copy_all to support caching for cloud paths)
- **Pre-fix commit checked:** `3413cf07065eee1983a3b17ca946345f47252c31`
- **Related fix commits:** `678979d8b57153f3c17bc4a700bc9079a4451086`

### `tests/property/test_preprocess_property.py::test_path_to_url_silent`

- **Invariant:** _path_to_url converts relative report paths without writing anything to stdout or stderr.
- **Primary fix:** `3c60523d1ba205c26b82ab903f0b6f6ac84835dc` (2025-11-13 - fix: remove debug print statements from _path_to_url function)
- **Pre-fix commit checked:** `5f4a83f8d6e45ab8a2b1bac01df0cc83bc571e44`
- **Related fix commits:** `3c60523d1ba205c26b82ab903f0b6f6ac84835dc`

### `tests/property/test_preprocess_property.py::test_path_to_url_urls_unchanged`

- **Invariant:** _path_to_url returns HTTP(S), data, mailto, ftp and empty URLs unchanged.
- **Primary fix:** `04283058d28a230665f5c5b845af8a2fff70df5a` (2025-10-16 - fix: fix https link being treated as cloud path by cloudpathlib v0.23+)
- **Pre-fix commit checked:** `bba2c25322e7991e3de704bc30d5aa9c3eb303a3`
- **Related fix commits:** `04283058d28a230665f5c5b845af8a2fff70df5a`

### `tests/property/test_preprocess_property.py::test_path_to_url_returns_content_path_and_copies`

- **Invariant:** _path_to_url returns both a readable URL and the content-accessible source path while copying external resources under data/ with identical bytes.
- **Primary fix:** `6996aebb66f91a5dd1b39b075b0f7da2b61e9d3f` (2025-11-13 - fix: update _path_to_url to return content-accessible path and handle image dimensions)
- **Pre-fix commit checked:** `67ec2b1467c3ef07c397706b47fa404109208b9c`
- **Related fix commits:** `6996aebb66f91a5dd1b39b075b0f7da2b61e9d3f`

### `tests/property/test_preprocess_property.py::test_path_to_url_mounted_preserves_proc_name`

- **Invariant:** _path_to_url maps mounted outdir and workdir paths back to relative report URLs while preserving the process-name path level.
- **Primary fix:** `d20f86b18633b7b0f2b58bcde9f31047e9a0e409` (2026-11-19 - fix(preprocess): keep <proc.name> when mapping a mounted workdir back to cloud)
- **Pre-fix commit checked:** `fe306fc870f7ac18b8e4a50996fb7efb9b8ac886`
- **Related fix commits:** `d20f86b18633b7b0f2b58bcde9f31047e9a0e409`, `12b425cc7774ba1c3db3d482e2cd727ccc16eb0e`, `773228fefef7c0b01d25e40c5d5845a22218afc0`, `69a3af66de990a4aae0ecc2bd5677c64d28244d5`, `1e496a2096fce53f0bfedae7c91d026d81262dac`

### `tests/property/test_preprocess_property.py::test_preprocess_preserves_non_relpath_attributes`

- **Invariant:** Preprocessing preserves every non-relpath tag attribute verbatim.
- **Primary fix:** `e029114ccabaa63cae454d9d503988a9b9f833c8` (2022-05-31 - 🐛 Fix tag attributes missing in preprocessing)
- **Pre-fix commit checked:** `9892793d4b4647339dd8710065615dcaad67cf8a`
- **Related fix commits:** `e029114ccabaa63cae454d9d503988a9b9f833c8`

### `tests/property/test_preprocess_property.py::test_preprocess_empty_attr_value`

- **Invariant:** Preprocessing preserves relpath tag attributes whose value is empty without altering the tag.
- **Primary fix:** `6ca9b5bdd4c21415bb4c20aaaa61de9827278de2` (2022-04-26 - 🐛 Fix preprocessing with tag attribute value is empty)
- **Pre-fix commit checked:** `1c2c46ba67c73c007a07a57c849b15973b43d540`
- **Related fix commits:** `6ca9b5bdd4c21415bb4c20aaaa61de9827278de2`

### `tests/property/test_preprocess_property.py::test_preprocess_heading_anchors_and_paging`

- **Invariant:** Preprocessed headings receive unique slugs even for repeated text and expose consistent page numbers and paging partitions.
- **Primary fix:** `75c3b3a76bafdafda8525af6a9ca11d517fcad86` (2021-11-15 - 🐛 Fix #3 (same name toc link not working) and fix offset of toc links)
- **Pre-fix commit checked:** `a9f9fedee5d9ab823933bce582b2f5f4f999e147`
- **Related fix commits:** `75c3b3a76bafdafda8525af6a9ca11d517fcad86`

### `tests/property/test_preprocess_property.py::test_preprocess_no_h1_preprocesses_and_preserves_text`

- **Invariant:** Preprocessing a document without h1 headings still processes its h2 sections, preserves plain text and returns a single page with empty TOC.
- **Primary fix:** `7baad7812968996d921feecc6b2959d819fc6dff` (2022-01-26 - 🐛 Fix report without H1 not getting preprocessed)
- **Pre-fix commit checked:** `f6d95f603e69b49bd72375a798e4d746acabdc34`
- **Related fix commits:** `e3939176c8ecbc10b8db10913d3fe016ed749f63`, `7baad7812968996d921feecc6b2959d819fc6dff`, `c4ea7a6f66056a479cd032d0f07b13e5a4067c4a`, `7ac077f606c0afa6918ea0244e496f57ebb83b02`

### `tests/property/test_preprocess_property.py::test_image_components_missing_and_valid_dimensions`

- **Invariant:** Image preprocessing and rendering propagate dimensions for existing images, suppress missing-file errors and add no dimensions for empty or missing sources.
- **Primary fix:** `4095651db192937872d76ad652469fa68e8af33f` (2024-02-05 - fix: fix when path not eixsts when fetching image size)
- **Pre-fix commit checked:** `6fe3e51bce3cfbc59d37977d4582c0034f8f738f`
- **Related fix commits:** `73f407b0111e2af27c9cc00aa4ac2b4069fbf2fc`, `4095651db192937872d76ad652469fa68e8af33f`

### `tests/property/test_report_manager_property.py::test_rendering_data_sorts_jobs_by_index`

- **Invariant:** ReportManager rendering data orders jobs by job index with job and job0 pointing at the first job.
- **Primary fix:** `c36d0b0f47c4932222a31c7a396d112e50285f79` (2026-03-17 - fix: sort jobs by index in rendering data)
- **Pre-fix commit checked:** `ae9c079813b6f20d9a979a4bb1d174485935106c`
- **Related fix commits:** `c36d0b0f47c4932222a31c7a396d112e50285f79`

### `tests/property/test_report_manager_property.py::test_rendering_data_uses_spec_paths`

- **Invariant:** ReportManager rendering data exposes .spec paths for FILE/DIR/FILES/DIRS inputs and non-VAR outputs while preserving VAR values.
- **Primary fix:** `16198ab06c74eb27a85666b921f36d807c44ab4b` (2025-03-04 - fix: use ".spec" paths to render report templates)
- **Pre-fix commit checked:** `1f7f892424326bd62f3acdbd6b5967dfeab5bf7c`
- **Related fix commits:** `16198ab06c74eb27a85666b921f36d807c44ab4b`

### `tests/property/test_report_manager_property.py::test_init_pipeline_data_orders_entries_and_groups`

- **Invariant:** ReportManager init_pipeline_data emits entries sorted by effective order, keeps groups ordered by their minimum member order and includes each report-enabled process once.
- **Primary fix:** `92218df9431f99eea5b65b16c11928858a1963f2` (2023-09-10 - Fix order of procgroups in report)
- **Pre-fix commit checked:** `4828525dbefb2b355f1c29deb39e834786b4890c`
- **Related fix commits:** `92218df9431f99eea5b65b16c11928858a1963f2`

### `tests/property/test_report_manager_property.py::test_init_pipeline_data_rewrites_only_on_change`

- **Invariant:** ReportManager.init_pipeline_data rewrites init_data.json only when pipeline data changes so cached home pages stay valid.
- **Primary fix:** `c37cb6cd81736a58f13b7164ba2ee2f128367337` (2023-12-15 - Fix home page caching issue)
- **Pre-fix commit checked:** `9e479e8a369e6c68b8446c823610df3fe78bcfc2`
- **Related fix commits:** `c37cb6cd81736a58f13b7164ba2ee2f128367337`

### `tests/property/test_report_manager_property.py::test_npm_build_no_collapse_procs`

- **Invariant:** ReportManager npm builds flatten procgroup/proc config names when report_no_collapse_pgs is true or names the group.
- **Primary fix:** `3078efc9cd204dbb05d6bb22e6c396ac736853bb` (2024-01-15 - fix: fix but when report_no_collapse_pgs is true)
- **Pre-fix commit checked:** `a329ca14b8cf3e3c3e883e2ecf95875f6d2232e8`
- **Related fix commits:** `3078efc9cd204dbb05d6bb22e6c396ac736853bb`

### `tests/property/test_report_manager_property.py::test_npm_build_error_handling`

- **Invariant:** ReportManager npm build treats configured error prefixes (such as zod) as warnings, logs output to a file and exits on unignored build errors.
- **Primary fix:** `6a7f52198e8fed32e37a0822a590159eef03d263` (2026-09-07 - fix(report_manager): enhance error logging for ignored zod module)
- **Pre-fix commit checked:** `4d072c0fd42a3fa70fcb81418496cddca6784f51`
- **Related fix commits:** `6a7f52198e8fed32e37a0822a590159eef03d263`, `b2e58a7f2afc6d697908f41caf7311a4b2b9c07e`, `1be5e1cfa8259647a33f75781413721ec404fd5e`, `34323870883c5dc5f26892ecd04b05eda72f53ac`

### `tests/property/test_report_manager_property.py::test_npm_build_home_page_cache_checks_dest`

- **Invariant:** ReportManager home-page build decides cache staleness from both init_data and destination existence and timestamps without failing on a missing destination.
- **Primary fix:** `8d39b4c0329b43dbd08d11c63fdf78a9ca007786` (2023-12-15 - Fix tests for home page caching)
- **Pre-fix commit checked:** `1c7985cc58e9ccf15b5eb91e57be3ef80c4eb951`
- **Related fix commits:** `8d39b4c0329b43dbd08d11c63fdf78a9ca007786`

### `tests/property/test_report_manager_property.py::test_setup_dirs_extlibs_and_symlinks`

- **Invariant:** ReportManager.check_npm_and_setup_dirs normalizes pre-existing node_modules states, creates canonical symlinks and wires extlibs and rollup config.
- **Primary fix:** `fbc07ce95a3a5cbebdcf3082e7cf77e17ee9abe8` (2026-03-25 - fix: improve node_modules handling and symlink creation)
- **Pre-fix commit checked:** `dc8a61a2bc5bd66574dba8c45dee5b5b62a6faff`
- **Related fix commits:** `ae43235356bb03283b22bbeec3ba09087ec0bdef`, `fbc07ce95a3a5cbebdcf3082e7cf77e17ee9abe8`, `e7ca05bf877cd9c7ae10bcfb9fb533ab0c5f84bf`, `614e2c55e211fae064cd778132ba5db9b6b0aed0`, `3d5f40676418b7e27f77221681a8d9fe95901a67`, `abd26bce40ba92ec0864f2e8a051b01145cb6c9f`, `957f4cf57e817d98aca129cb9ba15c9a096dba67`

### `tests/property/test_report_manager_property.py::test_render_page_writes_toc_json_for_every_page`

- **Invariant:** ReportManager._render_page writes a regular toc.json JSON copy for every page rather than relying on a page-0 symlink.
- **Primary fix:** `99f8f2f2d439b3468d26bc5dd468d00945e13c67` (2023-03-21 - 🐛 Fix toc missing for paging and load ccs css first in html)
- **Pre-fix commit checked:** `2147865c073d11bbb4022e5070ea9f2e56865619`
- **Related fix commits:** `99f8f2f2d439b3468d26bc5dd468d00945e13c67`, `3589ba9c2ee0d968f8e781cb0daa00b72c00fa0f`, `674135ee6fed6f7c5f94b5363dfcf34f70e59f1a`

### `tests/property/test_report_manager_property.py::test_plugin_force_export_sets_export_only_when_wanted`

- **Invariant:** The report plugin hook sets proc.export to True only when force-export is effectively enabled, the process has a report and export was unset.
- **Primary fix:** `ed12a7804c0bfe9d381d3ff3f2a9667866a3ff23` (2021-11-15 - 🐛 Don't cache non-export processes (Fix #2); 🐛 Fix `report_force_export` not forcing process to export (#1))
- **Pre-fix commit checked:** `75c3b3a76bafdafda8525af6a9ca11d517fcad86`
- **Related fix commits:** `ed12a7804c0bfe9d381d3ff3f2a9667866a3ff23`

### `tests/property/test_report_manager_property.py::test_cli_update_copies_manifest_files`

- **Invariant:** The CLI update command copies only package.json and package-lock.json manifests into a custom nmdir.
- **Primary fix:** `ec3f74e246c6f5f1f627f4e185f551bd7c74a6e0` (2025-10-03 - fix: update nmdir handling in _update command)
- **Pre-fix commit checked:** `e7ca05bf877cd9c7ae10bcfb9fb533ab0c5f84bf`
- **Related fix commits:** `ec3f74e246c6f5f1f627f4e185f551bd7c74a6e0`

## Per-commit mapping table

| sha | date | kind | module | subject | mapped test / reason |
|---|---|---|---|---|---|
| `08fda802ee7d` | 2026-11-22 | code | pipen_report/preprocess.py | fix(cache): recompute when cached report assets are gone | `tests/property/test_preprocess_property.py::test_cache_fun_validator_and_cached_assets` |
| `d20f86b18633` | 2026-11-19 | code | pipen_report/preprocess.py | fix(preprocess): keep <proc.name> when mapping a mounted workdir back to cloud | `tests/property/test_preprocess_property.py::test_path_to_url_mounted_preserves_proc_name` |
| `474d1ecd4015` | 2026-11-05 | code | pipen_report/cli.py | style: fix typing issues | untestable: typing/lint/style only - no runtime change |
| `cf024abc17d0` | 2026-11-04 | noncode | - | fix(frontend): use list markers for grouped processes in the header panel | untestable: frontend CSS/Svelte header panel only - no Python runtime change |
| `12b425cc7774` | 2026-10-16 | code | pipen_report/preprocess.py | fix(preprocess): improve path handling for mounted output directory in _path_to_url | `tests/property/test_preprocess_property.py::test_path_to_url_mounted_preserves_proc_name` |
| `6a7f52198e8f` | 2026-09-07 | code | pipen_report/report_manager.py | fix(report_manager): enhance error logging for ignored zod module | `tests/property/test_report_manager_property.py::test_npm_build_error_handling` |
| `773228fefef7` | 2026-08-11 | code | pipen_report/report_manager.py | fix: update mounted path handling in ReportManager for remote schedulers to adopt pipen v1.2 | `tests/property/test_preprocess_property.py::test_path_to_url_mounted_preserves_proc_name` |
| `ae43235356bb` | 2026-08-06 | code | pipen_report/report_manager.py | fix: resolve symlink path for output directory in ReportManager | `tests/property/test_report_manager_property.py::test_setup_dirs_extlibs_and_symlinks` |
| `fbc07ce95a3a` | 2026-03-25 | code | pipen_report/report_manager.py | fix: improve node_modules handling and symlink creation | `tests/property/test_report_manager_property.py::test_setup_dirs_extlibs_and_symlinks` |
| `c36d0b0f47c4` | 2026-03-17 | code | pipen_report/report_manager.py | fix: sort jobs by index in rendering data | `tests/property/test_report_manager_property.py::test_rendering_data_sorts_jobs_by_index` |
| `aea85d5cacf5` | 2026-03-05 | noncode | - | fix(ui): update image table layout to stretch content | untestable: frontend CSS image table layout only - no Python runtime change |
| `678979d8b571` | 2026-01-03 | code | example/pipeline-cloud3.py | fix: enhance a_copy_all to support caching for cloud paths | `tests/property/test_preprocess_property.py::test_a_copy_all_resolves_missing_cached_source` |
| `8850a90b72be` | 2026-01-03 | code | pipen_report/filters.py | fix: replace AnyPath with PanPath for improved path handling in filters | `tests/property/test_filters_property.py::test_render_job_uses_outdir_spec_for_relative_report` |
| `8aefb68bca6c` | 2025-12-17 | noncode | - | fix: update build system requirements to use poetry-core (1.0.2) | untestable: build/packaging config only (poetry-core requirement) - no runtime change |
| `ffb541af7796` | 2025-12-17 | code | example/pipeline.py | fix(frontend): ensure pageSize is included in pageSizes and sorted correctly for DataTable component | untestable: example script + frontend Svelte only - no installed package runtime change |
| `df54e1b5b28e` | 2025-12-17 | code | pipen_report/filters.py | fix: improve filter 'datatable' column handling when column names are integers (no column names) | `tests/property/test_filters_property.py::test_datatable_unnamed_integer_columns_and_id` |
| `028dc47489c4` | 2025-12-15 | noncode | - | fix: update devDependencies for @rollup/plugin-commonjs and carbon-components-svelte | untestable: frontend dependency manifest only - no Python runtime change |
| `97a242532ee7` | 2025-11-24 | noncode | - | fix: update node engine version requirement to support Node.js 22.x | untestable: frontend dependency manifest only (node engine range) - no Python runtime change |
| `6996aebb66f9` | 2025-11-13 | code | example/pipeline.py | fix: update _path_to_url to return content-accessible path and handle image dimensions | `tests/property/test_preprocess_property.py::test_path_to_url_returns_content_path_and_copies` |
| `67ec2b1467c3` | 2025-11-13 | code | pipen_report/report_plugin.py | fix: update cachedir_for_cloud handling in PipenReport to respect gcs_cache option | untestable: gcs_cache/report_cachedir precedence logic superseded by later simplification in report_plugin.on_start |
| `69a3af66de99` | 2025-11-13 | code | pipen_report/preprocess.py | fix: update run_meta to use MountedPath for mounted directories in ReportManager | `tests/property/test_preprocess_property.py::test_path_to_url_mounted_preserves_proc_name` |
| `3c60523d1ba2` | 2025-11-13 | code | pipen_report/preprocess.py | fix: remove debug print statements from _path_to_url function | `tests/property/test_preprocess_property.py::test_path_to_url_silent` |
| `1e496a2096fc` | 2025-11-13 | code | pipen_report/preprocess.py | fix: update _path_to_url and related functions to use run_meta for path handling | `tests/property/test_preprocess_property.py::test_path_to_url_mounted_preserves_proc_name` |
| `04283058d28a` | 2025-10-16 | code | pipen_report/preprocess.py | fix: fix https link being treated as cloud path by cloudpathlib v0.23+ | `tests/property/test_preprocess_property.py::test_path_to_url_urls_unchanged` |
| `ec3f74e246c6` | 2025-10-03 | code | pipen_report/cli.py | fix: update nmdir handling in _update command | `tests/property/test_report_manager_property.py::test_cli_update_copies_manifest_files` |
| `e7ca05bf877c` | 2025-10-03 | code | pipen_report/report_manager.py | fix: ensure extlibs directory is created without errors | `tests/property/test_report_manager_property.py::test_setup_dirs_extlibs_and_symlinks` |
| `24366fff4e9f` | 2025-09-12 | code | pipen_report/filters.py | fix: escape HTML in render_job headings | `tests/property/test_filters_property.py::test_render_job_escapes_headings` |
| `a87cdf8bb049` | 2025-08-18 | noncode | - | fix: fix paging handling | untestable: frontend HTML/JS paging templates and example output only - no Python runtime change |
| `c6fd9c7de600` | 2025-08-11 | code | pipen_report/filters.py | fix: ensure path is converted to string in _render_table | `tests/property/test_filters_property.py::test_render_table_src_is_string` |
| `1b27179ddea4` | 2025-08-11 | code | pipen_report/filters.py | fix: update path handling in render_job and _render_table functions | `tests/property/test_filters_property.py::test_render_job_uses_outdir_spec_for_relative_report` |
| `52a21734c376` | 2025-08-11 | code | pipen_report/report_manager.py | fix: fix preprocessing with gbatch scheduler | untestable: superseded by later run_meta/mounted-path refactor; scheduler MOUNTED_OUTDIR attribute no longer read |
| `9d4254cccb0a` | 2025-08-11 | code | pipen_report/utils.py | fix: fix rsync_to_cloud function not syncing folders | untestable: rsync_to_cloud function removed in later refactor; no current equivalent in utils.py |
| `e6de5398d99d` | 2025-08-07 | noncode | - | fix(ui): fix the theme selector not aligning to the right | untestable: frontend CSS/Svelte theme selector only - no Python runtime change |
| `16198ab06c74` | 2025-03-04 | code | pipen_report/report_manager.py | fix: use ".spec" paths to render report templates | `tests/property/test_report_manager_property.py::test_rendering_data_uses_spec_paths` |
| `614e2c55e211` | 2024-08-16 | code | pipen_report/report_manager.py | fix: fix importing modules in external frontend modules | `tests/property/test_report_manager_property.py::test_setup_dirs_extlibs_and_symlinks` |
| `4db827be7275` | 2024-02-29 | code | example/pipeline.py | fix: fix download button for DataTable | `tests/property/test_filters_property.py::test_render_table_preserves_explicit_src_attr` |
| `73f407b0111e` | 2024-02-20 | code | pipen_report/preprocess.py | fix: fix getting image size when path is None | `tests/property/test_preprocess_property.py::test_image_components_missing_and_valid_dimensions` |
| `4095651db192` | 2024-02-05 | code | pipen_report/filters.py | fix: fix when path not eixsts when fetching image size | `tests/property/test_preprocess_property.py::test_image_components_missing_and_valid_dimensions` |
| `3078efc9cd20` | 2024-01-15 | code | pipen_report/report_manager.py | fix: fix but when report_no_collapse_pgs is true | `tests/property/test_report_manager_property.py::test_npm_build_no_collapse_procs` |
| `8a4af0556a61` | 2024-01-12 | noncode | - | fix: fix toc links when index.html is hidden in url | untestable: frontend Svelte TOC links only - no Python runtime change |
| `a03291867a31` | 2023-12-28 | noncode | - | 0.16.3 (fix tests) | untestable: tests/data fixtures only |
| `b2e58a7f2afc` | 2023-12-28 | code | pipen_report/report_manager.py | fix: exit pipeline when report building fails | `tests/property/test_report_manager_property.py::test_npm_build_error_handling` |
| `087ca1295e12` | 2023-12-28 | code | pipen_report/filters.py | fix: show index in datatable filter if any | `tests/property/test_filters_property.py::test_datatable_reset_index_rows` |
| `8d39b4c0329b` | 2023-12-15 | code | pipen_report/report_manager.py | Fix tests for home page caching | `tests/property/test_report_manager_property.py::test_npm_build_home_page_cache_checks_dest` |
| `c37cb6cd8173` | 2023-12-15 | code | pipen_report/report_manager.py | Fix home page caching issue | `tests/property/test_report_manager_property.py::test_init_pipeline_data_rewrites_only_on_change` |
| `41a9815c3248` | 2023-11-30 | noncode | - | Fix poetry installation in docs.yml | untestable: docs/CI workflow config only |
| `0184f5a033ad` | 2023-11-30 | code | pipen_report/preprocess.py | Fix missing import for PILImage in preprocess.py | untestable: historical PIL import fix superseded by imagesize-based implementation; no current PILImage usage |
| `762e17d860d5` | 2023-11-29 | noncode | - | Fix image height in global.css | untestable: frontend CSS image height only - no Python runtime change |
| `78acbf700066` | 2023-11-29 | noncode | - | Fix image loading height in global.css | untestable: frontend CSS image loading height only - no Python runtime change |
| `ea3c88c2364d` | 2023-09-26 | code | example/pipeline.py | 🐛 Fix report without headings | untestable: example script + frontend Svelte only - no installed package runtime change |
| `92218df9431f` | 2023-09-10 | code | pipen_report/report_manager.py | Fix order of procgroups in report | `tests/property/test_report_manager_property.py::test_init_pipeline_data_orders_entries_and_groups` |
| `1be5e1cfa825` | 2023-07-27 | code | pipen_report/report_manager.py | 🐛 Fix npm build logging to file | `tests/property/test_report_manager_property.py::test_npm_build_error_handling` |
| `66e786c83939` | 2023-06-19 | noncode | - | 💄 Fix procs in procgroups in index page being contained | untestable: frontend CSS procgroup layout only - no Python runtime change |
| `936c0731ecaa` | 2023-06-13 | noncode | - | ✅ Fix tests | untestable: tests only |
| `34323870883c` | 2023-06-09 | code | pipen_report/report_manager.py | 🐛 Fix unnecessary npm output showing in logs | `tests/property/test_report_manager_property.py::test_npm_build_error_handling` |
| `84e6977dd3e3` | 2023-04-15 | code | pipen_report/preprocess.py | ✅ Fix tests | untestable: test fixes + import style/pragma annotations only - no runtime behavior change |
| `1baf151cdfcc` | 2023-04-14 | noncode | - | 🐛 Fix a11y warning for frontend | untestable: frontend rollup config a11y only - no Python runtime change |
| `91afaafe15d7` | 2023-03-21 | code | example/pipeline.py | 🐛 Fix example | untestable: example script/assets only - no installed package runtime change |
| `99f8f2f2d439` | 2023-03-21 | code | example/RNAseq-analysis.py | 🐛 Fix toc missing for paging and load ccs css first in html | `tests/property/test_report_manager_property.py::test_render_page_writes_toc_json_for_every_page` |
| `3589ba9c2ee0` | 2023-03-03 | code | pipen_report/report_manager.py | 🐛 Fix toc with paging | `tests/property/test_report_manager_property.py::test_render_page_writes_toc_json_for_every_page` |
| `3b5d9fda91b5` | 2023-02-26 | code | pipen_report/cli.py | Fix tests | untestable: CLI help keyword adaptation and pytest pragma annotations only - no functional runtime change |
| `3d5f40676418` | 2023-02-26 | code | pipen_report/report_manager.py | Fix extlibs | `tests/property/test_report_manager_property.py::test_setup_dirs_extlibs_and_symlinks` |
| `8b4e654259c1` | 2023-02-26 | code | pipen_report/cli.py | Fix sidenav | untestable: CLI serve output/trailing slash and BrokenPipe handling only - requires HTTP server network exercise |
| `abd26bce40ba` | 2022-09-22 | code | pipen_report/manager.py | 🐛 Fix error when node_modules mislinked to file-alike (#4) | `tests/property/test_report_manager_property.py::test_setup_dirs_extlibs_and_symlinks` |
| `957f4cf57e81` | 2022-06-15 | code | pipen_report/manager.py | 🩹 Fix some situations with dead links | `tests/property/test_report_manager_property.py::test_setup_dirs_extlibs_and_symlinks` |
| `e029114ccaba` | 2022-05-31 | code | pipen_report/preproc.py | 🐛 Fix tag attributes missing in preprocessing | `tests/property/test_preprocess_property.py::test_preprocess_preserves_non_relpath_attributes` |
| `4e26f8899246` | 2022-05-18 | code | example/scripts/DataPreparation.py | 🐛 Fix the icon in DataTable and the example | untestable: example script + frontend Svelte only - no installed package runtime change |
| `674135ee6fed` | 2022-05-04 | code | pipen_report/manager.py | Fix renaming report from process with name index | `tests/property/test_report_manager_property.py::test_render_page_writes_toc_json_for_every_page` |
| `6ca9b5bdd4c2` | 2022-04-26 | code | pipen_report/preproc.py | 🐛 Fix preprocessing with tag attribute value is empty | `tests/property/test_preprocess_property.py::test_preprocess_empty_attr_value` |
| `e3939176c8ec` | 2022-01-26 | code | example-largereport/largereport.py | 🐛 Fix no toc generated when no H1 in report but report_toc is True | `tests/property/test_preprocess_property.py::test_preprocess_no_h1_preprocesses_and_preserves_text` |
| `7baad7812968` | 2022-01-26 | code | pipen_report/preproc.py | 🐛 Fix report without H1 not getting preprocessed | `tests/property/test_preprocess_property.py::test_preprocess_no_h1_preprocesses_and_preserves_text` |
| `c4ea7a6f6605` | 2022-01-24 | code | pipen_report/preproc.py | 🚑 Fix when there is no H1's in the report | `tests/property/test_preprocess_property.py::test_preprocess_no_h1_preprocesses_and_preserves_text` |
| `efe9d8d806fa` | 2022-01-21 | noncode | - | ♻️ Front: Use the builtin pagination table from ccs (carbon-design-system/carbon-components-svelte#702) | untestable: frontend Svelte/DataTable pagination only - no Python runtime change |
| `254051bbc65d` | 2021-12-17 | noncode | - | 🐛 Make a patch to svelte compiler to fix "Max Stack Size Exceeded for huge HTML" (sveltejs/svelte#4694) | untestable: frontend tooling/svelte compiler patch only - no Python runtime change |
| `48c6f8556157` | 2021-11-18 | code | pipen_report/filters.py | 🐛 Fix min ncols wrongly using number of rows of df in datatable filter | `tests/property/test_filters_property.py::test_datatable_nrows_ncols_bounds` |
| `edb8ed6ead6b` | 2021-11-15 | code | pipen_report/filters.py | 🐛 Fix issues when dot in column names at frontend for `DataTable` ⬆️ Upgrade frontend dependencies | `tests/property/test_filters_property.py::test_datatable_column_names_are_word_sanitized` |
| `ed12a7804c0b` | 2021-11-15 | code | example/RNAseq-analysis.py | 🐛 Don't cache non-export processes (Fix #2); 🐛 Fix `report_force_export` not forcing process to export (#1) | `tests/property/test_report_manager_property.py::test_plugin_force_export_sets_export_only_when_wanted` |
| `75c3b3a76baf` | 2021-11-15 | code | example/RNAseq-analysis.py | 🐛 Fix #3 (same name toc link not working) and fix offset of toc links | `tests/property/test_preprocess_property.py::test_preprocess_heading_anchors_and_paging` |
| `e3d9ff96a137` | 2021-11-10 | noncode | - | 🐛 Fix multiple column alignment in index page | untestable: frontend Svelte index page alignment only - no Python runtime change |
| `bbda53bb63e2` | 2021-11-10 | code | pipen_report/filters.py | 🐛 Fix larger nrows/ncols not working for datatable filter | `tests/property/test_filters_property.py::test_datatable_nrows_ncols_bounds` |
| `76585ec762d0` | 2021-10-26 | noncode | - | 🩹 Fix background of theme selector | untestable: frontend CSS theme selector background only - no Python runtime change |
| `7ac077f606c0` | 2021-10-25 | code | pipen_report/preproc.py | 🐛 Fix non-tags in pre-processing | `tests/property/test_preprocess_property.py::test_preprocess_no_h1_preprocesses_and_preserves_text` |
| `95ed1932defa` | 2021-10-03 | code | pipen_report/manager.py | 🐛 Fix all procs other than those with report template to be included in the reports | untestable: historical reporter inclusion logic superseded by rewrite; current init_pipeline_data filters report-enabled procs |
| `339d98a0d272` | 2021-09-16 | noncode | - | 🩹 Fix example | untestable: example assets only - no installed package runtime change |
| `990be742e6d9` | 2021-09-16 | noncode | - | 🩹 Fix output | untestable: example assets only - no installed package runtime change |

## Pre-fix verification (parent run)

Each test's `pre_fix_commit` was checked out in a temporary git worktree, `tests/property/` was copied there, and the test was run with the repository venv (`PYTHONPATH=<worktree>`). "failed" = an assertion failed on pre-fix code; "errored" = collection/import error because a symbol or API used by the test did not exist yet at the pre-fix commit. Raw results: `tests/property/verification.json`.

| test nodeid | pre-fix commit | result at pre-fix | observed |
|---|---|---|---|
| `tests/property/test_filters_property.py::test_datatable_unnamed_integer_columns_and_id` | `3398f9b109f895e1ef1e941587ca80d7d2773f4b` | errored at pre-fix | E   ModuleNotFoundError: No module named 'yunpath' |
| `tests/property/test_filters_property.py::test_datatable_nrows_ncols_bounds` | `d463a81648100fe6e1b86ca69aa20756b172af82` | errored at pre-fix | E   ModuleNotFoundError: No module named 'cmdy' |
| `tests/property/test_filters_property.py::test_datatable_column_names_are_word_sanitized` | `7336af10ae66635262e7d80fac875399770466c9` | errored at pre-fix | E   ModuleNotFoundError: No module named 'cmdy' |
| `tests/property/test_filters_property.py::test_datatable_reset_index_rows` | `ad89ea45076b4dcdb631ef9b490738c6045c3ae8` | failed (assertion) at pre-fix | E   KeyError: 'ROWNAMES' |
| `tests/property/test_filters_property.py::test_render_job_escapes_headings` | `763f66f76828bb8cc0d1e273231c1d13810f10df` | errored at pre-fix | E   ModuleNotFoundError: No module named 'yunpath' |
| `tests/property/test_filters_property.py::test_render_job_uses_outdir_spec_for_relative_report` | `31ae6770af006dd51b0dbc3d509b7fac80c7e980` | failed (assertion) at pre-fix | E   Failing test case: test_render_job_uses_outdir_spec_for_relative_report( |
| `tests/property/test_filters_property.py::test_render_table_src_is_string` | `e680b41ec50471b29dcb28989c4ae3bb4544d027` | errored at pre-fix | E   ModuleNotFoundError: No module named 'yunpath' |
| `tests/property/test_filters_property.py::test_render_table_preserves_explicit_src_attr` | `e5c78d73359249f1ac079071748ee703f4fec72f` | failed (assertion) at pre-fix | E   assert 'src="custom-a"' in '<DataTable data={ [{"a": 1, "b": 2, "id": 0}] } />' |
| `tests/property/test_preprocess_property.py::test_cache_fun_validator_and_cached_assets` | `d20f86b18633b7b0f2b58bcde9f31047e9a0e409` | errored at pre-fix | E   ImportError: cannot import name '_cached_assets_present' from 'pipen_report.preprocess' (/home/pwwang/github/.opt-run/property/prefix/pipen-report-d20f86b18 |
| `tests/property/test_preprocess_property.py::test_a_copy_all_resolves_missing_cached_source` | `3413cf07065eee1983a3b17ca946345f47252c31` | errored at pre-fix | E   ImportError: cannot import name '_cached_assets_present' from 'pipen_report.preprocess' (/home/pwwang/github/.opt-run/property/prefix/pipen-report-3413cf070 |
| `tests/property/test_preprocess_property.py::test_path_to_url_silent` | `5f4a83f8d6e45ab8a2b1bac01df0cc83bc571e44` | errored at pre-fix | from cloudpathlib.exceptions import OverwriteNewerCloudError |
| `tests/property/test_preprocess_property.py::test_path_to_url_urls_unchanged` | `bba2c25322e7991e3de704bc30d5aa9c3eb303a3` | errored at pre-fix | from cloudpathlib.exceptions import OverwriteNewerCloudError |
| `tests/property/test_preprocess_property.py::test_path_to_url_returns_content_path_and_copies` | `67ec2b1467c3ef07c397706b47fa404109208b9c` | errored at pre-fix | from cloudpathlib.exceptions import OverwriteNewerCloudError |
| `tests/property/test_preprocess_property.py::test_path_to_url_mounted_preserves_proc_name` | `fe306fc870f7ac18b8e4a50996fb7efb9b8ac886` | errored at pre-fix | E   ImportError: cannot import name '_cached_assets_present' from 'pipen_report.preprocess' (/home/pwwang/github/.opt-run/property/prefix/pipen-report-fe306fc87 |
| `tests/property/test_preprocess_property.py::test_preprocess_preserves_non_relpath_attributes` | `9892793d4b4647339dd8710065615dcaad67cf8a` | errored at pre-fix | E   ModuleNotFoundError: No module named 'cmdy' |
| `tests/property/test_preprocess_property.py::test_preprocess_empty_attr_value` | `1c2c46ba67c73c007a07a57c849b15973b43d540` | errored at pre-fix | E   ModuleNotFoundError: No module named 'cmdy' |
| `tests/property/test_preprocess_property.py::test_preprocess_heading_anchors_and_paging` | `a9f9fedee5d9ab823933bce582b2f5f4f999e147` | errored at pre-fix | E   ModuleNotFoundError: No module named 'cmdy' |
| `tests/property/test_preprocess_property.py::test_preprocess_no_h1_preprocesses_and_preserves_text` | `f6d95f603e69b49bd72375a798e4d746acabdc34` | errored at pre-fix | E   ModuleNotFoundError: No module named 'cmdy' |
| `tests/property/test_preprocess_property.py::test_image_components_missing_and_valid_dimensions` | `6fe3e51bce3cfbc59d37977d4582c0034f8f738f` | errored at pre-fix | E   ImportError: cannot import name 'a_copy_all' from 'pipen_report.utils' (/home/pwwang/github/.opt-run/property/prefix/pipen-report-6fe3e51bce/pipen_report/ut |
| `tests/property/test_report_manager_property.py::test_rendering_data_sorts_jobs_by_index` | `ae9c079813b6f20d9a979a4bb1d174485935106c` | failed (assertion) at pre-fix | E   TypeError: ReportManager.__init__() got an unexpected keyword argument 'page_chat' |
| `tests/property/test_report_manager_property.py::test_rendering_data_uses_spec_paths` | `1f7f892424326bd62f3acdbd6b5967dfeab5bf7c` | errored at pre-fix | from cloudpathlib.exceptions import OverwriteNewerCloudError |
| `tests/property/test_report_manager_property.py::test_init_pipeline_data_orders_entries_and_groups` | `4828525dbefb2b355f1c29deb39e834786b4890c` | failed (assertion) at pre-fix | E       tmp_path=PosixPath('/tmp/pytest-of-pwwang/pytest-482/test_init_pipeline_data_orders0'), |
| `tests/property/test_report_manager_property.py::test_init_pipeline_data_rewrites_only_on_change` | `9e479e8a369e6c68b8446c823610df3fe78bcfc2` | failed (assertion) at pre-fix | E       monkeypatch=<_pytest.monkeypatch.MonkeyPatch object at 0x70a604c148c0>, |
| `tests/property/test_report_manager_property.py::test_npm_build_no_collapse_procs` | `a329ca14b8cf3e3c3e883e2ecf95875f6d2232e8` | failed (assertion) at pre-fix | E       tmp_path=PosixPath('/tmp/pytest-of-pwwang/pytest-484/test_npm_build_no_collapse_pro0'), |
| `tests/property/test_report_manager_property.py::test_npm_build_error_handling` | `4d072c0fd42a3fa70fcb81418496cddca6784f51` | failed (assertion) at pre-fix | E   SystemExit: 1 |
| `tests/property/test_report_manager_property.py::test_npm_build_home_page_cache_checks_dest` | `1c7985cc58e9ccf15b5eb91e57be3ef80c4eb951` | failed (assertion) at pre-fix | E   Failing test case: test_npm_build_home_page_cache_checks_dest( |
| `tests/property/test_report_manager_property.py::test_setup_dirs_extlibs_and_symlinks` | `dc8a61a2bc5bd66574dba8c45dee5b5b62a6faff` | failed (assertion) at pre-fix | E    +  and   PosixPath('/tmp/pytest-of-pwwang/pytest-487/test_setup_dirs_extlibs_and_sy0/missing/real/out/REPORTS') = resolve() |
| `tests/property/test_report_manager_property.py::test_render_page_writes_toc_json_for_every_page` | `2147865c073d11bbb4022e5070ea9f2e56865619` | errored at pre-fix | E   ModuleNotFoundError: No module named 'cmdy' |
| `tests/property/test_report_manager_property.py::test_plugin_force_export_sets_export_only_when_wanted` | `75c3b3a76bafdafda8525af6a9ca11d517fcad86` | errored at pre-fix | E   ModuleNotFoundError: No module named 'cmdy' |
| `tests/property/test_report_manager_property.py::test_cli_update_copies_manifest_files` | `e7ca05bf877cd9c7ae10bcfb9fb533ab0c5f84bf` | errored at pre-fix | from cloudpathlib.exceptions import OverwriteNewerCloudError |

Summary: 30 mapped tests; errored: 20, failed (assertion): 10.
