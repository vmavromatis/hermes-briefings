#!/usr/bin/env python3
"""Copy today's briefing HTML to the repo and update index.html with links."""
import sys, os, shutil, glob
from datetime import datetime

repo_dir = "/Users/vasilis/briefing-repo"
charts_dir = "/Users/vasilis/.hermes/charts"
src = os.path.join(charts_dir, "briefing.html")

today = datetime.now().strftime("%Y-%m-%d")
dst = os.path.join(repo_dir, f"{today}.html")

# Copy the briefing
shutil.copy2(src, dst)
print(f"✅ Copied briefing.html → {today}.html")

# Update index.html with all briefings
briefings = sorted(glob.glob(os.path.join(repo_dir, "20*.html")), reverse=True)
links_html = "\n".join(f'  <li><a href="{os.path.basename(f)}">{os.path.splitext(os.path.basename(f))[0]}</a></li>' for f in briefings)

index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Hermes Daily Market Briefings</title>
<style>
  body {{ background: #0a0a1a; color: #e0e0e0; font-family: system-ui, -apple-system, sans-serif; max-width: 600px; margin: 40px auto; padding: 0 20px; }}
  h1 {{ color: #00d4ff; font-size: 20px; margin-bottom: 8px; }}
  .sub {{ color: #667; font-size: 13px; margin-bottom: 30px; }}
  ul {{ list-style: none; padding: 0; }}
  li {{ padding: 12px 16px; margin: 8px 0; background: #1a1a2e; border-radius: 8px; border-left: 3px solid #00d4ff; transition: transform 0.1s; }}
  li:hover {{ transform: translateX(4px); }}
  a {{ color: #fff; text-decoration: none; font-weight: 500; }}
  a:hover {{ color: #00d4ff; }}
  .date {{ color: #888; font-size: 12px; margin-top: 4px; }}
  footer {{ margin-top: 40px; padding-top: 20px; border-top: 1px solid #222; color: #444; font-size: 12px; }}
</style>
</head>
<body>
<h1>📊 Hermes Daily Market Briefings</h1>
<p class="sub">Generated automatically by Hermes Agent</p>
<ul>
{links_html}
</ul>
<footer>hermes-briefings • vmavromatis</footer>
</body>
</html>"""

with open(os.path.join(repo_dir, "index.html"), "w") as f:
    f.write(index_html)
print("✅ Updated index.html")

# Git commit & push
os.chdir(repo_dir)
os.system("git add . >/dev/null")
os.system(f'git commit -m "Briefing: {today}" >/dev/null')
os.system("git push -q origin main 2>/dev/null")
print("✅ Pushed to GitHub")

url = f"https://vmavromatis.github.io/hermes-briefings/{today}.html"
print(f"\n🔗 {url}")
