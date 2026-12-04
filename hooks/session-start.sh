#!/bin/sh
# SessionStart: point the session at devlife-mode. Runs on startup, resume, clear, and compact.
cat <<'JSON'
{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"devlife plugin: for development work (plans, TDD, tests, decisions, writing for others), invoke the devlife:devlife-mode skill first and follow its routing table. Questions and lookups need no skill."}}
JSON
