"""本仓最小接入示例：读取运行中的 ComfyUI 节点注册表。

任务与验收范围见 support/tasks.json；本文件只是接入冒烟，未在设备上验证。
先启动固定版本的 ComfyUI（`python main.py --port 8188`）。
"""
import json
import os
import urllib.request

base = os.environ.get("COMFY_URL", "http://127.0.0.1:8188")
with urllib.request.urlopen(base + "/object_info", timeout=30) as response:
    registry = json.load(response)
print(len(registry), sorted(registry)[:5])
