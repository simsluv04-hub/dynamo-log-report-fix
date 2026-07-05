There is an Apache-style access log at `access.log` in the working directory.

Analyze the traffic in the log and produce a summary report with exactly these
three findings:

1. **Total requests** - the total number of log lines (requests) in the file.
2. **Unique clients** - the number of distinct client IP addresses that made requests.
3. **Most popular page** - the request path (e.g. `/index.html`) that appears
   most often across all requests.

Save these findings as a JSON file at `/app/report.json` with exactly this
schema:

{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}

Example (values are illustrative, not the answer):

{"total_requests": 42, "unique_ips": 7, "top_path": "/home"}
