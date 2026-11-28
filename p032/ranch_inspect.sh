#!/bin/bash
cd ~/rh-artifact
echo "=== listing summary ==="
tar tzvf lean.tar.gz > listing.txt 2>tar_err.txt; echo "tar list exit: $?"; head -3 tar_err.txt
wc -l listing.txt
awk '{s+=$3} END {print "total uncompressed bytes:", s}' listing.txt
echo "=== top-level entries ==="
tar tzf lean.tar.gz | cut -d/ -f1 | sort -u | head -20
echo "=== extension counts ==="
tar tzf lean.tar.gz | sed 's/.*\.//' | sort | uniq -c | sort -rn | head -15
echo "=== key files ==="
tar tzf lean.tar.gz | grep -E "lakefile|lean-toolchain|README|\.toml|Main|main" | head -30
