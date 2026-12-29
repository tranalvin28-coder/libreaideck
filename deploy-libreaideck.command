#!/bin/bash
# Build + deploy libreaideck.com to Cloudflare
cd "$(dirname "$0")" || exit 1
export PATH="/opt/homebrew/bin:/usr/local/bin:$HOME/.nvm/versions/node/$(ls $HOME/.nvm/versions/node 2>/dev/null | tail -1)/bin:$PATH"
echo "=== BUILD ===" | tee deploy-log.txt
npm run build 2>&1 | tee -a deploy-log.txt
if [ ${PIPESTATUS[0]} -ne 0 ]; then echo "BUILD FAILED" | tee -a deploy-log.txt; exit 1; fi
echo "=== INDEXNOW PREPARE ===" | tee -a deploy-log.txt
python3 scripts/indexnow_auto.py prepare libreaideck.com 2>&1 | tee -a deploy-log.txt
echo "=== DEPLOY ===" | tee -a deploy-log.txt
npx wrangler deploy 2>&1 | tee -a deploy-log.txt
DEPLOY_EXIT=${PIPESTATUS[0]}
if [ $DEPLOY_EXIT -eq 0 ]; then
  echo "=== INDEXNOW SUBMIT ===" | tee -a deploy-log.txt
  python3 scripts/indexnow_auto.py submit libreaideck.com d37a2dd161fc4997a4878a34122c731c 2>&1 | tee -a deploy-log.txt
fi
echo "=== EXIT $DEPLOY_EXIT ===" | tee -a deploy-log.txt
