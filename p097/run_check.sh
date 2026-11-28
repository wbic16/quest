#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p097
"${SSH[@]}" 'mkdir -p ~/p097run'
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p097run/paper.txt" < paper.txt; then echo "paper.txt transferred (attempt $attempt)"; break; fi
  echo "paper.txt attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p097run/citing036.txt" < ../p096/citing036.txt; then echo "citing036 transferred (attempt $attempt)"; break; fi
  echo "citing036 attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p097run/citing082.txt" < ../p096/citing082.txt; then echo "citing082 transferred (attempt $attempt)"; break; fi
  echo "citing082 attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p097run/citing084.txt" < citing084.txt; then echo "citing084 transferred (attempt $attempt)"; break; fi
  echo "citing084 attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p097run/before.phext" < before.phext; then echo "before.phext transferred (attempt $attempt)"; break; fi
  echo "before.phext attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p097run/queue.jsonl" < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p097run/p097.check" < p097.check; then echo "checkfile transferred (attempt $attempt)"; break; fi
  echo "checkfile attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'cd ~/p097run && sha256sum paper.txt citing036.txt citing082.txt citing084.txt before.phext queue.jsonl && ~/moat-prep-build/target/release/moat-prep check p097.check'
