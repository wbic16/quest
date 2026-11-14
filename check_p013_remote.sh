#!/bin/bash
echo "--- processes ---"
pgrep -af "lake|lean" || echo "no lake/lean processes"
echo "--- build dir ---"
ls -la ~/research-tracker-epistemic-p013/.lake/build/lib/lean4/Mvo* 2>/dev/null | head -5 || echo "no build artifacts yet"
ls ~/research-tracker-epistemic-p013/ 2>/dev/null | head
