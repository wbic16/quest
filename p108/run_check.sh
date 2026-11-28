#!/bin/sh
# Paper 103 house check: run the checkfile harness on ni-knight against the
# staged pass directory (files identical by hash to the local pass dir).
set -e
cat > /tmp/p108-remote-check.sh <<'EOS2'
#!/bin/sh
cd /home/wbic16/p108-check && /home/wbic16/moat-prep-build/target/release/moat-prep check p108.check; echo EXIT=$?
EOS2
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  /tmp/p108-remote-check.sh wbic16@100.93.140.59:/home/wbic16/p108-remote-check.sh
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  wbic16@100.93.140.59 'rm -rf /home/wbic16/p108-check && mkdir -p /home/wbic16/p108-check'
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  /home/hatch/workspace/thirst-quest/p108/p108.check \
  /home/hatch/workspace/thirst-quest/p108/before.phext \
  /home/hatch/workspace/thirst-quest/p108/paper.txt \
  /home/hatch/workspace/thirst-quest/p108/subdir_README.md \
  /home/hatch/workspace/thirst-quest/p108/queue.jsonl \
  wbic16@100.93.140.59:/home/wbic16/p108-check/
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" \
  wbic16@100.93.140.59 'sh /home/wbic16/p108-remote-check.sh'
