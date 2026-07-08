There is an Apache access log at /app/access.log.

Analyze the log and generate a JSON report at /app/report.json.

Success criteria:

1. The report must be a valid JSON object.
2. The report must contain exactly the following fields:
   - total_requests (integer): the total number of log entries.
   - unique_ips (integer): the number of unique client IP addresses.
   - top_path (string): the most frequently requested request path.
3. Do not include any additional fields.
4. Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.