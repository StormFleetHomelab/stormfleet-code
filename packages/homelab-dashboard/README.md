# Homelab Command Center — Generic Public Edition

A one-page-at-a-glance dashboard for a home lab: services, uptime
monitors, latency, patch status, a network map, and a chicken-coop
switch tile with safety rules built in.

This is the **generic edition**. Every name, address, and reading is
fictional sample data, so it is safe to run, screenshot, and share
before you connect anything real.

> **Disclaimer:** This software is provided as-is, with no warranty
> of any kind. You are responsible for your own setup. Back up and
> test first, especially anything involving electrical loads or
> automations that control heat, water, or animals. The authors are
> not liable for damage, data loss, downtime, or injury resulting
> from use of this software, and no support is guaranteed. Read
> `NOTICE` before connecting real devices.

## Run it (2 minutes)

You need Python 3.9 or newer. There is nothing to install — the app
uses only the Python standard library.

```bash
cd homelab-dashboard
python3 app.py
```

Then open <http://127.0.0.1:8090/> in your browser. Press Ctrl+C in
the terminal to stop it.

To use a different port: `PORT=9000 python3 app.py`

## What you get

- **Command Center** — service shortcuts, monitor summary, coop
  temperature, speed-test history, and coop switch pills.
- **Network Map** — a fictional sample topology you can redraw.
- **Monitoring** — sample uptime checks, including the two-devices-
  one-circuit power-loss trick.
- **Latency** — sample ping averages, maximums, and loss.
- **Architecture** — the example layout and the safety rules.
- **Patch Status** — sample hosts and update state.

## Coop switch safety design

The coop tile is the part worth stealing:

1. Every toggle asks for confirmation first.
2. One outlet can be marked **display-only** (in the sample, the
   water heater controller). The button is disabled *and* the server
   rejects toggle requests for it with HTTP 403, so no client bug or
   stray tap can switch it off.
3. Toggle requests are allowlisted by switch id, must be JSON, and
   are size-capped.
4. Automations stay in Home Assistant. The dashboard is a window and
   a careful remote control, never the brain — if the dashboard dies,
   the coop rules keep running.

In this edition, toggles change sample state in memory and reset when
the app restarts.

## Connecting your own services

Copy the example config and edit your copy:

```bash
cp config.example.json config.json
```

`config.json` has placeholder entries for Uptime Kuma, Home
Assistant, Smokeping, speed-test history, and patch status, all
disabled. Fill in your own addresses there. **Never share or commit a
config.json containing a real token** — `.gitignore` already excludes
it.

Wiring each integration to live data is intentionally left as the
next step: the sample data in `sample_data.json` shows the exact
shape each page expects, so you can replace a sample list with a call
to your own service and keep the page code unchanged.

## Make it yours

- Edit `sample_data.json` to change services, monitors, coop
  switches, hosts, and history.
- Edit the `CSS` block in `app.py` for colors. The look is a deep
  navy, glass-card theme with a generic system font stack and a
  simple generic SVG dashboard icon — no bundled backgrounds, photos, fonts, logos, or other artwork.
- Change the `bind` setting in config.json only if you understand who
  can reach the page on your network. The default binds to localhost.

## Security notes

- This dashboard has no login. Keep it on your local network or
  behind your own authenticated reverse proxy. Do not expose it
  directly to the internet.
- Think twice before publishing a map of your real network. The
  sample map is fictional on purpose.

## License

MIT — see `LICENSE`. Provided as-is; you are responsible for your
own setup, especially anything that switches real loads.

## Questions

Questions are welcome at [code@stormrig.net](mailto:code@stormrig.net?subject=Homelab%20Dashboard%20Question%20-%20%5Btopic%5D&body=Dashboard%20version%3A%0ASetup%20%28operating%20system%20and%20services%29%3A%0AQuestion%3A%0A%0APlease%20do%20not%20include%20passwords%2C%20tokens%2C%20or%20private%20network%20details.).
Messages are reviewed as time allows; support is not guaranteed.
Please do not send passwords, tokens, or private network details.
