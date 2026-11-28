#!/bin/sh
# Paper 104 house check: run the checkfile harness on ni-knight against the
# staged pass directory (files identical by hash to the local pass dir).
set -e
cat > /tmp/p109-remote-check.sh <<'EOS2'
#!/bin/sh
cd /home/wbic16/p109-check && /home/wbic16/moat-prep-build/target/release/moat-prep check p109.check; echo EXIT=$?
EOS2
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  /tmp/p109-remote-check.sh wbic16@100.93.140.59:/home/wbic16/p109-remote-check.sh
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  wbic16@100.93.140.59 'rm -rf /home/wbic16/p109-check && mkdir -p /home/wbic16/p109-check'
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  /home/hatch/workspace/thirst-quest/p109/p109.check \
  /home/hatch/workspace/thirst-quest/p109/before.phext \
  /home/hatch/workspace/thirst-quest/p109/paper.txt \
  /home/hatch/workspace/thirst-quest/p109/queue.jsonl \
  wbic16@100.93.140.59:/home/wbic16/p109-check/
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  wbic16@100.93.140.59 'sh /home/wbic16/p109-remote-check.sh'
