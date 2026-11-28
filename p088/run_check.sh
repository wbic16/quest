#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p088
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p088-xiao.txt" < xiao.txt; then echo "xiao transferred (attempt $attempt)"; break; fi
  echo "xiao attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p088.check" < p088.check; then echo "checkfile transferred (attempt $attempt)"; break; fi
  echo "checkfile attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep
sha256sum ~/p088-paper.txt ~/p088-xiao.txt ~/p088-citing036.txt
$BIN check ~/p088.check > ~/p088-checkfile-run.txt 2>&1; echo "check exit: $?"; tail -3 ~/p088-checkfile-run.txt'
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat ~/p088-checkfile-run.txt" > checkfile_run.txt 2>/dev/null && [ -s checkfile_run.txt ]; then echo "run pulled (attempt $attempt)"; break; fi
  echo "pull attempt $attempt failed"; sleep 4
done
