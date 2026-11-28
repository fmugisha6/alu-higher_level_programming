# Python - Network #1

Scripts that fetch and send data over HTTP using `urllib` (tasks 0 to 3) and
the `requests` package (tasks 4 to 9): reading headers, POST requests, error
codes, JSON APIs, and Basic Authentication with the GitHub API.

## Usage

    ./1-hbtn_header.py https://intranet.hbtn.io
    ./8-json_api.py a

| File | Description |
|------|-------------|
| 0-hbtn_status.py | Fetches a status page with urllib |
| 1-hbtn_header.py | Displays the X-Request-Id header (urllib) |
| 2-post_email.py | POSTs an email (urllib) |
| 3-error_code.py | Handles HTTPError and prints the code (urllib) |
| 4-hbtn_status.py | Fetches a status page with requests |
| 5-hbtn_header.py | Displays the X-Request-Id header (requests) |
| 6-post_email.py | POSTs an email (requests) |
| 7-error_code.py | Prints the error code for status 400+ (requests) |
| 8-json_api.py | Searches a user and handles bad JSON |
| 10-my_github.py | Displays your GitHub id with Basic Authentication |
