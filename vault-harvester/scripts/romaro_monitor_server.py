"""Local & Tailscale HTTP server for X:\\Romaro Database - Game Design Docs\\monitor.html."""

from __future__ import annotations

import argparse
import http.server
import ipaddress
import json
import socketserver
import subprocess
import sys
from typing import Any

from harvest_telemetry import DB_ROOT, STATUS_JSON, TelemetryStore

TAILSCALE_V4_NET = ipaddress.ip_network("100.64.0.0/10")
TAILSCALE_V6_NET = ipaddress.ip_network("fd7a:115c:a1e0::/48")
ALLOW_LAN = False
TAILSCALE_INFO: dict[str, Any] = {"ipv4": "", "dns_name": "", "urls": []}


def get_tailscale_info(port: int) -> dict[str, Any]:
    """Inspect local Tailscale status and serve config to build reachable URLs."""
    info: dict[str, Any] = {"ipv4": "", "dns_name": "", "host_name": "", "urls": []}
    try:
        res = subprocess.run(
            ["tailscale", "status", "--json"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if res.returncode == 0 and res.stdout.strip():
            data = json.loads(res.stdout)
            self_node = data.get("Self") or {}
            ips = self_node.get("TailscaleIPs") or []
            for addr in ips:
                if ":" not in str(addr):
                    info["ipv4"] = str(addr).strip()
                    break
            dns = str(self_node.get("DNSName") or "").strip().rstrip(".").lower()
            host_name = str(self_node.get("HostName") or "").strip().lower()
            info["dns_name"] = dns
            info["host_name"] = host_name
    except Exception:
        pass

    urls: list[str] = []
    if info["dns_name"]:
        urls.append(f"http://{info['dns_name']}:{port}/")
    if info["host_name"]:
        urls.append(f"http://{info['host_name']}:{port}/")
    if info["ipv4"]:
        urls.append(f"http://{info['ipv4']}:{port}/")

    try:
        serve_res = subprocess.run(
            ["tailscale", "serve", "status", "--json"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if serve_res.returncode == 0 and serve_res.stdout.strip() and info["dns_name"]:
            serve_data = json.loads(serve_res.stdout)
            web = serve_data.get("Web") or {}
            for host_key in web:
                if ":443" in str(host_key).lower():
                    https_url = f"https://{info['dns_name']}/"
                    if https_url not in urls:
                        urls.insert(0, https_url)
                    break
    except Exception:
        pass

    info["urls"] = urls
    return info


def is_client_allowed(client_ip: str) -> bool:
    """Allow loopback, Tailscale CGNAT/ULA ranges, or LAN when --allow-lan is enabled."""
    if ALLOW_LAN:
        return True
    try:
        ip_obj = ipaddress.ip_address(client_ip)
        if isinstance(ip_obj, ipaddress.IPv6Address) and ip_obj.ipv4_mapped is not None:
            ip_obj = ip_obj.ipv4_mapped
        return bool(
            ip_obj.is_loopback
            or (ip_obj.version == 4 and ip_obj in TAILSCALE_V4_NET)
            or (ip_obj.version == 6 and ip_obj in TAILSCALE_V6_NET)
        )
    except ValueError:
        return False


class MonitorHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DB_ROOT), **kwargs)

    def log_message(self, format: str, *args) -> None:
        return

    def do_GET(self) -> None:
        client_ip = self.client_address[0] if self.client_address else ""
        if not is_client_allowed(client_ip):
            self.send_response(403)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"403 Forbidden: Access restricted to localhost and Tailscale.")
            return

        path = self.path.split("?", 1)[0].lower()
        if path in ("/", "/monitor", "/monitor.html"):
            self.path = "/monitor.html"
            return super().do_GET()
        if path in ("/chat", "/chat.html"):
            self.path = "/chat.html"
            return super().do_GET()
        if path == "/api/rag/providers":
            from romaro_rag import RomaroChatEngine

            return self._send_json(200, RomaroChatEngine.list_providers())
        if path == "/api/status":
            if STATUS_JSON.exists():
                try:
                    data = json.loads(STATUS_JSON.read_text(encoding="utf-8"))
                except Exception:
                    data = TelemetryStore().data
            else:
                data = TelemetryStore().data
            data["network"] = TAILSCALE_INFO
            return self._send_json(200, data)
        return super().do_GET()

    def _send_json(self, code: int, obj: Any) -> None:
        payload = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(payload)

    def do_POST(self) -> None:
        client_ip = self.client_address[0] if self.client_address else ""
        if not is_client_allowed(client_ip):
            return self._send_json(403, {"error": "403 Forbidden: Access restricted to localhost and Tailscale."})

        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(min(length, 2_000_000)) if length > 0 else b"{}"
        try:
            body = json.loads(raw.decode("utf-8", errors="replace"))
        except Exception:
            return self._send_json(400, {"error": "Invalid JSON body"})

        path = self.path.split("?", 1)[0].lower()
        try:
            from romaro_rag import HybridRetriever, RomaroChatEngine

            if path == "/api/rag/search":
                res = HybridRetriever().search(
                    query=str(body.get("query") or ""),
                    top_k=int(body.get("top_k") or 8),
                    bucket=str(body.get("bucket") or ""),
                    game=str(body.get("game") or ""),
                    expand_context=bool(body.get("expand_context", True)),
                    use_reranker=bool(body.get("use_reranker", True)),
                )
                return self._send_json(200, res)
            if path == "/api/rag/chat":
                res = RomaroChatEngine().chat(
                    message=str(body.get("message") or ""),
                    history=body.get("history") or [],
                    provider=str(body.get("provider") or "auto"),
                    model=str(body.get("model") or ""),
                    top_k=int(body.get("top_k") or 8),
                    bucket=str(body.get("bucket") or ""),
                    game=str(body.get("game") or ""),
                    expand_context=bool(body.get("expand_context", True)),
                    use_reranker=bool(body.get("use_reranker", True)),
                )
                return self._send_json(200, res)
        except Exception as exc:
            return self._send_json(500, {"error": str(exc)})
        return self._send_json(404, {"error": "Unknown POST endpoint"})


def main() -> None:
    global ALLOW_LAN, TAILSCALE_INFO
    parser = argparse.ArgumentParser(description="Serve Romaro Database Live Monitor on localhost & Tailscale.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8770, help="Bind port (default: 8770)")
    parser.add_argument("--allow-lan", action="store_true", help="Also allow non-Tailscale LAN clients")
    args = parser.parse_args()

    ALLOW_LAN = bool(args.allow_lan)
    TAILSCALE_INFO = get_tailscale_info(args.port)

    socketserver.ThreadingTCPServer.allow_reuse_address = sys.platform != "win32"
    with socketserver.ThreadingTCPServer((args.host, args.port), MonitorHandler) as httpd:
        print(f"Romaro Monitor serving at http://127.0.0.1:{args.port}/ (bound to {args.host}:{args.port})")
        for url in TAILSCALE_INFO.get("urls") or []:
            print(f"Tailscale URL: {url}")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
