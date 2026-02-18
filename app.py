"""
My Application - A native-looking desktop application powered by Python.

This script:
1. Starts a Flask web server on a random available port
2. Opens the browser in "app mode" (--app flag) which hides ALL browser chrome:
   - No address bar
   - No tabs
   - No bookmarks bar
   - No navigation buttons
3. Creates the perfect illusion of a native desktop application

Works with Chrome, Edge, or Brave (any Chromium-based browser).
"""

import os
import sys
import time
import socket
import signal
import threading
import subprocess
import webbrowser
from flask import Flask, render_template

# ===== Flask App =====
app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


def find_free_port():
    """Find a free port on localhost."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("", 0))
        return s.getsockname()[1]


def start_server(port):
    """Start the Flask server in a background thread."""
    app.run(host="127.0.0.1", port=port, debug=False, use_reloader=False)


def find_chromium_browser():
    """Find a Chromium-based browser on the system (Chrome, Edge, or Brave)."""
    candidates = [
        # Google Chrome
        os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe"),
        # Microsoft Edge
        os.path.expandvars(r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"),
        os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
        # Brave
        os.path.expandvars(r"%ProgramFiles%\BraveSoftware\Brave-Browser\Application\brave.exe"),
        os.path.expandvars(r"%LocalAppData%\BraveSoftware\Brave-Browser\Application\brave.exe"),
    ]

    for path in candidates:
        if os.path.isfile(path):
            return path

    return None


def open_in_app_mode(url, browser_path):
    """Open a Chromium browser in app mode - no address bar, no tabs, no navigation."""
    cmd = [
        browser_path,
        f"--app={url}",
        "--new-window",
        f"--window-size=960,680",
        "--disable-extensions",
        "--disable-infobars",
        "--no-first-run",
        "--no-default-browser-check",
    ]
    return subprocess.Popen(cmd)


# ===== Main Entry Point =====
if __name__ == "__main__":
    port = find_free_port()
    url = f"http://127.0.0.1:{port}"

    # Start Flask in a background daemon thread
    server_thread = threading.Thread(target=start_server, args=(port,), daemon=True)
    server_thread.start()

    print()
    print("  +==========================================+")
    print("  |         My Application v1.0.0            |")
    print("  +==========================================+")
    print(f"  |  Server: {url:<32}|")
    print("  |  Status: Running                        |")
    print("  +==========================================+")
    print()

    # Give server a moment to start
    time.sleep(0.5)

    # Find a Chromium browser and open in app mode
    browser_path = find_chromium_browser()

    if browser_path:
        browser_name = os.path.basename(browser_path).replace(".exe", "").title()
        print(f"  [*] Opening with {browser_name} in App Mode...")
        print("  [*] All browser controls are hidden - looks like a native app!")
        print()
        print("  Press Ctrl+C to close the application.")
        print()

        browser_process = open_in_app_mode(url, browser_path)

        try:
            # Keep the server running until Ctrl+C or browser is closed
            while True:
                # Check if the browser process is still running
                if browser_process.poll() is not None:
                    print("\n  [*] Application window closed. Shutting down...")
                    break
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n  [*] Shutting down gracefully...")
            browser_process.terminate()
    else:
        # Fallback: open in default browser
        print("  [!] No Chromium browser found. Opening in default browser...")
        print("  [!] Note: Browser controls will be visible in non-Chromium browsers.")
        webbrowser.open(url)

        try:
            print("\n  Press Ctrl+C to stop the server.\n")
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n  [*] Shutting down...")

    print("  [*] Application closed.")
