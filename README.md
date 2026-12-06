# ComfyUI Queue Watch

A tiny read-only terminal monitor for local ComfyUI. Python 3, no extra packages.

```sh
python3 watch.py
```

```text
Online | running: 1 | pending: 3
```

Checks every two seconds and prints only when the counts or availability change.
Press Ctrl+C to stop. Use `--port` for a different local port (default: 8188).
Use `--once` for a single check (exit 1 if unavailable).

It only reads [ComfyUI's queue endpoint](https://docs.comfy.org/development/comfyui-server/comms_routes)
on localhost, prints counts, and saves nothing.
