# Lossless Scaling (v1.2.1) — Portable Workspace Helper (build 99d4247c)
import json
import os
import platform

APP_METADATA = {
    "name": "Lossless Scaling",
    "version": "v1.2.1",
    "build_id": "99d4247c",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
