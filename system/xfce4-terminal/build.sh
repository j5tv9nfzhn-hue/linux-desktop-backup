#!/usr/bin/env bash
# 从 Ubuntu 源码构建并安装打过补丁的 xfce4-terminal 1.1.4 到 /usr/local/bin
# 补丁内容：Windows 风格 Ctrl+C —— 有选中文本时复制，否则发送中断信号 ^C
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
VER="1.1.4"
WORK="${TMPDIR:-/tmp}/xfce4-terminal-build"
mkdir -p "$WORK"
cd "$WORK"

sudo apt-get update
sudo apt-get install -y build-essential pkg-config gettext intltool \
  libgtk-3-dev libvte-2.91-dev libxfce4ui-2-dev libxfconf-0-dev libxfce4util-dev libxfce4panel-2.0-dev

if [ ! -f "xfce4-terminal_${VER}.orig.tar.bz2" ]; then
  curl -fLO "http://archive.ubuntu.com/ubuntu/pool/universe/x/xfce4-terminal/xfce4-terminal_${VER}.orig.tar.bz2"
fi
rm -rf "xfce4-terminal-${VER}"
tar xjf "xfce4-terminal_${VER}.orig.tar.bz2"
cd "xfce4-terminal-${VER}"

patch -p1 < "$HERE/patches/0001-windows-like-ctrl-c.patch"
./configure --prefix=/usr/local --disable-wayland --disable-gtk-layer-shell --disable-debug
make -j"$(nproc)"
sudo make install

echo "已安装：$(which xfce4-terminal) -> $(readlink -f "$(which xfce4-terminal)")"
