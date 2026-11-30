#!/bin/zsh
# 更新 bio 链接页：先在 products.json 加产品、图放 img/，再跑 ./publish.sh
set -e
cd "$(dirname "$0")"
python3 build.py
git add -A && git commit -qm "更新产品 $(date +%F)" && git push -q
echo "已上线：https://haowuqingbaomy.github.io/（1–2 分钟生效）"
