#!/bin/bash
set -e
OPTS=(-i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p")
HOST=wbic16@100.93.140.59
ssh "${OPTS[@]}" $HOST 'mkdir -p ~/p040-stage && rm -rf ~/p040-stage/epistemic'
scp "${OPTS[@]}" -r ~/workspace/research-tracker/epistemic $HOST:~/p040-stage/epistemic
scp "${OPTS[@]}" ~/workspace/thirst-quest/splice_registry.py $HOST:~/splice_registry.py
scp "${OPTS[@]}" ~/workspace/research-tracker/epistemic/RegistryData.lean $HOST:~/RegistryData.lean
scp "${OPTS[@]}" ~/workspace/thirst-quest/p040/run_p040_remote.sh $HOST:~/run_p040_remote.sh
ssh "${OPTS[@]}" $HOST 'chmod +x ~/run_p040_remote.sh && bash ~/run_p040_remote.sh'
