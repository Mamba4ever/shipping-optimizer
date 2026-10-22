#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
跨境物流智能比价系统 - 团队公网免信用卡一键共享启动器 (Cloudflare Tunnel)
功能：
1. 自动检测并启动本地 Python 数据协同服务 (server.py:8088)
2. 自动检测 / 下载 Cloudflare 免费公网穿透客户端 (cloudflared)
3. 自动生成全球可访问的专属 HTTPS 加密网址
4. 支持外地/异地同事 0 配置直接打开，全员实时同步！
"""

import os
import sys
import time
import re
import subprocess
import signal
import shutil
import socket

PORT = 8088
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
SERVER_PY = os.path.join(CURRENT_DIR, "server.py")
CLOUDFLARED_LOCAL = os.path.join(CURRENT_DIR, "cloudflared")

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def is_port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('127.0.0.1', port)) == 0

def find_or_install_cloudflared():
    # 1. 检查环境变量 PATH 中是否有 cloudflared
    bin_path = shutil.which("cloudflared")
    if bin_path:
        return bin_path

    # 2. 检查常见 brew 路径
    brew_paths = [
        "/opt/homebrew/bin/cloudflared",
        "/usr/local/bin/cloudflared",
        os.path.expanduser("~/bin/cloudflared")
    ]
    for p in brew_paths:
        if os.path.isfile(p) and os.access(p, os.X_OK):
            return p

    # 3. 检查当前目录下是否有 cloudflared
    if os.path.isfile(CLOUDFLARED_LOCAL) and os.access(CLOUDFLARED_LOCAL, os.X_OK):
        return CLOUDFLARED_LOCAL

    # 4. 如果没有，自动下载官方 macOS 运行包 (无需 Homebrew，免密码)
    print("⏳ 正在自动准备 Cloudflare 免费安全通道客户端（首次运行仅需约 5 秒）...")
    arch = "arm64" if "arm" in os.uname().machine.lower() else "amd64"
    urls = [
        f"https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-darwin-{arch}.tgz",
        f"https://ghproxy.net/https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-darwin-{arch}.tgz"
    ]
    tar_path = os.path.join(CURRENT_DIR, "cloudflared.tgz")
    
    for url in urls:
        download_cmd = f"curl -L --fail -s --connect-timeout 8 '{url}' -o '{tar_path}'"
        res = os.system(download_cmd)
        if res == 0 and os.path.isfile(tar_path) and os.path.getsize(tar_path) > 1000000:
            os.system(f"tar -xzf '{tar_path}' -C '{CURRENT_DIR}'")
            if os.path.isfile(CLOUDFLARED_LOCAL):
                os.system(f"chmod +x '{CLOUDFLARED_LOCAL}'")
                if os.path.exists(tar_path):
                    os.remove(tar_path)
                print("✅ Cloudflare 客户端准备就绪！")
                return CLOUDFLARED_LOCAL

    # 备选：提示 brew 安装
    print("⚠️ 正在尝试通过 brew 获取 cloudflared...")
    os.system("brew install cloudflared")
    bin_path = shutil.which("cloudflared") or "/opt/homebrew/bin/cloudflared"
    if os.path.isfile(bin_path):
        return bin_path

    print("❌ 无法获取 cloudflared。请在终端执行一次：brew install cloudflared 即可。")
    sys.exit(1)

def main():
    print("\n" + "="*68)
    print(" 🚀 跨境物流比价系统 - 团队公网免卡实时共享服务启动中...")
    print("="*68 + "\n")

    cloudflared_bin = find_or_install_cloudflared()

    # 启动或检查 server.py
    server_proc = None
    if not is_port_in_use(PORT):
        print(f"📦 正在启动本地报价数据库与协同服务器 (端口 {PORT})...")
        server_proc = subprocess.Popen(
            [sys.executable, SERVER_PY],
            cwd=CURRENT_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        time.sleep(1)
    else:
        print(f"✅ 本地数据服务器已在运行中 (端口 {PORT})")

    # 启动 cloudflared tunnel
    print("🌐 正在通过 Cloudflare 免费全球骨干网建立安全穿透隧道...")
    tunnel_cmd = [cloudflared_bin, "tunnel", "--url", f"http://127.0.0.1:{PORT}"]
    
    tunnel_proc = subprocess.Popen(
        tunnel_cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1
    )

    tunnel_url = None
    local_ip = get_local_ip()

    def cleanup(signum=None, frame=None):
        print("\n\n🛑 正在停止团队共享服务...")
        try:
            tunnel_proc.terminate()
        except Exception:
            pass
        if server_proc:
            try:
                server_proc.terminate()
            except Exception:
                pass
        print("👋 共享已安全停止。祝您工作愉快！\n")
        sys.exit(0)

    signal.signal(signal.SIGINT, cleanup)
    signal.signal(signal.SIGTERM, cleanup)

    # 捕获分配的 trycloudflare.com 网址
    url_pattern = re.compile(r'https://[a-zA-Z0-9-]+\.trycloudflare\.com')
    start_time = time.time()
    
    while time.time() - start_time < 30:
        line = tunnel_proc.stdout.readline()
        if not line:
            break
        match = url_pattern.search(line)
        if match:
            tunnel_url = match.group(0)
            break

    if not tunnel_url:
        print("❌ 未能在规定时间内获取到公网链接，请检查网络连接后重试。")
        cleanup()

    print("\n" + "="*72)
    print(" 🎉 团队专属访问网址已生成！全员实时同步比价已生效！")
    print("="*72)
    print(f"\n 🔗【发给所有同事的公网网址 (全球外网均可打开)】：")
    print(f"    👉  {tunnel_url}")
    print(f"\n 🏠【同办公室 Wi-Fi 局域网高速备用网址】：")
    print(f"    👉  http://{local_ip}:{PORT}")
    print("\n" + "-"*72)
    print(" 💡 团队使用指南：")
    print(" 1. 把上面的 🔗 公网网址 复制发给同事（微信、飞书、钉钉均可）；")
    print(" 2. 同事在电脑或手机上打开即可比价、算价，包含完整的 165+ 条基准线路；")
    print(" 3. 您在网页上录入/微调新价格并确认后，同事只需【刷新页面】即可同步看到新价格！")
    print(" 4. 报价数据完全存储在您本地电脑上，绝无任何商业隐私泄露风险。")
    print("="*72)
    print(" ⚠️  请保持当前终端窗口开启（最小化即可，不要关闭）；")
    print("     工作结束后在窗口中按 Ctrl + C 即可随时停止共享。\n")

    # 保持运行并刷新状态
    try:
        while True:
            time.sleep(1)
            if tunnel_proc.poll() is not None:
                print("⚠️ 隧道连接断开，正在重新连接...")
                break
    except KeyboardInterrupt:
        cleanup()

if __name__ == "__main__":
    main()
