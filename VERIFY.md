# VERIFY.md

Fresh-clone verification – python-uuid-rfc9562-footgun-lab

## Commit verified

```
a5aee97106f4a96b681a41b59b0737b5b3e9ecb6
python-uuid-rfc9562-footgun-lab – initial
```

## Fresh clone transcript

This lab **requires Python 3.14+** for `uuid.uuid6`, `uuid.uuid7`, `uuid.uuid8`, `uuid.NIL`, `uuid.MAX` (PEP 786 / RFC 9562). The transcript below uses `uv run --python 3.14` to provision/run CPython 3.14. uv was used **only for interpreter provisioning**, NOT for installing project dependencies.

```bash
$ git clone https://github.com/necat101/python-uuid-rfc9562-footgun-lab.git verify_uuid
Cloning into 'verify_uuid'...

$ cd verify_uuid

$ uv run --python 3.14 python -c "import sys, uuid; print(sys.version.split()[0]); print(uuid.uuid6()); print(uuid.uuid7()); print(uuid.uuid8(0x12345678, 0x9abc, 0xdef0)); print(uuid.NIL); print(uuid.MAX)"
3.14.6
1f173714-6920-6ec6-b5c6-0636bcf14221
019f1197-a18d-7185-9445-54db3fb097b4
00001234-5678-8abc-8000-00000000def0
00000000-0000-0000-0000-000000000000
ffffffff-ffff-ffff-ffff-ffffffffffff

$ uv run --python 3.14 python -m py_compile generate_cases.py run_lab.py

$ uv run --python 3.14 python generate_cases.py
Generated 55 cases
Wrote cases.json

$ uv run --python 3.14 python run_lab.py
Passed 880/880, failed 0
Wrote RESULTS.md, results_rows.csv (880 rows), results_rows.json
```

Exit code: 0

## Environment

- System Python: 3.12.3
- Benchmark Python: 3.14.6 (via `uv run --python 3.14`)
- Benchmark Python executable: `/home/ubuntu/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/bin/python3.14`
- Platform: Linux-6.17.0-1009-aws-x86_64-with-glibc2.39
- uuid.uuid6 available: True
- uuid.uuid7 available: True
- uuid.uuid8 available: True
- uuid.NIL available: True
- uuid.MAX available: True
- Cases: 55 | Methods: 16 | Total runs: 880
- Network calls during benchmark: 0
- Subprocess count: 0
- uv used for interpreter provisioning: yes
- External UUID/ULID/Snowflake/database/ORM/corpus/API calls: 0

## Artifacts produced

- `cases.json` – 55 deterministic synthetic UUID cases
- `RESULTS.md` – summary tables
- `results_rows.csv` – 880 rows, full per-method/per-case records
- `results_rows.json` – same data as JSON

All artifacts match the committed versions (modulo timestamps / tracemalloc memory counters in RESULTS.md).

## Interpreter provisioning note

`uv` was used to obtain/run CPython 3.14 (`uv run --python 3.14 …`). No pip, uv, or other package manager was used to install project dependencies (uuid6 PyPI, uuid7 PyPI, uuid-backport, ulid, cuid, nanoid, snowflake, sqlalchemy, numpy, pandas, etc.). The lab uses Python 3.14+ stdlib `uuid` only. Network use occurred only during `uv python install 3.14` (one-time interpreter download, before the benchmark). No network calls occurred during `generate_cases.py` or `run_lab.py`.
