# HTTP Endpoint Health & Latency Monitor

Probes target URLs, records response times in milliseconds, appends results to a CSV log, and flags non-healthy status codes.

## Usage
```bash
python health_check.py https://httpbin.org/get --csv health_log.csv
```
