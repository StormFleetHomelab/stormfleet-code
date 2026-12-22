# Status Beacon

> **Disclaimer:** This material is provided as-is, with no warranty
> of any kind. You are responsible for your own setup. Back up and
> test first. The authors are not liable for damage, data loss, or
> downtime resulting from use of this material, and no support is
> guaranteed. Read `NOTICE` before relying on it. Do not use a
> status light as a safety indicator.

A small standalone HTML/CSS/JS beacon you can drop into any
dashboard tile or web page and drive from any trigger you like: an
uptime monitor, a sensor, an API check, a power-loss canary, or
anything else that can answer "ok, warning, alarm, or unknown."

| State | Look | Example meaning |
|---|---|---|
| `ok` | Steady green | All monitored checks are up |
| `warning` | Amber pulse | One check needs attention |
| `alarm` | Red strobe | A condition needs attention now |
| `unknown` | Gray, still | Status data is missing or stale |

## What you need

- Any web page or dashboard that can include a CSS and a JS file
- Something to trigger it: your own monitor, sensor, or API check

No build step, no libraries, no network calls in the beacon itself.

## Quick start

1. Copy `status-beacon.css` and `status-beacon.js` next to your page.
2. Add a placeholder element where the beacon should sit — for
   example the upper-right corner of a tile, above a value:

   ```html
   <link rel="stylesheet" href="status-beacon.css">
   <span id="beacon"></span>
   <script src="status-beacon.js"></script>
   <script>
     var beacon = StatusBeacon.create(document.querySelector("#beacon"), {
       label: "YOUR_MONITOR_NAME",
       state: "ok",
     });
   </script>
   ```

3. Drive it from your trigger:

   ```js
   beacon.setState("ok");       // steady green
   beacon.setState("warning");  // amber pulse
   beacon.setState("alarm");    // red strobe
   beacon.setState("unknown");  // gray
   ```

   Anything unrecognized is treated as `unknown`, so a broken feed
   fails gray instead of pretending everything is fine.

4. Open `example.html` in a browser to see all four states, a
   generic polling-trigger sketch, and the test mode.

## Test mode

Add `?beacon_test=alarm` to the page URL (also `warning`, `ok`,
`unknown`). The beacon shows that state for 60 seconds with a small
**TEST** pill and a tooltip saying it is a visual test, then
returns to the live state and removes the parameter from the URL.
Test mode changes only that browser view — it sends nothing and
triggers no real alert. You can also call
`beacon.startTest("alarm", 60)` from your own code.

## Accessibility

- The beacon carries `role="status"`, an `aria-label`, and a
  tooltip describing the state in words, not just color.
- `prefers-reduced-motion` disables the strobe and pulse; alarm and
  warning keep a strong steady glow and outline instead.

## Generic trigger ideas

- Two canary devices on one circuit both vanish: `alarm`; only one
  vanishes: `warning`; data stops updating: `unknown`.
- A backup job succeeds: `ok`; late: `warning`; failed: `alarm`.
- A sensor crosses a threshold you choose: `warning`, then `alarm`.

Replace every `YOUR_...` placeholder in your private copy. Never
put passwords, tokens, or private network details in page code.

## Files

- `status-beacon.css`: dome styling, four states, reduced-motion
- `status-beacon.js`: `StatusBeacon.create()`, `setState()`,
  `startTest()`, `?beacon_test=` handling
- `example.html`: standalone demo tile with buttons and test mode
- `NOTICE`: full disclaimer
- `LICENSE`: MIT license

## Questions

Questions are welcome at [code@stormrig.net](mailto:code@stormrig.net?subject=Status%20Beacon%20Question%20-%20%5Btopic%5D&body=Version%3A%0ASetup%20%28operating%20system%20and%20services%29%3A%0AQuestion%3A%0A%0APlease%20do%20not%20include%20passwords%2C%20tokens%2C%20or%20private%20network%20details.).
Messages are reviewed as time allows; support is not guaranteed.
Please do not send passwords, tokens, or private network details.
