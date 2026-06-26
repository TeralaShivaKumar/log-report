An Apache-style access log is available at `/app/access.log`.

Parse the log and write a JSON report to `/app/report.json` containing exactly these three keys:

- `total_requests` — integer: total number of log lines
- `unique_ips` — integer: number of distinct client IP addresses
- `top_path` — string: the URL path that received the most requests

Success criteria:
1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` equals the exact count of log entries.
3. `unique_ips` equals the exact count of distinct IP addresses.
4. `top_path` is the single most-requested URL path (string, e.g. `"/index.html"`).
