#!/bin/bash
# 使い方: ship.sh "コミットの題"
set -e
cd /home/claude/repos/brief6/dev && python3 build.py && node --check /tmp/g.js && cp index.html ../index.html && cd ..
git add -A && git -c user.name=k38 -c user.email=k38@users.noreply.github.com commit -qm "$1

Co-Authored-By: Claude <noreply@anthropic.com>" && git push -q origin HEAD:main && git log --oneline -1 && git status -sb | head -1
