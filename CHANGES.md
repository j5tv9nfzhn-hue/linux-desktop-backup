# 本机定制变更清单（CHANGES）

系统：Zorin OS 18.2（Ubuntu 24.04 基底），XFCE 4.18，X11 会话。仓库内路径统一用 `__USER__` 代替真实用户名。

## 1. 自写程序与脚本（`~/.local/bin/`）

| 文件 | 语言 | 作用 |
| --- | --- | --- |
| `linux-app-manager` | Python 3 + Tkinter | 「Linux 程序管理器」：程序管理 + 磁盘占用。程序页列出 APT（含残留配置）/ Flatpak / Snap / 本地 `~/Applications` 程序，统计总占用与分类（可安全清理 / 用户考虑项 / 风险项），支持勾选多选（单击、拖拽刷选、Shift 区间、全选/取消全选/反选）、搜索、排序、卸载 / 完全卸载 / 强制删除；磁盘页为 QDirStat 风格分层目录树（`du` 扫描、懒加载、单击展开/折叠、占比条、删除/打开位置/复制路径、文件系统容量总览）。深色/浅色/跟随系统主题切换。 |
| `app-manager-gui` | Python 3 + Tkinter | 「应用安装与快捷方式」：安装 AppImage 或独立 ELF 可执行文件到 `~/Applications` 并创建菜单项和桌面快捷方式；为已安装应用（含 Flatpak）创建桌面快捷方式；支持命令行传文件参数（Thunar 右键调用）。 |
| `appimage-install` | bash | AppImage 解包、提取图标、生成 `.desktop` 菜单项和桌面快捷方式。 |
| `desktop-shortcut` | bash | 按应用名/`.desktop` 为已安装应用创建桌面快捷方式。 |
| `extract-elf-icon` | Python 3 + Pillow | 从 ELF 可执行文件中提取内嵌 PNG 图标并输出 512x512 PNG。 |
| `run-in-terminal.sh` | bash | 在 `xfce4-terminal` 新窗口中运行指定 `.sh` 脚本并保留窗口（配合 `.sh` 双击运行）。 |
| `screenshot-save.sh` | sh | 全屏截图并直接保存到 `~/图片/Screenshots/Screenshot_YYYY-MM-DD_HH-MM-SS.png`。 |

## 2. 桌面与菜单快捷方式

- `~/桌面/Linux程序管理器.desktop`、`~/.local/share/applications/linux-app-manager.desktop`：启动 `linux-app-manager`。
- `~/桌面/应用安装与快捷方式.desktop`：启动 `app-manager-gui`。
- `~/.local/share/applications/run-shell-in-terminal.desktop`：`.sh` 脚本的 MIME 处理器（`application/x-shellscript`、`text/x-shellscript`），双击 `.sh` 在终端中运行。
- `~/桌面/org.mozilla.firefox.desktop`、`capy.desktop`、`magpie.desktop`、`Clash Verge.desktop`：常用程序桌面图标（Firefox 为 Flatpak `org.mozilla.firefox`）。
- `~/.local/share/xfce4/helpers/` + `~/.config/xfce4/helpers.rc`：XFCE 默认浏览器指向 Firefox（Flatpak）。
- `~/.config/mimeapps.list`：默认浏览器设为 `org.mozilla.firefox.desktop`（http/https/html/xml/about/unknown），`.sh` 处理器、`application/x-executable` 关联等。

## 3. 键盘行为

- **xfce4-terminal 补丁（Windows 风格 Ctrl+C）**：源码 `terminal/terminal-widget.c` 的 `terminal_widget_key_press_event()` 增加逻辑——有选中文本时 Ctrl+C 复制到剪贴板，否则交给 VTE 发送 `^C` 中断信号。补丁见 `system/xfce4-terminal/patches/0001-windows-like-ctrl-c.patch`，通过 `system/xfce4-terminal/build.sh` 从源码编译安装到 `/usr/local/bin/xfce4-terminal`（覆盖 `/usr/bin` 版本）；仓库不包含预编译二进制。
- `~/.config/xfce4/terminal/accels.scm`：`Ctrl+Shift+C` 始终复制、`Ctrl+V` 粘贴。
- `~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml` 自定义快捷键：
  - `Super+Print` → `~/.local/bin/screenshot-save.sh`（全屏截图直接存文件）
  - `Print` → `xfce4-screenshooter -f -c`（全屏截图到剪贴板）
  - `Alt+Print` → `xfce4-screenshooter -w`（当前窗口截图）
  - `Shift+Print` → `xfce4-screenshooter -r`（区域截图）
  - `Super+F` 文件管理器、`Super+W` 浏览器、`Super+T` 终端、`Super+L` 锁屏、`Super+R` 运行对话框、`Super+M` 邮件、`Super+P` 显示设置、`Super+F1` 寻找鼠标等。
- `~/.config/Thunar/uca.xml`：Thunar 右键自定义动作——「安装 / 创建桌面快捷方式」（`app-manager-gui %f`）、「打开终端」、「在终端中运行」（`*.sh`）。
- `~/.config/xfce4/xfconf/xfce-perchannel-xml/thunar.xml`：`misc-exec-shell-scripts-by-default=false`（`.sh` 走终端处理器而非静默执行）。

## 4. 主题与界面（UI）

- 主题：`ZorinBlue-Dark`（窗口/GTK，`xsettings.xml`、`xfwm4.xml`），图标主题 `ZorinBlue-Dark-MsIME`。
- `~/.config/gtk-3.0/gtk.css`：桌面图标网格间距微调（模拟 Windows 10 的 75px 间距、图标 48px）。
- `xfce4-desktop.xml`：桌面图标 48px、字号 9、白色标签、文件夹排在文件前、单击打开关闭。
- `~/.config/xfce4/desktop/accels.scm` 与 `icons.screen0.yaml`：桌面图标位置布局。
- `xfce4-panel.xml` + `panel/docklike-3.rc`：面板与 DockLike 插件配置（固定 thunar、软件中心）。
- `xfce4-terminal.xml`：JetBrains Mono 10 号字体、白字黑底、隐藏重启提示对话框。
- `xfce4-screenshooter.xml` / `~/.config/xfce4/xfce4-screenshooter`：截图目录 `~/图片`、Imgur 自定义动作。
- `xfce4-notifyd.xml`、`xfce4-power-manager.xml`、`xfce4-screensaver.xml`、`xfce4-session.xml`、`xfce4-taskmanager.xml`、`xfce4-settings-manager.xml`、`keyboards.xml`、`displays.xml`：对应组件个性化设置。
- `~/.config/gtk-3.0/bookmarks`：文件管理器书签（文档/音乐/图片/视频/下载）。

## 5. 系统组件与集成

- **剪贴板管理**：CopyQ 系统托盘服务 `~/.config/systemd/user/copyq.service`（`copyq --start-server hide`），以及 `~/.config/autostart/剪贴板.desktop`。
- **免密 sudo**（仓库不包含该文件，可选配置命令见 README）：系统原有 `/etc/sudoers.d/99-*-nopasswd` 免密规则，供图形工具执行卸载等操作。
- **默认浏览器**：Firefox Flatpak（见第 2 节）。
- **NeuroSploit 中文化**：`system/neurosploit-zh/`（`apply-zh.sh` 应用脚本、`build.py`、`dict.py` 词典），对 `~/.neurosploit-app` 的网页控制台做中文替换（应用本体不随仓库备份）。
- **git / GitHub CLI**：`~/.gitconfig`（user 身份 Nekoha Shizuku / GitHub noreply 邮箱、`init.defaultBranch=main`、HTTPS 凭据助手 `!/usr/bin/gh auth git-credential`）；GitHub CLI 已登录账号 `j5tv9nfzhn-hue`（token 在系统 keyring，不在仓库中）。
- `~/.bashrc`：Neurosploit 环境加载与启动密钥（已脱敏，见 `docs/bashrc-custom.md`）。

## 6. 已安装软件清单（`system/packages/`）

- `apt-packages.txt`：当前全部已安装 APT 包（约 1800 个）及版本。
- `apt-manual.txt`：手动安装（非自动依赖）的 APT 包列表，可用于重装还原。
- `flatpak.txt`：Flatpak 应用（Firefox）。
- `snap.txt`：Snap 列表（当前无）。
- 另装的第三方安全工具（metasploit、nmap、nuclei、subfinder、httpx、ffuf、sliver、theHarvester、responder、exploitdb、msf-mcp、google-cloud-sdk、awscli、azure-cli、node、go、ruby 等）二进制体积较大，未纳入仓库，仅在此清单中记录。
