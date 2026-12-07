#!/bin/sh
head -n 1 ../ex01/hh.csv > hh_positions.csv
tail -n +2 ../ex01/hh.csv | sed 's/,\(true\|false\),/,"\1",/g' | awk -F '","' '{
    id = substr($1, 2)
    date = $2
    name = $3
    has_test = $4
    url = substr($5, 1, length($5)-1)

    level = ""
    if (name ~ /[Jj]unior/) level = "Junior"
    if (name ~ /[Mm]iddle/) level = (level == "" ? "Middle" : level "/Middle")
    if (name ~ /[Ss]enior/) level = (level == "" ? "Senior" : level "/Senior")
    if (level == "") level = "-"

    printf "\"%s\",\"%s\",\"%s\",%s,\"%s\"\n", id, date, level, has_test, url
}' | sort -t',' -k2 -k1 >> hh_positions.csv