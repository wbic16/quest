#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for f in olympiadbench.txt p057.check; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p057-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'cd ~ && mv p057-olympiadbench.txt olympiadbench.txt && mv p057-p057.check p057.check && ./moat-prep-build/target/release/moat-prep check p057.check > p057-check-out.txt 2>&1; echo "check exit: $?"; tail -4 p057-check-out.txt'
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat p057-check-out.txt' > check_run.txt; then echo "check output pulled (attempt $attempt)"; break; fi
  sleep 4
done
