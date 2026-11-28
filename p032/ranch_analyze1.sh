#!/bin/bash
cd ~/rh-artifact/x/lean
echo "=== Statements.lean (wc) ==="; wc -l src/Statements.lean src/Main.lean
echo "=== Main.lean ==="; cat src/Main.lean
echo "=== Statements.lean head ==="; head -120 src/Statements.lean
