#!/bin/sh
# Paper 101 house check: run the checkfile harness on ni-knight against the
# staged pass directory (files identical by hash to the local pass dir).
set -e
cat > /tmp/p106-remote-check.sh <<'EOS'
#!/bin/sh
cd /home/wbic16/p106-check && /home/wbic16/moat-prep-build/target/release/moat-prep check p106.check; echo EXIT=$?
EOS
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  /tmp/p106-remote-check.sh wbic16@100.93.140.59:/home/wbic16/p106-remote-check.sh
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  wbic16@100.93.140.59 'rm -rf /home/wbic16/p106-check && mkdir -p /home/wbic16/p106-check'
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  /home/hatch/workspace/thirst-quest/p106/p106.check \
  /home/hatch/workspace/thirst-quest/p106/before.phext \
  /home/hatch/workspace/thirst-quest/p106/paper.txt \
  /home/hatch/workspace/thirst-quest/p106/paper.html \
  /home/hatch/workspace/thirst-quest/p106/abs.html \
  /home/hatch/workspace/thirst-quest/network/queue.jsonl \
  wbic16@100.93.140.59:/home/wbic16/p106-check/
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  wbic16@100.93.140.59 'sh /home/wbic16/p106-remote-check.sh'
