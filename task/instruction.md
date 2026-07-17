# Access Log Report

There is an Nginx/Apache-style access log at /app/access.log. Each line
follows the combined log format, for example:

192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

Write a program, in any language, that reads /app/access.log and writes a
JSON report to /app/report.json. The report must be a JSON object with
exactly these three keys:

{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}

- total_requests — an integer.
- unique_ips — an integer.
- top_path — a string.

Blank lines in the log must be skipped: they do not count toward
total_requests and must not cause your program to crash.

## Success criteria (checked by the verifier)

1. /app/report.json exists and its contents are valid JSON.
2. total_requests equals the exact number of non-blank lines in
   /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in the
   log, where the client IP is the first space-separated field of each
   line.
4. top_path equals the request path that appears most often across all
   lines, where the path is the second token inside the quoted request
   portion of the line (e.g. the /index.html in "GET /index.html
   HTTP/1.1").
