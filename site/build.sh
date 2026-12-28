#!/bin/sh
# Сайт атласу: vault/ → .cache/site-content → Quartz → .cache/site-public
set -eu
cd "$(dirname "$0")/.."
QUARTZ=.cache/quartz4
REV=d25a6eabf96751ffca56f8a8139272def7a65041   # Quartz 4.5.2
if [ ! -d "$QUARTZ/node_modules" ]; then
  rm -rf "$QUARTZ"
  git clone -q --branch v4 https://github.com/jackyzha0/quartz.git "$QUARTZ"
  git -C "$QUARTZ" checkout -q "$REV"
  (cd "$QUARTZ" && npm ci --ignore-scripts --no-audit --no-fund)
fi
cp site/quartz.config.ts site/quartz.layout.ts "$QUARTZ/"
cp site/custom.scss "$QUARTZ/quartz/styles/custom.scss"
cp site/static/* "$QUARTZ/quartz/static/"
# .cache у .gitignore, а Quartz пропускає все, що ігнорує git
sed -i 's/gitignore: true/gitignore: false/' "$QUARTZ/quartz/util/glob.ts"
"${PYTHON:-python}" site/content.py
(cd "$QUARTZ" && node ./quartz/bootstrap-cli.mjs build -d ../site-content -o ../site-public) | grep -v "No character metrics"
cp -rl .cache/site-content/assets .cache/site-public/assets   # жорсткі посилання, не копії
"${PYTHON:-python}" site/verify.py
