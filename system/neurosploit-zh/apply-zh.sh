#!/usr/bin/env bash
# 重新应用 NeuroSploit Web 控制台中文汉化（setup.sh 更新 web/ 后运行一次即可）
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
python3 "$SRC/build.py"
python3 - "$HOME/.neurosploit-app/web/public" <<'PY'
import sys, os
pub = sys.argv[1]
# index.html: 在 app.js 之后加载 zh.js
p = os.path.join(pub, 'index.html')
s = open(p, encoding='utf-8').read()
if '/zh.js' not in s:
    s = s.replace('<script src="/app.js"></script>', '<script src="/app.js"></script>\n<script src="/zh.js"></script>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('index.html patched')
# login.html: 加载 zh.js + 内联脚本中文化
p = os.path.join(pub, 'login.html')
s = open(p, encoding='utf-8').read()
if '/zh.js' not in s:
    s = s.replace('</body>', '<script src="/zh.js"></script>\n</body>', 1)
repl = {
  "var text = 'AUTONOMOUS PENETRATION TESTING ENGINE';": "var text = '自主渗透测试引擎';",
  "this.setAttribute('aria-label', show ? 'Hide password' : 'Show password');": "this.setAttribute('aria-label', show ? '隐藏密码' : '显示密码');",
  "throw new Error('Console authentication is unavailable');": "throw new Error('控制台认证不可用');",
  "'The server operator must configure NS_JWT_SECRET to enable sign-in.'": "'服务器管理员必须配置 NS_JWT_SECRET 才能启用登录。'",
  "'The server operator must configure an initial administrator. See web/README.md.'": "'服务器管理员必须配置初始管理员。参见 web/README.md。'",
  "'First sign-in: use the account configured by the server operator.'": "'首次登录：请使用服务器管理员配置的账号。'",
  "showLoginError('Console authentication is unavailable')": "showLoginError('控制台认证不可用')",
  "showLoginError('Please fill in both fields')": "showLoginError('请填写用户名和密码')",
  "showLoginError(data.error || 'Invalid credentials')": "showLoginError(data.error === 'invalid credentials' ? '用户名或密码错误' : (data.error || '凭据无效'))",
  "showLoginError('Connection failed — is the server running?')": "showLoginError('连接失败——服务器是否在运行？')",
}
for a, b in repl.items():
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('login.html patched')
PY
echo "汉化已应用：$HOME/.neurosploit-app/web/public/zh.js"
