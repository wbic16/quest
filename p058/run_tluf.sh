#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p058-after.phext" < /home/hatch/workspace/research-tracker/research.phext; then echo "after transferred (attempt $attempt)"; break; fi
  sleep 4
done
"${SSH[@]}" 'BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1); echo "binary: $BIN"; sha256sum ~/p058-before.phext ~/p058-after.phext; echo "=== CHECK ==="; "$BIN" check ~/p058-after.phext; echo "check exit: $?"; echo "=== PRESERVE ==="; "$BIN" preserve ~/p058-before.phext ~/p058-after.phext; echo "preserve exit: $?"; echo "=== ARITH AFTER ==="; ~/moat-prep-build/target/release/moat-prep arith ~/p058-after.phext'
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat p058-after.phext > /dev/null; echo done' >/dev/null 2>&1; then break; fi
  sleep 4
done
