#!/usr/bin/env python3
"""本地服务器：本机 + 同局域网设备均可通过网址访问游戏厅。"""
import http.server
import socketserver
import os

PORT = 8080
DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)

with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    print("迷你游戏厅已启动")
    print("本机访问: http://localhost:%d" % PORT)
    print("其他设备访问: http://<本机IP>:%d  （手机/电脑需与你在同一 WiFi）" % PORT)
    print("按 Ctrl+C 停止")
    httpd.serve_forever()
