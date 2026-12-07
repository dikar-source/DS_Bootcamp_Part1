#!/bin/sh
WAY="../ex03/hh_positions.csv"
tail -n +2 "$WAY" | cut -d',' -f2 | sed 's/T.*//' | sed 's/"//' | sort -u | while read data; do
    head -n 1 "$WAY" > "${data}.csv"
    grep "$data" "$WAY" >> "${data}.csv"
done