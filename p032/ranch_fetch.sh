#!/bin/bash
set -x
df -h ~ | tail -1
free -g | head -2
nproc
mkdir -p ~/rh-artifact/parts && cd ~/rh-artifact/parts
for i in 01 02 03 04 05 06 07 08 09 10 11 12 13 14; do
  if [ ! -f lean.tar.gz.part$i ]; then
    curl -s --retry 2 -o lean.tar.gz.part$i "https://alpo.ge/lean.tar.gz.part$i" || echo "FAILED part$i"
    sleep 2
  fi
done
ls -la
sha256sum lean.tar.gz.part* > ~/rh-artifact/parts.sha256
cat ~/rh-artifact/parts.sha256
cat lean.tar.gz.part* > ~/rh-artifact/lean.tar.gz
sha256sum ~/rh-artifact/lean.tar.gz
ls -la ~/rh-artifact/
