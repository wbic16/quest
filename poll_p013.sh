#!/bin/bash
tail -30 ~/p013_lake.log 2>/dev/null || echo "no log yet"
pgrep -af "lake|lean" >/dev/null && echo "STATUS: RUNNING" || echo "STATUS: NOT RUNNING"
