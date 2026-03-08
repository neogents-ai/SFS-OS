#!/usr/bin/env python3
"""
SFS-OS Watcher
Watches data/inbox/ for new files and auto-triggers seed.py.

Usage:
  python watcher.py          # watches and runs both briefs
  python watcher.py --mode business

Install watchdog if needed:
  pip install watchdog
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).parent
INBOX = BASE_DIR / "data" / "inbox"
DEBOUNCE_SECONDS = 3  # wait for file copy to finish before triggering


def trigger(mode: str):
    print(f"\n[watcher] Files detected — running seed.py --mode {mode}")
    subprocess.run([sys.executable, str(BASE_DIR / "seed.py"), "--mode", mode])


def watch(mode: str):
    INBOX.mkdir(parents=True, exist_ok=True)
    print(f"[watcher] Watching {INBOX}")
    print(f"[watcher] Drop any file in — Nori will route and run automatically.")
    print(f"[watcher] Ctrl+C to stop.\n")

    try:
        from watchdog.observers import Observer
        from watchdog.events import FileSystemEventHandler

        class Handler(FileSystemEventHandler):
            def __init__(self):
                self._pending = False
                self._last = 0

            def on_created(self, event):
                if event.is_directory:
                    return
                name = Path(event.src_path).name
                if name.startswith(("_", ".")):
                    return
                print(f"[watcher] Detected: {name}")
                self._pending = True
                self._last = time.time()

            def check(self):
                if self._pending and time.time() - self._last >= DEBOUNCE_SECONDS:
                    self._pending = False
                    trigger(mode)

        handler = Handler()
        observer = Observer()
        observer.schedule(handler, str(INBOX), recursive=False)
        observer.start()
        try:
            while True:
                handler.check()
                time.sleep(0.5)
        except KeyboardInterrupt:
            observer.stop()
        observer.join()

    except ImportError:
        # Fallback: poll every 5 seconds if watchdog not installed
        print("[watcher] watchdog not installed — using polling (pip install watchdog for instant detection)")
        seen = set(INBOX.iterdir())
        while True:
            try:
                time.sleep(5)
                current = set(INBOX.iterdir())
                new_files = current - seen
                if new_files:
                    for f in new_files:
                        print(f"[watcher] Detected: {f.name}")
                    seen = current
                    trigger(mode)
                else:
                    seen = current
            except KeyboardInterrupt:
                print("\n[watcher] Stopped.")
                break


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="SFS-OS File Watcher")
    parser.add_argument("--mode", choices=["business", "personal", "both"], default="both")
    args = parser.parse_args()
    watch(args.mode)
