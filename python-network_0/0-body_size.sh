#!/bin/bash
# Displays the size of the response body in bytes
curl -sI "$1" | grep -i content-length | awk '{print $2}' | tr -d '\r'
