#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p094
for f in p094.check book-record.txt citing036.txt citing086.txt; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p094-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'mkdir -p ~/p094check && cd ~/p094check && cp ~/p094-p094.check p094.check && cp ~/p094-book-record.txt book-record.txt && cp ~/p094-citing036.txt citing036.txt && cp ~/p094-citing086.txt citing086.txt && ~/moat-prep-build/target/release/moat-prep check p094.check; echo "check exit: $?"'
