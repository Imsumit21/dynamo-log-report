An Apache-style access log is available at `/app/access.log`. Parse it and write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer): total number of log lines
- `unique_ips` (integer): count of distinct client IP addresses
- `top_path` (string): the request path with the highest number of hits

Success criteria:
1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` equals the total number of entries in the log.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` is the string path that appears most frequently across all requests.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
