# -*- coding: utf-8 -*-
"""
bore 隧道守护进程 - 自动重连
单独运行：python bore_guard.py
"""
import subprocess
import time
import re
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
BORE_EXE = os.path.join(BASE, "bore.exe")
LOCAL_PORT = 5000

def run_bore():
    """启动bore并持续监控，断开后自动重连"""
    retry_delay = 3
    last_url = None

    while True:
        print(f"[bore] 正在连接 bore.pub (本地端口 {LOCAL_PORT})...")
        try:
            proc = subprocess.Popen(
                [BORE_EXE, "local", str(LOCAL_PORT), "--to", "bore.pub"],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
            )

            current_url = None
            for line in proc.stdout:
                line = line.rstrip()
                print(f"  {line}")
                m = re.search(r"listening at bore\.pub:(\d+)", line)
                if m:
                    current_url = f"http://bore.pub:{m.group(1)}"
                    if current_url != last_url:
                        print()
                        print("=" * 56)
                        print(f"  🌐 公网链接：{current_url}")
                        print(f"  📊 管理后台：{current_url}/admin")
                        print(f"  ⚠️  不要关闭此窗口！")
                        print("=" * 56)
                        print()
                        last_url = current_url

            proc.wait()
            print(f"[bore] 连接断开 (exit code={proc.returncode})，{retry_delay}秒后重连...")
            time.sleep(retry_delay)
            retry_delay = min(retry_delay * 2, 30)  # 指数退避，最多30秒

        except FileNotFoundError:
            print(f"[!] 找不到 {BORE_EXE}，请确认文件存在")
            sys.exit(1)
        except KeyboardInterrupt:
            print("\n[bore] 已停止")
            break
        except Exception as e:
            print(f"[!] 异常: {e}，{retry_delay}秒后重试...")
            time.sleep(retry_delay)


if __name__ == "__main__":
    if not os.path.exists(BORE_EXE):
        print(f"[!] 找不到 bore.exe: {BORE_EXE}")
        sys.exit(1)
    print("=" * 56)
    print("  bore 隧道守护进程 (自动重连)")
    print("=" * 56)
    run_bore()
