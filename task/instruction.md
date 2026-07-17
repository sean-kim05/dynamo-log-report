A web-server access log in the common Apache/NGINX format is at `/app/access.log`. Read it and write a short summary report.

Save the report as JSON to `/app/report.json`. It must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the number of request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses. The client IP is the first whitespace-separated field on each line.
- `top_path` (string): the request path that appears most often, taken from the request line (the path after the HTTP method, e.g. `/index.html`). Report it as the exact path string.

Success criteria:

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the total number of request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` is the single most frequently requested path.
