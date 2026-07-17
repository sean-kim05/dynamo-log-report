# dynamo/log-report

A corrected **Harbor / Terminal-Bench 2** task.

**Task:** parse an Apache/NGINX-style access log into a small JSON summary report
with keys `total_requests`, `unique_ips`, and `top_path`.

## Layout

```
task/
├── task.toml              # TB2 config: artifacts=["/app/report.json"], metadata, timeouts, resources
├── instruction.md         # agent brief with 4 numbered success criteria
├── environment/
│   ├── Dockerfile         # approved base pinned by @sha256; pytest+ctrf baked in; no leaked solution
│   └── access.log         # input log
├── solution/
│   ├── solve.sh           # oracle entrypoint (runs solve.py)
│   └── solve.py           # reference solution
└── tests/
    ├── test.sh            # runs pytest; writes reward.txt + ctrf.json to /logs/verifier/
    └── test_outputs.py    # asserts real values; one test per instruction criterion
```

## Verify

```
cd task
harbor run -p . -a oracle     # reference solution -> reward 1.0
harbor run -p . --agent nop   # no-op agent        -> reward 0.0
```
