There is an Apache-style access log at `/app/access.log`. Parse it and write a JSON
summary report to `/app/report.json`.

The report must be a JSON object with exactly these three keys:

- `total_requests` — integer: total number of lines in the log.
- `unique_ips` — integer: number of distinct client IP addresses.
- `top_path` — string: the URL path with the highest request count.

Example output:

{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` equals the total number of log lines.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` equals the most frequently requested URL path.