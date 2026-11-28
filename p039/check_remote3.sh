#!/bin/bash
OPTS=(-i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p")
ssh "${OPTS[@]}" wbic16@100.93.140.59 'grep -E "EXIT|ALL_DONE|currentRegistry_accurate|propext" ~/p039_lake.log'
