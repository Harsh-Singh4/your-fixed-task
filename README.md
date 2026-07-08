# Log Report Task

## Overview

This task requires analyzing an Apache-style access log and generating a JSON summary report.

The input log is available at:

```
/app/access.log
```

The solution must produce:

```
/app/report.json
```

containing summary statistics about the traffic.

---

## Task Requirements

The generated report must contain exactly these fields:

- `total_requests` — Total number of log entries.
- `unique_ips` — Number of unique client IP addresses.
- `top_path` — Most frequently requested request path.

The input file must not be modified.

---

## Environment

- Python 3.13
- Pytest 8.4.1
- pytest-json-ctrf 0.3.5

The environment is defined in:

```
environment/Dockerfile
```

---

## Verification

The verifier checks that:

1. `/app/report.json` exists.
2. The JSON contains exactly the required fields.
3. `total_requests` is correct.
4. `unique_ips` is correct.
5. `top_path` is correct.

A successful run writes:

```
/logs/verifier/reward.txt
```

with a value of `1`.

---

## Running the Task

Oracle solution:

```bash
harbor run -p . --agent oracle
```

Expected reward:

```
1.0
```

No-op agent:

```bash
harbor run -p . --agent nop
```

Expected reward:

```
0.0
```