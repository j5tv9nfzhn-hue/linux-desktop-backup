#!/usr/bin/env bash
# 恢复本仓库备份：./install.sh [home|system|all]
# 仓库中所有路径使用占位符 __USER__，恢复时替换为当前用户名。
set -euo pipefail

REPO="$(cd "$(dirname "$0")" && pwd)"
CURRENT_USER="$(id -un)"
HOME_DST="${HOME:-/home/$CURRENT_USER}"
MODE="${1:-home}"

restore_home() {
  echo "== 恢复用户目录配置到 $HOME_DST（用户名: $CURRENT_USER） =="
  mkdir -p "$HOME_DST/.local/bin" "$HOME_DST/.local/share/applications" "$HOME_DST/.local/share/xfce4/helpers" \
           "$HOME_DST/桌面" "$HOME_DST/.config/Thunar" "$HOME_DST/.config/autostart" \
           "$HOME_DST/.config/systemd/user" "$HOME_DST/.config/gtk-3.0" "$HOME_DST/.config/linux-app-manager" \
           "$HOME_DST/.config/xfce4/terminal" "$HOME_DST/.config/xfce4/panel" "$HOME_DST/.config/xfce4/desktop" \
           "$HOME_DST/.config/xfce4/xfconf/xfce-perchannel-xml"

  cp -a "$REPO/home/.local/bin/." "$HOME_DST/.local/bin/"
  chmod +x "$HOME_DST/.local/bin/"* 2>/dev/null || true
  cp -a "$REPO/home/.local/share/applications/." "$HOME_DST/.local/share/applications/"
  cp -a "$REPO/home/.local/share/xfce4/helpers/." "$HOME_DST/.local/share/xfce4/helpers/"
  cp -a "$REPO/home/桌面/." "$HOME_DST/桌面/"
  cp -a "$REPO/home/.config/." "$HOME_DST/.config/"
  cp -a "$REPO/home/.gitconfig" "$HOME_DST/.gitconfig"

  # 将占位符 __USER__ 替换为当前用户名（处理带空格/中文的文件名）
  find "$HOME_DST/.local" "$HOME_DST/桌面" "$HOME_DST/.config" "$HOME_DST/.gitconfig" -type f -print0 2>/dev/null | \
    while IFS= read -r -d '' f; do
      if grep -Iq '__USER__' "$f" 2>/dev/null; then
        sed -i "s/__USER__/${CURRENT_USER}/g" "$f"
      fi
    done

  chmod +x "$HOME_DST/桌面/"*.desktop 2>/dev/null || true
  for f in "$HOME_DST/桌面/"*.desktop; do
    gio set "$f" metadata::trusted true 2>/dev/null || true
  done
  update-desktop-database "$HOME_DST/.local/share/applications" >/dev/null 2>&1 || true
  systemctl --user daemon-reload >/dev/null 2>&1 || true
  systemctl --user enable --now copyq.service >/dev/null 2>&1 || true
  echo "用户配置已恢复。请注销并重新登录 XFCE 会话使 xfconf / 桌面配置生效。"
}

restore_system() {
  echo "== 构建并安装补丁版 xfce4-terminal（需要 sudo 与网络） =="
  bash "$REPO/system/xfce4-terminal/build.sh"
}

case "$MODE" in
  home) restore_home ;;
  system) restore_system ;;
  all) restore_home; restore_system ;;
  *) echo "用法: $0 [home|system|all]"; exit 1 ;;
esac
