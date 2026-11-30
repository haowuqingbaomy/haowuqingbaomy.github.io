#!/usr/bin/env python3
"""好物情报 bio 链接页：读 products.json → 生成 index.html（最新编号在最上面）
新增产品：在 products.json 加一笔（no、name、desc、img、url），放图到 img/，跑 python3 build.py
"""
import json, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
items = json.load(open(os.path.join(HERE, "products.json"), encoding="utf-8"))
items = sorted(items, key=lambda x: x["no"], reverse=True)

cards = "\n".join(f"""    <a class="card" href="{html.escape(p['url'])}" target="_blank" rel="noopener">
      <span class="no">#{html.escape(p['no'])}</span>
      <img src="{html.escape(p['img'])}" alt="{html.escape(p['name'])}" loading="lazy">
      <span class="txt"><b>{html.escape(p['name'])}</b><small>{html.escape(p.get('desc', ''))}</small></span>
      <span class="go">去 Shopee ›</span>
    </a>""" for p in items)

page = f"""<!doctype html>
<html lang="zh">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>好物情报｜片里的产品都在这里</title>
<meta name="description" content="好物情报：片里介绍的 Shopee 产品，看编号找">
<style>
  :root {{ --bg:#FFF4E4; --card:#FFFFFF; --ink:#2A2A2A; --sub:#7A6F66; --brand:#FF6F3C; --line:#F1E3CF; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink); font-family:-apple-system,"PingFang SC","Noto Sans SC","Microsoft YaHei",sans-serif; }}
  main {{ max-width:480px; margin:0 auto; padding:28px 16px 40px; }}
  header {{ text-align:center; margin-bottom:20px; }}
  header img {{ width:88px; height:88px; border-radius:50%; border:3px solid #fff; box-shadow:0 2px 10px rgba(0,0,0,.08); }}
  h1 {{ font-size:22px; margin:10px 0 4px; }}
  header p {{ margin:0; color:var(--sub); font-size:14px; }}
  .hint {{ background:#fff; border:1px dashed var(--brand); color:var(--ink); border-radius:12px; padding:10px 12px; font-size:14px; text-align:center; margin:16px 0 18px; }}
  .hint b {{ color:var(--brand); }}
  .card {{ display:flex; align-items:center; gap:12px; background:var(--card); border:1px solid var(--line); border-radius:16px; padding:10px; margin-bottom:12px; text-decoration:none; color:inherit; position:relative; box-shadow:0 1px 4px rgba(0,0,0,.04); }}
  .card:active {{ transform:scale(.98); }}
  .no {{ position:absolute; top:-8px; left:-6px; background:var(--brand); color:#fff; font-weight:800; font-size:15px; padding:3px 9px; border-radius:10px; }}
  .card img {{ width:76px; height:76px; border-radius:12px; object-fit:cover; flex:none; }}
  .txt {{ flex:1; min-width:0; display:flex; flex-direction:column; gap:3px; }}
  .txt b {{ font-size:16px; }}
  .txt small {{ color:var(--sub); font-size:13px; }}
  .go {{ flex:none; background:var(--brand); color:#fff; font-size:13px; font-weight:700; padding:8px 10px; border-radius:10px; }}
  footer {{ text-align:center; color:var(--sub); font-size:12px; margin-top:22px; line-height:1.6; }}
</style>
</head>
<body>
<main>
  <header>
    <img src="img/avatar.jpg" alt="好物情报">
    <h1>好物情报</h1>
    <p>帮你在 Shopee 挖好物 🐱</p>
  </header>
  <div class="hint">📦 片里的产品都在这里，<b>看片子 caption 的编号</b>找就对了</div>
  <section>
{cards}
  </section>
  <a class="card" href="https://collshp.com/haowu.qingbao" target="_blank" rel="noopener" style="justify-content:center"><span class="txt" style="align-items:center"><b>🛍️ 在 Shopee App 里逛我们的橱窗</b><small>collshp.com/haowu.qingbao</small></span></a>
  <footer>通过链接购买我会拿到一点佣金，你的价钱不变 🙏<br>价钱以 Shopee 页面为准</footer>
</main>
</body>
</html>
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print(f"index.html 更新好了：{len(items)} 个产品，最新 #{items[0]['no']}")
