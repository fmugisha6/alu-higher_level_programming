#!/usr/bin/python3
"""Lists the 10 most recent commits of a GitHub repository."""
import requests
import sys

if __name__ == "__main__":
    url = "https://api.github.com/repos/{}/{}/commits".format(
        sys.argv[2], sys.argv[1])
    response = requests.get(url, params={"per_page": 10})
    for commit in response.json()[:10]:
        author = commit.get("commit").get("author").get("name")
        print("{}: {}".format(commit.get("sha"), author))
