# -*- coding: utf-8 -*-
"""
一键启动脚本：启动Flask服务器 + 公网隧道 + 生成二维码
运行：python start.py
"""
import subprocess
import sys
import time
import threading
import os
import re
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def find_free_port(start=5000):
    """找一个空闲端口"""
    import socket
    for port in range(start, 5100):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.bind(('', port))
            s.close()
            return port
        except OSError:
            continue
    return 5000


def print_qr(url):
    """在终端打印ASCII二维码"""
    # 简单风格：画一个大框 + URL
    width = max(len(url) + 8, 40)
    border = "╔" + "═" * (width - 2) + "╗"
    bottom = "╚" + "═" * (width - 2) + "╝"
    empty = "║" + " " * (width - 2) + "║"

    lines = [
        border,
        empty,
        "║" + "  📱 手机扫码或访问以下链接报名  ".center(width - 2) + "║",
        empty,
        "║" + f"  🔗 {url}  ".ljust(width - 1) + "║",
        empty,
        "║" + "  ⚠️ 电脑不要关闭此窗口，否则链接失效  ".center(width - 2) + "║",
        empty,
        bottom,
    ]
    print()
    for line in lines:
        print(line)
    print()


def run_flask(port):
    """在新进程中启动Flask"""
    env = os.environ.copy()
    env["FLASK_PORT"] = str(port)
    subprocess.Popen(
        [sys.executable, os.path.join(BASE_DIR, "server.py"), "--port", str(port)],
        cwd=BASE_DIR,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    time.sleep(2)  # 等Flask启动


def run_bore(local_port):
    """启动bore隧道并返回公网URL"""
    bore_exe = os.path.join(BASE_DIR, "bore.exe")
    if not os.path.exists(bore_exe):
        print("[!] bore.exe 未找到，请先下载")
        return None

    proc = subprocess.Popen(
        [bore_exe, "local", str(local_port), "--to", "bore.pub"],
        cwd=BASE_DIR,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    # 等待获取端口号
    for _ in range(30):
        line = proc.stdout.readline()
        print(f"  [bore] {line.rstrip()}")
        m = re.search(r"listening at bore\.pub:(\d+)", line)
        if m:
            port = m.group(1)
            return f"http://bore.pub:{port}", proc
        if proc.poll() is not None:
            return None, proc
        time.sleep(0.3)
    return None, proc


def main():
    print("=" * 56)
    print("  🎤  辩响校园 · 思辨青春  —  一键启动")
    print("=" * 56)
    print()

    # 1. 找端口
    port = find_free_port(5000)
    print(f"[1/3] 启动Flask服务器 (端口 {port})...")
    run_flask(port)
    print(f"  ✓ Flask已启动: http://localhost:{port}")

    # 2. 启动bore隧道
    print(f"[2/3] 创建公网隧道...")
    url, bore_proc = run_bore(port)

    if url is None:
        print("\n[!] 公网隧道创建失败。")
        print(f"  局域网地址: http://10.7.187.209:{port}")
        print(f"  请确保bore.exe在当前目录且网络正常。")
    else:
        print(f"\n  ✓ 公网隧道已建立！")
        print_qr(url)

    # 3. 提示
    print(f"[3/3] 管理面板: http://localhost:{port}/admin")
    print()
    print("  按 Ctrl+C 停止所有服务")
    print("=" * 56)

    try:
        if bore_proc:
            bore_proc.wait()
    except KeyboardInterrupt:
        print("\n正在关闭...")
        if bore_proc:
            bore_proc.terminate()


if __name__ == "__main__":
    main()
