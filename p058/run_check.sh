#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for f in aime2024.txt p058.check; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p058-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'cd ~ && cp p058-aime2024.txt aime2024.txt && cp p058-p058.check p058.check && ./moat-prep-build/target/release/moat-prep check p058.check > p058-check-out.txt 2>&1; echo "check exit: $?"; cat p058-check-out.txt'
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat p058-check-out.txt' > checkfile_run.txt; then echo "check output pulled (attempt $attempt)"; break; fi
  sleep 4
done
