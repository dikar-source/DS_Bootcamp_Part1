#!/bin/sh
first=true
for file in *.csv; do
    if [ "$file" = "all.csv" ]; then
        continue
    fi
    if $first; then
        cat "$file" > all.csv
        first=false
    else
        tail -n +2 "$file" >> all.csv
    fi
done