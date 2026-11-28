#!/bin/bash
OPTS=(-i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p")
ssh "${OPTS[@]}" wbic16@100.93.140.59 'ps aux | grep -E "lake|lean" | grep -v grep | head -5; echo ---; wc -l ~/p039_lake.log; tail -3 ~/p039_lake.log; free -g | head -2'
