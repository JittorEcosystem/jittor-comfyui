"""Read the node registry of a running pinned ComfyUI server.

ComfyUI is an application rather than a library, so the integration talks to its
documented HTTP API. Start the pinned checkout with
`python main.py --listen 127.0.0.1 --port 8188` first; nothing is downloaded.
"""
import json
import os
import urllib.request

base = os.environ.get("COMFY_URL", "http://127.0.0.1:8188")
with urllib.request.urlopen(base + "/object_info", timeout=30) as response:
    registry = json.load(response)
print(len(registry), sorted(registry)[:5])
