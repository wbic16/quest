#!/bin/bash
for pid in $(ps -eo pid,stat,comm | awk '$2 ~ /^T/ {print $1}'); do
  cmd=$(tr '\0' ' ' < /proc/$pid/cmdline 2>/dev/null)
  case "$cmd" in *pkill*STOP*) echo "killing stuck shell $pid: $cmd"; kill -CONT $pid; kill -TERM $pid;; esac
done
echo done
