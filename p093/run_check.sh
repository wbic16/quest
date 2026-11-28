#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p093
for f in p093.check paper.txt citing036.txt citing082.txt book-record.txt repair-record.txt; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p093-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'mkdir -p ~/p093check && cd ~/p093check && cp ~/p093-p093.check p093.check && cp ~/p093-paper.txt paper.txt && cp ~/p093-citing036.txt citing036.txt && cp ~/p093-citing082.txt citing082.txt && cp ~/p093-book-record.txt book-record.txt && cp ~/p093-repair-record.txt repair-record.txt && ~/moat-prep-build/target/release/moat-prep check p093.check; echo "check exit: $?"'
