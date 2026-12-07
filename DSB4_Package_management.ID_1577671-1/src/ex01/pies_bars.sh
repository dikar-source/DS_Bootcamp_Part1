#!/bin/bash
if [ -z "$1" ]; then
    echo "Not file"
    exit 1
fi
echo -e "\033[36m■ Pies\t\033[35m■ Bars\033[0m"
termgraph "$1" --color {cyan,magenta}