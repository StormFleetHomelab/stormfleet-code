# StormFleet Code

Sanitized homelab code and build guides from the StormFleet project. Generic editions only: sample data, example settings, and placeholders you adapt to your own setup.

> **Disclaimer:** This code is provided as-is, with no warranty and no guaranteed support. You are responsible for your own setup. Back up your system and test changes before relying on them, especially with electrical equipment, heating, water systems, animals, and home automation. To the fullest extent allowed by law, the authors are not liable for damage, data loss, downtime, injury, or other problems resulting from using or modifying this code. Every package includes the full disclaimer in `NOTICE`.

Questions are welcome at **code@stormrig.net**. Messages are reviewed as time allows. Please do not send passwords, tokens, or private network details.

Downloads and plain-English guides: https://stormrig.net/code/

## Packages

| Package | What it is |
|---|---|
| `packages/homelab-dashboard` | Generic command-center dashboard with fictional sample data and coop switch safety rules |
| `packages/speedtest-history-collector` | Small collector that keeps a rolling JSON speed-test history |
| `packages/backup-script-pattern` | Tar + checksum + retention backup pattern with example settings |
| `packages/landing-page-template` | Generic static landing page, no artwork or special fonts |
| `packages/coop-power-loss-ping-monitor` | How-to for detecting coop power loss by watching coop-powered devices |
| `packages/coop-automation-examples` | Generic Home Assistant coop automation YAML examples with example setpoints |
| `packages/led-status-automation` | Generic Home Assistant LED status-color automation YAML with hourly re-assert |
| `packages/status-beacon` | Standalone HTML/CSS/JS status beacon: green OK, amber pulse, red strobe, gray unknown, 60-second test mode |

Each package has its own README, NOTICE disclaimer, and MIT license. Replace every `YOUR_...` placeholder and masked address such as `xxx.xxx.xxx.xxx` with your own values in your private copy. Never commit real tokens, passwords, webhooks, or private network details.

## Coming soon: Bambu Lab Home Assistant integration

Custom Home Assistant integration work is in progress and still being tested. There is no download yet, and no release date is promised. Compatibility and support are not guaranteed.

This placeholder is provided for information only, as-is, with no warranty and no guaranteed support. If a public version is released later, back up your system and test carefully before relying on it.

Questions are welcome at **code@stormrig.net**. Messages are reviewed as time allows. Please do not send passwords, tokens, access codes, or private network details.
