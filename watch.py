#!/usr/bin/env python3
import argparse
import http.client
import json
import time


def status(port):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=2)
    try:
        conn.request("GET", "/queue")
        response = conn.getresponse()
        if response.status != 200:
            return None
        queue = json.loads(response.read())
        running, pending = queue["queue_running"], queue["queue_pending"]
        if isinstance(running, list) and isinstance(pending, list):
            return f"Online | running: {len(running)} | pending: {len(pending)}"
    except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError):
        return None
    finally:
        conn.close()


def main():
    parser = argparse.ArgumentParser(description="Watch the local ComfyUI queue.")
    parser.add_argument("--port", type=int, default=8188)
    parser.add_argument("--once", action="store_true", help="check once and exit")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")

    previous = None
    try:
        while True:
            current = status(args.port)
            line = current or "Unavailable"
            if line != previous:
                print(line, flush=True)
                previous = line
            if args.once:
                return 0 if current else 1
            time.sleep(2)
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
