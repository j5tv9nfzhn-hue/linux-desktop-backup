# Linux 桌面个性化配置备份

本仓库备份了本机（Zorin OS 18.2 / Ubuntu 24.04，XFCE 4.18 + X11）针对个人使用习惯所做的用户级定制，方便在新机器或重装后快速恢复。

> 详细变更清单见 [CHANGES.md](CHANGES.md)。

## 脱敏说明

- 仓库内所有路径均使用占位符 `__USER__`（例如 `/home/__USER__/.local/bin/...`），不包含真实用户名；`install.sh` 恢复时会自动替换为当前用户名。
- 不包含免密 sudo 配置（`/etc/sudoers.d/`）与预编译二进制；补丁版 `xfce4-terminal` 通过 `system/xfce4-terminal/build.sh` 从源码构建安装。
- 不包含任何密码、token、密钥、代理订阅等敏感信息。

## 仓库结构

```
home/                    用户目录下需要恢复的文件（按原始相对路径存放，路径用 __USER__ 占位）
  .local/bin/            自写脚本与程序（Python/Tkinter、bash）
  .local/share/          .desktop 菜单项、XFCE 浏览器 helper
  .config/               XFCE 配置（xfconf XML、Thunar 自定义动作、终端快捷键、GTK 样式、mimeapps、CopyQ 服务等）
  .gitconfig             git 身份与 gh 凭据助手配置
  桌面/                  桌面快捷方式 .desktop
system/                  系统级文件与脚本
  xfce4-terminal/        补丁文件与从源码构建脚本
  neurosploit-zh/        NeuroSploit 网页控制台中文化脚本
  packages/              APT / Flatpak / Snap 软件包清单
docs/                    说明文档
install.sh               恢复脚本
```

## 恢复方法

```bash
git clone https://github.com/j5tv9nfzhn-hue/linux-desktop-backup.git
cd linux-desktop-backup
./install.sh home     # 恢复用户目录配置（脚本、.desktop、XFCE/GTK 配置等），并自动替换 __USER__
./install.sh system   # 从源码编译安装补丁版 xfce4-terminal（需要 sudo 与网络）
./install.sh all      # 两者都执行
```

恢复后注销并重新登录 XFCE 会话使 xfconf 配置生效。

可选：免密 sudo（仓库不提供该文件，如需请自行执行）：

```bash
echo "$USER ALL=(ALL:ALL) NOPASSWD: ALL" | sudo tee /etc/sudoers.d/99-$USER-nopasswd
sudo chmod 0440 /etc/sudoers.d/99-$USER-nopasswd
sudo visudo -cf /etc/sudoers.d/99-$USER-nopasswd
```

## 未包含的内容

- `~/.bashrc` 中的 NeuroSploit 密钥（`NS_JWT_SECRET`、`NS_DEFAULT_PASSWORD`，脱敏示例见 `docs/bashrc-custom.md`）
- Clash Verge 配置与订阅链接、桌面代理节点 YAML
- GitHub CLI / git 的 OAuth token（保存在系统 keyring）
- NeuroSploit 的 API key 与账户数据
- 浏览器数据、SSH 密钥、各应用缓存
