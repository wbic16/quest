#!/bin/sh
# Paper 101 house check: run the checkfile harness on ni-knight against the
# staged pass directory (files identical by hash to the local pass dir).
set -e
cat > /tmp/p107-remote-check.sh <<'EOS'
#!/bin/sh
cd /home/wbic16/p107-check && /home/wbic16/moat-prep-build/target/release/moat-prep check p107.check; echo EXIT=$?
EOS
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  /tmp/p107-remote-check.sh wbic16@100.93.140.59:/home/wbic16/p107-remote-check.sh
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  wbic16@100.93.140.59 'rm -rf /home/wbic16/p107-check && mkdir -p /home/wbic16/p107-check'
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  /home/hatch/workspace/thirst-quest/p107/p107.check \
  /home/hatch/workspace/thirst-quest/p107/before.phext \
  /home/hatch/workspace/thirst-quest/p107/paper.txt \
  /home/hatch/workspace/thirst-quest/p107/paper.html \
  /home/hatch/workspace/thirst-quest/p107/abs.html \
  /home/hatch/workspace/thirst-quest/network/queue.jsonl \
  wbic16@100.93.140.59:/home/wbic16/p107-check/
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  wbic16@100.93.140.59 'sh /home/wbic16/p107-remote-check.sh'
