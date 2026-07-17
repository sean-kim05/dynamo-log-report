#!/bin/bash
# Verifier entrypoint. Copied to /tests/test.sh and run after the agent phase.
# pytest and pytest-json-ctrf are baked into environment/Dockerfile, so this
# installs nothing and needs no network.

pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
