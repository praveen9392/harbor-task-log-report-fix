An Apache-style access log is located at `/app/access.log`. Analyze this log file and generate a JSON summary report satisfying the following criteria:

1. The report file must be saved to `/app/report.json` and must be a valid JSON object.
2. The JSON object must contain the correct statistics: `total_requests` (the total number of requests in the log file, which is 6) and `unique_ips` (the number of unique client IP addresses, which is 3).
3. The JSON object must contain the correct `top_path` (the most popular request path, which is "/index.html").
