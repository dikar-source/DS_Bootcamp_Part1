#!/bin/sh

VACANCY="$1"

REPLACE=$(echo "$VACANCY" | sed 's/ /%20/g')

URL="https://api.hh.ru/vacancies?text=${REPLACE}&per_page=20"

curl -s -H "User-Agent: api-test-agent/1.0" "$URL" | jq '.' > hh.json