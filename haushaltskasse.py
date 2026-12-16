#!/usr/bin/env python3
"""Haushaltskasse – lokaler Start/Stopp der Web-App.

Verwendung:
    python haushaltskasse.py start    Server im Hintergrund starten + Browser öffnen
    python haushaltskasse.py stop     Server beenden
    python haushaltskasse.py status   Status anzeigen
    python haushaltskasse.py run      Server im Vordergrund starten (Strg+C beendet)

Optionen:
    --port PORT   Port des lokalen Servers (Standard: 8765)
"""

import argparse
import os
import subprocess
import sys
import time
import urllib.request
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PID_FILE = os.path.join(BASE_DIR, ".haushaltskasse.pid")
LOG_FILE = os.path.join(BASE_DIR, "haushaltskasse.log")
DEFAULT_PORT = 8765

IS_WINDOWS = sys.platform == "win32"


class AppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):
        pass


def read_pid():
    try:
        with open(PID_FILE, "r", encoding="utf-8") as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return None


def write_pid(pid):
    with open(PID_FILE, "w", encoding="utf-8") as f:
        f.write(str(pid))


def remove_pid_file():
    try:
        os.remove(PID_FILE)
    except OSError:
        pass


def pid_alive(pid):
    if not pid or pid <= 0:
        return False
    if IS_WINDOWS:
        import ctypes

        SYNCHRONIZE = 0x00100000
        handle = ctypes.windll.kernel32.OpenProcess(SYNCHRONIZE, False, pid)
        if handle:
            ctypes.windll.kernel32.CloseHandle(handle)
            return True
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    try:
        with open("/proc/%d/stat" % pid, "r", encoding="utf-8") as f:
            state = f.read().split(") ", 1)[1].split(" ", 1)[0]
        return state != "Z"
    except OSError:
        return True


def port_responds(port, timeout=0.5):
    try:
        with urllib.request.urlopen("http://127.0.0.1:%d/" % port, timeout=timeout):
            return True
    except OSError:
        return False


def serve(port):
    server = ThreadingHTTPServer(("127.0.0.1", port), AppHandler)
    server.daemon_threads = True
    write_pid(os.getpid())
    print("Haushaltskasse läuft auf http://127.0.0.1:%d (Strg+C zum Beenden)" % port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        remove_pid_file()


def start(port, open_browser=True):
    pid = read_pid()
    if pid_alive(pid):
        url = "http://127.0.0.1:%d" % port
        print("Läuft bereits (PID %d): %s" % (pid, url))
        return 0

    cmd = [sys.executable, os.path.abspath(__file__), "serve", "--port", str(port)]
    kwargs = {}
    if IS_WINDOWS:
        kwargs["creationflags"] = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        kwargs["start_new_session"] = True

    log = open(LOG_FILE, "ab")
    subprocess.Popen(cmd, stdout=log, stderr=log, stdin=subprocess.DEVNULL, **kwargs)
    log.close()

    for _ in range(30):
        if port_responds(port):
            url = "http://127.0.0.1:%d" % port
            print("Gestartet: %s" % url)
            if open_browser:
                webbrowser.open(url)
            return 0
        time.sleep(0.1)

    print("Start fehlgeschlagen, Details in %s" % LOG_FILE)
    return 1


def stop():
    pid = read_pid()
    if not pid_alive(pid):
        remove_pid_file()
        print("Läuft nicht.")
        return 0
    if IS_WINDOWS:
        subprocess.run(
            ["taskkill", "/F", "/PID", str(pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    else:
        os.kill(pid, 15)
    for _ in range(50):
        if not pid_alive(pid):
            break
        time.sleep(0.1)
    if pid_alive(pid):
        print("Konnte Prozess %d nicht beenden." % pid)
        return 1
    remove_pid_file()
    print("Gestoppt (PID %d)." % pid)
    return 0


def status(port):
    pid = read_pid()
    alive = pid_alive(pid)
    responds = port_responds(port)
    if alive and responds:
        print("Läuft (PID %d): http://127.0.0.1:%d" % (pid, port))
        return 0
    if responds:
        print("Port %d antwortet, aber PID-Datei passt nicht." % port)
        return 1
    if alive:
        print("Prozess %d existiert, aber Port %d antwortet nicht." % (pid, port))
        return 1
    print("Läuft nicht.")
    return 1


def main():
    parser = argparse.ArgumentParser(description="Haushaltskasse lokal starten/stoppen")
    parser.add_argument(
        "command",
        choices=["start", "stop", "status", "run", "serve"],
        metavar="{start,stop,status,run}",
    )
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--no-browser", action="store_true", help="beim Start keinen Browser öffnen")
    args = parser.parse_args()

    if args.command in ("run", "serve"):
        serve(args.port)
    elif args.command == "start":
        sys.exit(start(args.port, open_browser=not args.no_browser))
    elif args.command == "stop":
        sys.exit(stop())
    elif args.command == "status":
        sys.exit(status(args.port))


if __name__ == "__main__":
    main()
