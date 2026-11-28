#!/bin/bash
# Transfer P045 phext pair to ni-knight and run the TLUF solver leg.
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p045-before.phext' < /home/hatch/workspace/thirst-quest/p045/before.phext; then
    echo "before transferred (attempt $attempt)"; break
  fi
  echo "before attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p045-after.phext' < /home/hatch/workspace/research-tracker/research.phext; then
    echo "after transferred (attempt $attempt)"; break
  fi
  echo "after attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'cat > run_tluf.sh && chmod +x run_tluf.sh' < /home/hatch/workspace/thirst-quest/p045/run_tluf.sh
echo "=== RUN ==="
"${SSH[@]}" './run_tluf.sh'
