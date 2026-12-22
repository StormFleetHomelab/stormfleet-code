# LED Status Automation

> **Disclaimer:** This material is provided as-is, with no warranty
> of any kind. You are responsible for your own setup. Back up and
> test first. The authors are not liable for damage, data loss, or
> downtime resulting from use of this material, and no support is
> guaranteed. Read `NOTICE` before connecting real devices. Do not
> use a status light as a safety indicator.

Generic Home Assistant automation examples that drive a color LED
strip or light from a device status sensor, so you can see the state
of a machine at a glance:

| Example state | Example color |
|---|---|
| `idle` | Blue |
| `printing` | Green |
| `paused` | Amber |
| `error` | Red |
| `done` | Purple |

An hourly re-assert automation re-applies the current color once an
hour and after a Home Assistant restart. That fixes lights that
forget their color after a power blink, a reconnect, or a manual
change in another app.

## What you need

- Home Assistant
- A color-capable light or LED strip already working in Home Assistant
- A status sensor that reports states you can map to the examples

## Before you use these

1. Back up Home Assistant.
2. Replace `sensor.your_device_status` and `light.your_status_led`
   in `automations.yaml` with your own entity ids.
3. If your sensor uses different state words, change the `to:` values
   and the hourly re-assert choices to match your sensor exactly.
4. Pick colors and brightness that suit your room. The values here
   are examples only.
5. Test each state while present, then watch one hourly re-assert.

## Files

- `automations.yaml`: five status automations plus the hourly
  re-assert, with generic placeholder entity ids
- `entity-map.example.json`: a checklist of entities and colors to
  replace
- `NOTICE`: full disclaimer
- `LICENSE`: MIT license

## Questions

Questions are welcome at [code@stormrig.net](mailto:code@stormrig.net?subject=LED%20Status%20Automation%20Question%20-%20%5Btopic%5D&body=Version%3A%0ASetup%20%28operating%20system%20and%20services%29%3A%0AQuestion%3A%0A%0APlease%20do%20not%20include%20passwords%2C%20tokens%2C%20or%20private%20network%20details.).
Messages are reviewed as time allows; support is not guaranteed.
Please do not send passwords, tokens, or private network details.
