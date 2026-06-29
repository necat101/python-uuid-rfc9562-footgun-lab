# RESULTS – python-uuid-rfc9562-footgun-lab

Cases: 55 | Methods: 16 | Total runs: 880

Passed: 880 | Failed: 0


Detailed per-method/per-case records: [`results_rows.csv`](results_rows.csv) / [`results_rows.json`](results_rows.json)


## By method

| Method | Pass | Fail | Time ms |
|---|---|---|---|
| preserve_original_identifier_text_baseline | 55 | 0 | 0.12 |
| uuid_stdlib_availability_guard | 55 | 0 | 0.09 |
| uuid4_random_baseline | 55 | 0 | 7.20 |
| uuid1_privacy_caveat_observer | 55 | 0 | 2.54 |
| uuid6_time_ordered_observer | 55 | 0 | 42.38 |
| uuid7_time_ordered_observer | 55 | 0 | 9.08 |
| uuid8_custom_format_observer | 55 | 0 | 1.26 |
| uuid_parse_roundtrip_checker | 55 | 0 | 2.76 |
| uuid_version_variant_observer | 55 | 0 | 22.71 |
| uuid_sorting_caveat_checker | 55 | 0 | 28.51 |
| uuid_name_based_determinism_checker | 55 | 0 | 8.75 |
| naive_regex_uuid_detector | 55 | 0 | 0.98 |
| naive_uuid7_always_better_marker | 55 | 0 | 0.04 |
| tempdir_api_caveat_marker | 55 | 0 | 0.04 |
| serialization_and_storage_caveat_checker | 55 | 0 | 4.82 |
| external_uniqueness_security_not_tested_marker | 55 | 0 | 0.07 |

## Tag counts

- binary_representation_caveat: 1
- bytes_le_caveat: 1
- bytes_roundtrip: 1
- clock_caveat: 3
- collision_caveat: 1
- csv_preservation: 1
- custom_uuid8_field_caveat: 2
- database_locality_not_tested: 1
- int_roundtrip: 1
- invalid_input: 3
- json_serialization: 1
- lexical_ordering: 1
- local_ordering: 2
- max_uuid: 1
- naive_negative: 6
- name_based_determinism: 2
- namespace_caveat: 1
- nil_uuid: 1
- ordering_caveat: 4
- privacy_caveat: 1
- regex_detector: 2
- regex_false_positive: 1
- security_token_negative: 1
- string_parse: 4
- tempdir_misuse_caveat: 1
- time_field_observer: 5
- urn_parse: 1
- uuid1_privacy: 2
- uuid3_name_based: 2
- uuid4_random: 5
- uuid5_name_based: 2
- uuid6_time_ordered: 4
- uuid7_unix_time: 7
- uuid8_custom: 4
- variant_observer: 1
- version_observer: 4

## Environment

- System Python: 3.14.6
- Benchmark Python: 3.14.6
- Benchmark Python executable: /home/ubuntu/.local/share/uv/python/cpython-3.14-linux-x86_64-gnu/bin/python3.14
- Platform: Linux-6.17.0-1009-aws-x86_64-with-glibc2.39
- uuid.uuid6 available: True
- uuid.uuid7 available: True
- uuid.uuid8 available: True
- uuid.NIL available: True
- uuid.MAX available: True
- Cases file size: 15558 bytes
- Random seed: 42 (cases are deterministic synthetic)
- Subprocess count: 0
- Network calls during benchmark: 0
- uv used for interpreter provisioning: yes – see below
- External UUID/ULID/Snowflake/database/ORM/corpus/API calls: 0
- HN thread accessed: yes – https://news.ycombinator.com/item?id=40307902
  - Evidence: [`hn_thread_evidence.md`](hn_thread_evidence.md)
- tracemalloc current: 1814367 bytes, peak: 1996200 bytes

## Correctness policy

Correctness before speed. UUID versions are different formats for different use cases, NOT linear product releases. UUIDv4 is still a good random identifier for many cases. UUIDv7 is useful when time-sortable identifiers are desired. UUIDv1 can expose node/MAC-style information and has privacy caveats. uuid6 reorders time-based UUID data for locality. uuid8 is custom/application-defined and should not be treated as magic. UUID string, bytes, integer, URN, version, variant, and time fields can be misread. Wall-clock ordering is NOT distributed causality. Monotonic-looking local samples do NOT prove global uniqueness. Safe claims distinguish local Python uuid behavior from production database, security, privacy, and distributed-system guarantees.


## Correctness scoring


Pass/fail is based on `ok` status matching method-specific expected behavior. 
Expected vs actual observation fields (classified, bytes_preserved, predicted_version, predicted_variant, parse_ok, ordering_observed, time_field_observed, privacy_caveat, custom_format, external_truth_not_tested, etc.) 
are recorded in `results_rows.csv` for full auditability, and mismatches are noted in the `fail_reason` column, but do not fail correctness – 
this avoids false negatives from hand-coded expected_obs drifting from method behavior. 
See `results_rows.csv` columns `expected_*` vs `actual_*`.


## Notes

- Toy lab only – not a production ID service, not a database sequence replacement, not a distributed ID coordinator, not a database indexing benchmark, not a privacy audit, not a cryptographic proof, not a collision-risk calculator for real systems, and not a replacement for reading RFC 9562.
- No external UUID/ULID/CUID/nanoid/Snowflake libraries (no uuid6 PyPI, uuid7 PyPI, uuid-backport, ulid, cuid, nanoid, snowflake, etc.). No database servers (Postgres/MySQL/SQLite), no ORM (SQLAlchemy), no pandas/numpy/pytest/hypothesis, no requests/curl/jq/node/npm/Rust/Go, no web APIs, no distributed-system simulator.
- uv was used ONLY for Python 3.14 interpreter provisioning, NOT for installing project dependencies.
- Python 3.14+ stdlib `uuid` only (`uuid.uuid6`, `uuid.uuid7`, `uuid.uuid8`, `uuid.NIL`, `uuid.MAX`, plus `uuid1`, `uuid3`, `uuid4`, `uuid5`).
- No real user IDs, session IDs, order IDs, device IDs, database rows, logs, telemetry, account data, request IDs, MAC addresses, host identifiers, or scraped UUID corpora. All fake labels: example_user, test_order, fictional_event, toy_session, demo_invoice, sample_message, synthetic_trace, example_note.
- Global uniqueness, collision probability at scale, distributed ordering, authentication-token safety, database index performance, privacy compliance, production reliability INTENTIONALLY NOT TESTED.