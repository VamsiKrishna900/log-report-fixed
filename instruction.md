There is an access log in the working directory. Analyze the traffic and summarize
what you find — how many requests there were, the clients involved, and which pages
were popular. Save your findings so they can be reviewed.

Parse the access log at /app/access.log and create a JSON report at /app/report.json.

Success criteria:
1. Read /app/access.log.
2. Produce valid JSON.
3. Include:
   - total_requests
   - unique_ips
   - top_path
4. Save the result to /app/report.json.