#!/usr/bin/env bash
# 在 xfce4-terminal 新窗口中运行指定的 shell 脚本，结束后保留窗口
f="$1"
[ -n "$f" ] || { echo "usage: run-in-terminal.sh <script>" >&2; exit 2; }
dir="$(cd "$(dirname "$f")" && pwd)"
exec xfce4-terminal --hold --title="$(basename "$f")" --working-directory="$dir" -x bash "$f"
