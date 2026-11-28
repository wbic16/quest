#!/bin/bash
n=0
for pid in $(ps -eo pid,stat,comm | awk '$2 ~ /^T/ {print $1}'); do
  exe=$(readlink /proc/$pid/exe 2>/dev/null)
  case "$exe" in *v4.33.1*) kill -CONT $pid; n=$((n+1));; esac
done
echo "resumed $n processes"
sleep 5
find ~/rh-artifact/x/lean/.lake/build -name '*.olean' | wc -l
