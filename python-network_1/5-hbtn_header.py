#!/usr/bin/python3
"""Displays the X-Request-Id header of the response from a given URL."""
import requests
import sys

if __name__ == "__main__":
    response = requests.get(sys.argv[1])
    print(response.headers.get("X-Request-Id"))
