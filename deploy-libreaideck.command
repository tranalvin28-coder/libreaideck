#!/bin/bash
# Build + deploy libreaideck.com to Cloudflare
cd "$(dirname "$0")" || exit 1
export PATH="/opt/homebrew/bin:/usr/local/bin:$HOME/.nvm/versions/node/$(ls $HOME/.nvm/versions/node 2>/dev/null | tail -1)/bin:$PATH"
echo "=== BUILD ===" | tee deploy-log.txt
npm run build 2>&1 | tee -a deploy-log.txt
if [ ${PIPESTATUS[0]} -ne 0 ]; then echo "BUILD FAILED" | tee -a deploy-log.txt; exit 1; fi
echo "=== DEPLOY ===" | tee -a deploy-log.txt
npx wrangler deploy 2>&1 | tee -a deploy-log.txt
echo "=== EXIT ${PIPESTATUS[0]} ===" | tee -a deploy-log.txt
