#!/bin/bash
set -eu
cd ~/p097run
cp ~/workspace/thirst-quest/p097/after.phext after.phext
~/tluf-solver-build/target/release/tluf-solver check after.phext
~/tluf-solver-build/target/release/tluf-solver preserve before.phext after.phext
