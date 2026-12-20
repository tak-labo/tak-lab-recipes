#!/usr/bin/env python3
"""Per-machine Proxmox VE answer-file server (stdlib only).

The Proxmox installer POSTs machine info as JSON to the answer URL
(--fetch-from http). This server looks the machine up by MAC address in a
JSON registry and returns that machine's answer file. Unknown machines get
404, so a stray PXE boot never receives an install answer.

Registry format (registry.json):
{
  "00:00:5e:00:53:01": "answers/node-01.toml"
}

Usage:
  python3 server.py --registry registry.json --port 8080
"""

import argparse
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer


def normalize_mac(mac):
    return mac.strip().lower().replace("-", ":")


def find_answer(registry, payload):
    """Return the answer-file path for a machine-info payload, or None."""
    macs = []
    for nic in payload.get("network_interfaces", []) or []:
        mac = nic.get("mac") or nic.get("mac_address")
        if mac:
            macs.append(normalize_mac(mac))
    # Some payloads carry a flat list instead.
    for mac in payload.get("mac_addresses", []) or []:
        macs.append(normalize_mac(mac))
    for mac in macs:
        if mac in registry:
            return registry[mac]
    return None


def make_handler(registry, base_dir):
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            length = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(length) if length else b"{}"
            try:
                payload = json.loads(raw.decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                self.send_error(400, "invalid JSON")
                return
            rel = find_answer(registry, payload)
            if rel is None:
                self.send_error(404, "unknown machine")
                return
            path = os.path.join(base_dir, rel)
            try:
                with open(path, "rb") as fh:
                    body = fh.read()
            except OSError:
                self.send_error(500, "answer file missing")
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, fmt, *args):
            sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    return Handler


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", default="registry.json")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args(argv)

    with open(args.registry, encoding="utf-8") as fh:
        raw_registry = json.load(fh)
    registry = {normalize_mac(k): v for k, v in raw_registry.items()}
    base_dir = os.path.dirname(os.path.abspath(args.registry))

    server = HTTPServer((args.host, args.port), make_handler(registry, base_dir))
    print(f"serving answers for {len(registry)} machine(s) on {args.host}:{args.port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
