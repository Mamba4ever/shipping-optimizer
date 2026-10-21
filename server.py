#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
跨境物流智能比价与决策系统 - 云端协作与本地全功能服务器
支持：
1. 静态网页服务 (index.html, JS, CSS, 图片)
2. 云端全员实时同步 API (/api/data, /api/save, /api/status)
3. 动态端口自适应 (完美支持 Render / Zeabur / Railway / 阿里云等云平台)
"""
import http.server
import socketserver
import os
import sys
import json
import webbrowser

PORT = int(os.environ.get("PORT", 8088))
DIRECTORY = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(DIRECTORY, "initial_data.json")

class CloudSyncHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # 允许跨域请求与禁止缓存 API 数据
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, X-Team-Password')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        # 1. 状态探测 API
        if self.path.startswith('/api/status'):
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
            self.end_headers()
            count = 0
            if os.path.exists(DATA_FILE):
                try:
                    with open(DATA_FILE, 'r', encoding='utf-8') as f:
                        d = json.load(f)
                        count = len(d.get('routes', []))
                except Exception:
                    pass
            resp = {
                "status": "ok",
                "cloud_sync": True,
                "version": 9,
                "routes_count": count
            }
            self.wfile.write(json.dumps(resp, ensure_ascii=False).encode('utf-8'))
            return

        # 2. 全量拉取中央数据库 API
        if self.path.startswith('/api/data'):
            if not os.path.exists(DATA_FILE):
                self.send_error(404, "Data file not found")
                return
            try:
                with open(DATA_FILE, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
                self.end_headers()
                self.wfile.write(content.encode('utf-8'))
            except Exception as e:
                self.send_error(500, f"Error reading data: {e}")
            return

        # 其他静态文件默认由父类处理
        return super().do_GET()

    def do_POST(self):
        # 3. 提交并同步保存至中央数据库 API
        if self.path.startswith('/api/save'):
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length <= 0:
                self.send_error(400, "Empty payload")
                return

            try:
                post_body = self.rfile.read(content_length).decode('utf-8')
                data = json.loads(post_body)

                # 校验核心结构
                if not isinstance(data, dict) or 'routes' not in data:
                    self.send_error(400, "Invalid data format: 'routes' key required")
                    return

                # 原子写入：先写临时文件再重命名，防止写入中断损坏文件
                tmp_file = DATA_FILE + ".tmp"
                with open(tmp_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                os.replace(tmp_file, DATA_FILE)

                print(f"✅ [云端中央库更新] 成功同步保存 {len(data['routes'])} 条线路至 initial_data.json")

                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.end_headers()
                resp = {
                    "status": "ok",
                    "message": "云端数据同步成功",
                    "routes_count": len(data['routes'])
                }
                self.wfile.write(json.dumps(resp, ensure_ascii=False).encode('utf-8'))
            except Exception as e:
                print(f"❌ [云端中央库保存失败] {e}")
                self.send_error(500, f"Save error: {e}")
            return

        self.send_error(404, "API endpoint not found")

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

def run():
    os.chdir(DIRECTORY)
    server_address = ("0.0.0.0", PORT)
    with ReusableTCPServer(server_address, CloudSyncHandler) as httpd:
        url = f"http://localhost:{PORT}"
        print(f"============================================================")
        print(f"  🚀 跨境物流智能比价系统 (云端团队同步版) 服务已启动!")
        print(f"  ----------------------------------------------------------")
        print(f"  • 本地访问地址: {url}")
        print(f"  • 监听网络端口: 0.0.0.0:{PORT}")
        print(f"  • 云端协作支持: 已开启 (/api/data, /api/save)")
        print(f"  • 数据存储文件: {DATA_FILE}")
        print(f"  ----------------------------------------------------------")
        print(f"  按 Ctrl+C 停止服务")
        print(f"============================================================")
        sys.stdout.flush()

        # 如果在本地桌面环境且未设置云平台环境变量，尝试自动打开浏览器
        if "PORT" not in os.environ and os.environ.get("AUTO_OPEN", "1") == "1":
            try:
                webbrowser.open(url)
            except Exception:
                pass

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n服务已停止")

if __name__ == "__main__":
    run()
