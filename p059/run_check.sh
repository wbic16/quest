#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p059
for f in paper.txt p059.check; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p059-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'cd ~ && cp p059-paper.txt paper.txt && cp p059-p059.check p059.check && ./moat-prep-build/target/release/moat-prep check p059.check > p059-check-out.txt 2>&1; echo "check exit: $?"; cat p059-check-out.txt'
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat p059-check-out.txt' > checkfile_run.txt; then echo "check output pulled (attempt $attempt)"; break; fi
  sleep 4
done
