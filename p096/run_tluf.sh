#!/bin/bash
set -eu
cd ~/p096run
cp ~/workspace/research-tracker/research.phext after.phext
~/tluf-solver-build/target/release/tluf-solver check after.phext
~/tluf-solver-build/target/release/tluf-solver preserve before.phext after.phext
