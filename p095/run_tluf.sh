#!/bin/bash
set -e
cd ~/p095run
~/tluf-solver-build/target/release/tluf-solver check after.phext
~/tluf-solver-build/target/release/tluf-solver preserve before.phext after.phext
