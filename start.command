#!/bin/bash
# ============================================================
#  跨境物流智能比价系统 — 一键启动脚本（macOS双击即用）
#  双击此文件即可启动，自动打开浏览器
# ============================================================

# 切换到脚本所在目录（双击时必须）
cd "$(dirname "$0")"

echo "🚀 启动跨境物流智能比价系统..."

# 检查 Python3
if ! command -v python3 &>/dev/null; then
  osascript -e 'display alert "缺少 Python 3" message "请先安装 Python 3：https://www.python.org/downloads/"'
  exit 1
fi

# 释放端口（若被占用）
lsof -ti:8088 | xargs kill -9 2>/dev/null || true
sleep 1

# 启动服务并自动打开浏览器
echo "✅ 服务启动在 http://localhost:8088"
echo "   按 Ctrl+C 停止服务"
echo ""

# 等待 1 秒后打开浏览器（给服务器启动时间）
(sleep 1.5 && open "http://localhost:8088") &

python3 server.py
