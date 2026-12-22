#!/usr/bin/env python3
"""Homelab Command Center — generic public edition.

A single-file, standard-library-only dashboard. It runs standalone on
sample data so anyone can preview it before wiring up real services.

Optional integrations (Uptime Kuma, Home Assistant, Smokeping, speed
test history, patch status) are disabled by default in
config.example.json and use obvious placeholders. Copy that file to
config.json and fill in your own values to start connecting things.
Never commit a config.json that contains a real token.

DISCLAIMER: This software is provided as-is, with no warranty of any
kind. You are responsible for your own setup. Back up and test first,
especially anything involving electrical loads or automations that
control heat, water, or animals. The authors are not liable for
damage, data loss, downtime, or injury resulting from use of this
software, and no support is guaranteed. See NOTICE and LICENSE.

Questions: code@stormrig.net — messages are reviewed as time
allows; support is not guaranteed. Do not send passwords, tokens,
or private network details.

Safety design carried over from the original build:
  * Coop switch toggles require an explicit confirmation.
  * One outlet can be marked display-only. The server hard-rejects
    toggle attempts for it (HTTP 403), even if a client asks.
  * Toggle requests are allowlisted by switch id, size-capped, and
    must be JSON.
"""
import copy
import html
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

BASE = os.path.dirname(os.path.abspath(__file__))
MAX_BODY = 4096


def load_json(name, fallback=None):
    path = os.path.join(BASE, name)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    return fallback


CONFIG = load_json("config.json") or load_json("config.example.json", {})
SAMPLE = load_json("sample_data.json", {})
# Mutable in-memory copy so sample toggles feel real during preview.
STATE = copy.deepcopy(SAMPLE)

SITE = CONFIG.get("site", {})
TITLE = SITE.get("title", "Homelab Command Center")
SUBTITLE = SITE.get("subtitle", "Generic public edition — sample data")
INTEGRATIONS = CONFIG.get("integrations", {})


def esc(value):
    return html.escape(str(value), quote=True)


LOGO_SVG = """
<svg class="logo" viewBox="0 0 100 100" aria-hidden="true">
  <rect x="10" y="10" width="36" height="36" rx="8" fill="none" stroke="currentColor" stroke-width="6"/>
  <rect x="54" y="10" width="36" height="36" rx="8" fill="currentColor" opacity=".55"/>
  <rect x="10" y="54" width="36" height="36" rx="8" fill="currentColor" opacity=".55"/>
  <rect x="54" y="54" width="36" height="36" rx="8" fill="none" stroke="currentColor" stroke-width="6"/>
</svg>
"""

CSS = """
:root{--bg:#04101f;--panel:rgba(13,32,54,.78);--panel2:rgba(18,42,70,.85);
--line:rgba(110,180,255,.22);--text:#e8f2ff;--muted:#9db8d6;--accent:#39c2ff;
--good:#37e08b;--warn:#ffb84d;--bad:#ff6b6b;--radius:16px}
*{box-sizing:border-box}body{margin:0;color:var(--text);
font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
background:radial-gradient(1100px 600px at 80% -10%,#123a66 0%,transparent 60%),
radial-gradient(900px 500px at 0% 110%,#0a2c4d 0%,transparent 55%),
linear-gradient(160deg,#030d1a,#06182e 55%,#030d1a);min-height:100vh}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
header{display:flex;align-items:center;gap:16px;padding:22px 28px 8px;flex-wrap:wrap}
.logo{width:52px;height:52px;color:var(--accent)}
h1{margin:0;font-size:30px;letter-spacing:.4px}.sub{color:var(--muted);margin-top:2px}
nav{display:flex;gap:8px;padding:12px 28px;flex-wrap:wrap}
nav a{padding:8px 14px;border:1px solid var(--line);border-radius:999px;color:var(--text);
background:rgba(10,26,46,.6)}nav a.active{background:var(--accent);color:#03263d;font-weight:700}
main{padding:10px 28px 40px;max-width:1280px;margin:0 auto}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);
padding:18px;backdrop-filter:blur(6px);box-shadow:0 10px 30px rgba(0,0,0,.35)}
.card h2{margin:0 0 12px;font-size:18px}.big{font-size:36px;font-weight:800}
.muted{color:var(--muted)}.dot{display:inline-block;width:10px;height:10px;border-radius:50%;
margin-right:7px;background:var(--good);box-shadow:0 0 10px var(--good);animation:pulse 2.4s infinite}
.dot.warn{background:var(--warn);box-shadow:0 0 10px var(--warn)}
.dot.bad{background:var(--bad);box-shadow:0 0 10px var(--bad)}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.45}}
table{width:100%;border-collapse:collapse}th,td{padding:9px 8px;text-align:left;
border-bottom:1px solid rgba(110,180,255,.14)}th{color:var(--muted);font-weight:600}
.pills{display:flex;flex-wrap:wrap;gap:9px}
.pill{border:1px solid var(--line);background:rgba(8,22,40,.75);color:var(--text);
border-radius:999px;padding:9px 14px;font-size:14px;cursor:pointer}
.pill.on{border-color:var(--good);color:#c9ffe2}.pill.on::before{content:"● ";color:var(--good)}
.pill.off::before{content:"○ ";color:var(--muted)}
.pill[disabled]{cursor:not-allowed;opacity:.75}
.badge{display:inline-block;padding:2px 9px;border-radius:999px;font-size:12px;
border:1px solid var(--line);color:var(--muted)}
.badge.good{color:#c9ffe2;border-color:var(--good)}.badge.warn{color:#ffe2b8;border-color:var(--warn)}
.bars{display:flex;align-items:flex-end;gap:10px;height:130px;padding-top:10px}
.bar-wrap{flex:1;text-align:center}.bar{margin:0 auto;width:70%;border-radius:6px 6px 0 0;
background:linear-gradient(180deg,var(--accent),#1668a8)}
.note{border-left:3px solid var(--warn);padding:10px 14px;background:rgba(255,184,77,.08);
border-radius:8px;margin:16px 0}
footer{color:var(--muted);padding:0 28px 28px;max-width:1280px;margin:0 auto;font-size:13px}
#toast{position:fixed;right:22px;bottom:22px;background:#0b2745;border:1px solid var(--line);
border-radius:12px;padding:13px 16px;display:none;max-width:360px;box-shadow:0 12px 32px rgba(0,0,0,.45)}
svg.map{width:100%;height:auto}.node{fill:#0d2440;stroke:var(--accent);stroke-width:1.5}
.node-label{fill:var(--text);font-size:13px;text-anchor:middle}
.node-sub{fill:var(--muted);font-size:11px;text-anchor:middle}
.link{stroke:rgba(110,180,255,.45);stroke-width:2}
"""

JS = """
function toast(msg){const t=document.getElementById('toast');t.textContent=msg;
t.style.display='block';setTimeout(()=>t.style.display='none',4200);}
async function toggleSwitch(btn){
  const id=btn.dataset.id,name=btn.dataset.name;
  if(!confirm('Toggle '+name+'?\\n\\nAutomations may change it back.'))return;
  btn.disabled=true;
  try{
    const r=await fetch('/api/coop/toggle',{method:'POST',
      headers:{'Content-Type':'application/json'},
      body:JSON.stringify({id:id,confirm:true})});
    const data=await r.json();
    if(!r.ok){toast(data.error||'Toggle failed');return;}
    btn.className='pill '+data.state;
    toast(name+' is now '+data.state.toUpperCase()+' (sample data)');
  }catch(e){toast('Request failed: '+e);}
  finally{btn.disabled=false;}
}
"""


NAV = [("/", "Command Center"), ("/map", "Network Map"),
       ("/monitoring", "Monitoring"), ("/latency", "Latency"),
       ("/architecture", "Architecture"), ("/patch", "Patch Status")]


def layout(active, heading, body):
    nav = "".join(
        f'<a href="{href}" class="{"active" if href == active else ""}">{label}</a>'
        for href, label in NAV)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(heading)} — {esc(TITLE)}</title><style>{CSS}</style></head>
<body><header>{LOGO_SVG}<div><h1>{esc(TITLE)}</h1>
<div class="sub">{esc(SUBTITLE)}</div></div></header>
<nav>{nav}</nav><main>{body}</main>
<footer>Generic public edition. All names, addresses, and readings on
these pages are fictional sample data. Wire up your own services in
config.json — see the README.<br><br>
<strong>Disclaimer:</strong> Provided as-is, with no warranty. You are
responsible for your own setup — back up and test first, especially
with electrical loads and automations controlling heat, water, or
animals. No liability for damage, data loss, or downtime, and no
support is guaranteed. See NOTICE and LICENSE in the download.<br><br>Questions are welcome at <a href="mailto:code@stormrig.net?subject=Homelab%20Dashboard%20Question%20-%20%5Btopic%5D&amp;body=Dashboard%20version%3A%0ASetup%20%28operating%20system%20and%20services%29%3A%0AQuestion%3A%0A%0APlease%20do%20not%20include%20passwords%2C%20tokens%2C%20or%20private%20network%20details.">code@stormrig.net</a>. Messages are reviewed as time allows; support is not guaranteed. Please do not send passwords, tokens, or private network details.</footer>
<div id="toast"></div><script>{JS}</script></body></html>"""


def status_dot(status):
    cls = {"up": "", "warn": "warn", "down": "bad"}.get(status, "warn")
    return f'<span class="dot {cls}"></span>'


def coop_pills():
    pills = []
    for sw in STATE.get("coop", {}).get("switches", []):
        label = esc(sw["name"])
        if sw.get("display_only"):
            pills.append(
                f'<button class="pill {esc(sw["state"])}" disabled '
                f'title="Display only — this outlet is never switched '
                f'from the dashboard">{label} · display only</button>')
        else:
            pills.append(
                f'<button class="pill {esc(sw["state"])}" '
                f'data-id="{esc(sw["id"])}" data-name="{label}" '
                f'onclick="toggleSwitch(this)">{label}</button>')
    return "".join(pills)


def page_home():
    services = STATE.get("services", [])
    monitors = STATE.get("monitors", [])
    coop = STATE.get("coop", {})
    speed = STATE.get("speedtest", [])
    latest = speed[-1] if speed else {"down": 0, "up": 0}
    up_count = sum(1 for m in monitors if m["status"] == "up")
    cards = "".join(
        f'<div class="card"><h2>{status_dot(s["status"])}{esc(s["name"])}</h2>'
        f'<div class="muted">{esc(s["detail"])}</div>'
        f'<p><span class="badge">{esc(s["meta"])}</span></p>'
        f'<a href="{esc(s["url"])}">{esc(s["url"])}</a></div>'
        for s in services)
    max_down = max((d["down"] for d in speed), default=1)
    bars = "".join(
        f'<div class="bar-wrap"><div class="bar" '
        f'style="height:{round(100 * d["down"] / max_down)}px"></div>'
        f'<div class="muted">{esc(d["label"])}<br>{d["down"]}</div></div>'
        for d in speed)
    body = f"""
<div class="note"><strong>Disclaimer:</strong> This dashboard is
provided as-is, with no warranty. You are responsible for your own
setup — back up and test first, especially anything involving
electrical loads or automations that control heat, water, or
animals. The authors are not liable for damage, data loss, or
downtime, and no support is guaranteed. Everything below is sample
data until you connect your own services.<br><br>Questions are welcome at <a href="mailto:code@stormrig.net?subject=Homelab%20Dashboard%20Question%20-%20%5Btopic%5D&amp;body=Dashboard%20version%3A%0ASetup%20%28operating%20system%20and%20services%29%3A%0AQuestion%3A%0A%0APlease%20do%20not%20include%20passwords%2C%20tokens%2C%20or%20private%20network%20details.">code@stormrig.net</a>. Messages are reviewed as time allows; support is not guaranteed. Please do not send passwords, tokens, or private network details.</div>
<div class="grid">
 <div class="card"><h2>Services</h2><div class="big">{len(services)}</div>
  <div class="muted">sample shortcuts below</div></div>
 <div class="card"><h2>Monitors up</h2><div class="big">{up_count}/{len(monitors)}</div>
  <div class="muted">sample checks</div></div>
 <div class="card"><h2>Coop temperature</h2>
  <div class="big">{esc(coop.get("temperature_f", "—"))}°F</div>
  <div class="muted">humidity {esc(coop.get("humidity_pct", "—"))}% · {esc(coop.get("updated", ""))}</div></div>
 <div class="card"><h2>Internet speed</h2>
  <div class="big">{latest["down"]} <span class="muted" style="font-size:18px">Mbps down</span></div>
  <div class="muted">{latest["up"]} Mbps up · sample history</div></div>
</div>
<h2 style="margin:26px 0 12px">Coop switches</h2>
<div class="card"><div class="pills">{coop_pills()}</div>
<p class="muted">Toggles ask for confirmation first. The water heater
controller is display-only: the server rejects toggle attempts for it,
so it can never be switched off from this page by accident. In this
generic edition the toggles change sample state only.</p></div>
<h2 style="margin:26px 0 12px">Services</h2>
<div class="grid">{cards}</div>
<h2 style="margin:26px 0 12px">Speed test history (sample)</h2>
<div class="card"><div class="bars">{bars}</div></div>
"""
    return layout("/", "Command Center", body)


def _node(x, y, label, sub):
    return (f'<rect class="node" x="{x - 75}" y="{y - 28}" width="150" '
            f'height="56" rx="12"/><text class="node-label" x="{x}" '
            f'y="{y - 2}">{esc(label)}</text><text class="node-sub" '
            f'x="{x}" y="{y + 16}">{esc(sub)}</text>')


def page_map():
    links = "".join(
        f'<line class="link" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
        for x1, y1, x2, y2 in [(450, 90, 180, 210), (450, 90, 450, 210),
                               (450, 90, 720, 210), (180, 210, 180, 340),
                               (450, 210, 450, 340), (720, 210, 720, 340)])
    nodes = "".join([
        _node(450, 90, "Gateway", "xxx.xxx.xxx.xxx"),
        _node(180, 210, "Switch", "wired core"),
        _node(450, 210, "Access Point", "Wi-Fi"),
        _node(720, 210, "Server", "xxx.xxx.xxx.xxx"),
        _node(180, 340, "NAS", "xxx.xxx.xxx.xxx"),
        _node(450, 340, "Home Assistant", "xxx.xxx.xxx.xxx"),
        _node(720, 340, "Coop Devices", "sensors + plugs"),
    ])
    body = f"""<div class="card"><h2>Fictional sample network</h2>
<svg class="map" viewBox="0 0 900 420">{links}{nodes}</svg>
<p class="muted">Replace this sample topology with your own. Addresses
are masked on purpose.</p></div>"""
    return layout("/map", "Network Map", body)


def integration_note(key, label):
    cfg = INTEGRATIONS.get(key, {})
    if cfg.get("enabled"):
        return (f'<div class="note">{esc(label)} is marked enabled in '
                f'config.json. This generic edition still shows sample '
                f'data — see the README for wiring notes.</div>')
    return (f'<div class="note">{esc(label)} integration is disabled. '
            f'Showing sample data. Enable it in config.json when you '
            f'are ready to connect your own instance.</div>')


def page_monitoring():
    rows = "".join(
        f'<tr><td>{status_dot(m["status"])}{esc(m["name"])}</td>'
        f'<td>{esc(m["target"])}</td><td>{m["ping_ms"]} ms</td>'
        f'<td>{esc(m["uptime"])}</td></tr>'
        for m in STATE.get("monitors", []))
    body = f"""{integration_note("uptime_kuma", "Uptime Kuma")}
<div class="card"><h2>Monitors (sample)</h2><table>
<tr><th>Name</th><th>Target</th><th>Ping</th><th>Uptime</th></tr>{rows}
</table><p class="muted">Tip from the original build: pinging two
devices that share a circuit is a simple power-loss alarm. If both go
down while the gateway stays up, that circuit probably tripped.</p></div>"""
    return layout("/monitoring", "Monitoring", body)


def page_latency():
    rows = "".join(
        f'<tr><td>{esc(r["name"])}</td><td>{r["avg_ms"]} ms</td>'
        f'<td>{r["max_ms"]} ms</td><td>{r["loss_pct"]}%</td></tr>'
        for r in STATE.get("latency", []))
    body = f"""{integration_note("smokeping", "Smokeping")}
<div class="card"><h2>Latency (sample)</h2><table>
<tr><th>Target</th><th>Average</th><th>Max</th><th>Loss</th></tr>{rows}
</table></div>"""
    return layout("/latency", "Latency", body)


def page_architecture():
    body = """<div class="grid">
<div class="card"><h2>Dashboard host</h2><p class="muted">A small
always-on computer (for example a Raspberry Pi) serves this page on
your local network. It only reads status and sends confirmed toggle
requests — automations live in Home Assistant, not here.</p></div>
<div class="card"><h2>Automation hub</h2><p class="muted">Home
Assistant owns the coop rules: heat, water, lights, and exhaust.
The dashboard is a window and a careful remote control, never the
brain.</p></div>
<div class="card"><h2>Monitoring</h2><p class="muted">An uptime
monitor pings key devices every minute. Two devices on one circuit
going silent together means power loss on that circuit.</p></div>
<div class="card"><h2>Safety rules</h2><p class="muted">Confirm
before toggling. Display-only outlets are rejected by the server.
Tokens stay in a local config file that is never shared. Sample data
ships by default so the page is safe to show anyone.</p></div>
</div>
<div class="note">This is a fictional example layout. Draw your own
here once you adapt the dashboard — and think twice before publishing
a map of your real network.</div>"""
    return layout("/architecture", "Architecture", body)


def page_patch():
    def badge(host):
        if host["updates"] == 0 and not host["reboot"]:
            return '<span class="badge good">up to date</span>'
        if host["reboot"]:
            return '<span class="badge warn">reboot pending</span>'
        return f'<span class="badge warn">{host["updates"]} updates</span>'
    rows = "".join(
        f'<tr><td>{esc(h["name"])}</td><td>{esc(h["os"])}</td>'
        f'<td>{badge(h)}</td><td>{esc(h["checked"])}</td></tr>'
        for h in STATE.get("patch_hosts", []))
    body = f"""{integration_note("patch_status", "Patch status")}
<div class="card"><h2>Hosts (sample)</h2><table>
<tr><th>Host</th><th>OS</th><th>Status</th><th>Checked</th></tr>{rows}
</table></div>"""
    return layout("/patch", "Patch Status", body)


PAGES = {"/": page_home, "/map": page_map, "/monitoring": page_monitoring,
         "/latency": page_latency, "/architecture": page_architecture,
         "/patch": page_patch}


def coop_switches():
    return STATE.get("coop", {}).get("switches", [])


def handle_toggle(payload):
    """Return (status_code, dict). Sample-mode toggle with safety rules."""
    if not isinstance(payload, dict):
        return 400, {"error": "JSON object required"}
    switch_id = payload.get("id")
    if payload.get("confirm") is not True:
        return 400, {"error": "Confirmation required"}
    for sw in coop_switches():
        if sw["id"] == switch_id:
            if sw.get("display_only"):
                return 403, {"error": f'{sw["name"]} is display-only '
                                      f'and cannot be toggled'}
            ha = INTEGRATIONS.get("home_assistant", {})
            if ha.get("enabled"):
                return 501, {"error": "Home Assistant wiring is a "
                                      "placeholder in the generic "
                                      "edition — see README"}
            sw["state"] = "off" if sw["state"] == "on" else "on"
            return 200, {"id": sw["id"], "state": sw["state"],
                         "sample": True}
    return 404, {"error": "Unknown switch id"}


class Handler(BaseHTTPRequestHandler):
    server_version = "HomelabDashboard/1.0"

    def log_message(self, fmt, *args):  # keep console quiet
        pass

    def _send(self, code, body, content_type="text/html; charset=utf-8"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        self.wfile.write(data)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj), "application/json")

    def do_GET(self):
        path = urlparse(self.path).path
        if path in PAGES:
            self._send(200, PAGES[path]())
        elif path == "/api/status":
            self._json(200, {"ok": True, "sample": True,
                             "title": TITLE,
                             "integrations": {
                                 k: bool(v.get("enabled"))
                                 for k, v in INTEGRATIONS.items()}})
        elif path == "/api/coop":
            self._json(200, STATE.get("coop", {}))
        else:
            self._send(404, layout("", "Not found",
                                   "<div class='card'><h2>Not found</h2>"
                                   "</div>"))

    def do_POST(self):
        path = urlparse(self.path).path
        if path != "/api/coop/toggle":
            return self._json(404, {"error": "Not found"})
        if "application/json" not in self.headers.get("Content-Type", ""):
            return self._json(415, {"error": "JSON required"})
        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0 or length > MAX_BODY:
            return self._json(413, {"error": "Body size not allowed"})
        try:
            payload = json.loads(self.rfile.read(length))
        except (ValueError, UnicodeDecodeError):
            return self._json(400, {"error": "Invalid JSON"})
        code, obj = handle_toggle(payload)
        self._json(code, obj)


def main():
    bind = SITE.get("bind", "127.0.0.1")
    port = int(os.environ.get("PORT", SITE.get("port", 8090)))
    server = ThreadingHTTPServer((bind, port), Handler)
    print(f"{TITLE} (generic edition, sample data)")
    print(f"Open http://{bind}:{port}/  — Ctrl+C to stop")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
