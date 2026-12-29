# `~/.bashrc` 自定义片段（已脱敏）

以下内容位于 `~/.bashrc` 末尾（约 119–130 行）。`NS_JWT_SECRET` 与 `NS_DEFAULT_PASSWORD` 已替换为占位符，恢复时请填入自己的值。

```bash
# strix（历史遗留，Strix 已移除，可删除）
export PATH=/home/__USER__/.strix/bin:$PATH
# >>> neurosploit >>>
[ -f "/home/__USER__/.neurosploit-app/env.sh" ] && . "/home/__USER__/.neurosploit-app/env.sh"
# <<< neurosploit <<<

# NeuroSploit web console session secret
export NS_JWT_SECRET=<REDACTED>

# NeuroSploit web console bootstrap admin (first start creates the account)
export NS_DEFAULT_USER=neurosploit
export NS_DEFAULT_PASSWORD=<REDACTED>
```

说明：

- `NS_JWT_SECRET` 用于 `neurosploit-web` 控制台登录签名，可用 `openssl rand -hex 32` 重新生成。
- `NS_DEFAULT_USER` / `NS_DEFAULT_PASSWORD` 是控制台首次启动创建的管理员账号；实际账户数据位于 `~/.neurosploit-app/.neurosploit/`（含密钥与账户文件，未纳入本仓库）。
- 其余 `~/.bashrc` 内容为系统默认（含 bash-completion），无需备份。
