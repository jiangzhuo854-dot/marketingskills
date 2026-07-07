#!/usr/bin/env python3
import markdown
import http.server
import os

MD_FILE = '/workspace/小学生环保科普活动策划方案.md'

with open(MD_FILE, 'r', encoding='utf-8') as f:
    md_content = f.read()

html_body = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])

html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>小小溪流守护者 - 活动策划方案</title>
<style>
  body {{ font-family: -apple-system, "Microsoft YaHei", sans-serif; max-width: 900px; margin: 40px auto; padding: 20px; line-height: 1.8; color: #333; background: #f8fafc; }}
  h1 {{ color: #1e40af; border-bottom: 3px solid #3b82f6; padding-bottom: 12px; }}
  h2 {{ color: #2563eb; margin-top: 36px; border-left: 4px solid #3b82f6; padding-left: 12px; }}
  h3 {{ color: #1d4ed8; margin-top: 24px; }}
  table {{ border-collapse: collapse; width: 100%; margin: 16px 0; }}
  th, td {{ border: 1px solid #d1d5db; padding: 10px 14px; text-align: left; }}
  th {{ background: #eff6ff; font-weight: 600; }}
  blockquote {{ border-left: 4px solid #93c5fd; margin: 16px 0; padding: 12px 20px; background: #eff6ff; color: #1e3a5f; }}
  strong {{ color: #1e40af; }}
  code {{ background: #f1f5f9; padding: 2px 6px; border-radius: 4px; font-size: 0.9em; }}
  pre {{ background: #1e293b; color: #e2e8f0; padding: 16px; border-radius: 8px; overflow-x: auto; }}
  hr {{ border: none; border-top: 1px solid #e2e8f0; margin: 32px 0; }}
  @media print {{ body {{ background: #fff; }} }}
</style>
</head>
<body>
{html_body}
</body>
</html>'''

os.makedirs('/workspace/.preview', exist_ok=True)
with open('/workspace/.preview/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory='/workspace/.preview', **kwargs)

server = http.server.HTTPServer(('0.0.0.0', 8080), Handler)
print('Server running at http://localhost:8080')
server.serve_forever()