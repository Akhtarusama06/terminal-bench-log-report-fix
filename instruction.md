# Log Report

An Apache-style access log is provided at:

`/app/access.log`

Read the log and generate a JSON report at:

`/app/report.json`

The output must be a valid JSON object.

## Success Criteria

1. Create `/app/report.json`, and ensure it contains valid JSON.

2. The JSON object must contain exactly these three fields:
   - `total_requests`
   - `unique_ips`
   - `top_path`

3. The values in the JSON object must exactly match the contents of `/app/access.log`:
   - `total_requests`: `6`
   - `unique_ips`: `3`
   - `top_path`: `"/index.html"`
