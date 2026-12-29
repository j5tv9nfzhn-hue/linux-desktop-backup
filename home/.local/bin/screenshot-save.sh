#!/bin/sh
# 全屏截图并保存到 ~/图片/Screenshots（Win+PrintScreen）
dir="$HOME/图片/Screenshots"
mkdir -p "$dir"
exec xfce4-screenshooter -f -s "$dir/Screenshot_$(date +%Y-%m-%d_%H-%M-%S).png"
