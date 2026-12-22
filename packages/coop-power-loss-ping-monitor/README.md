# Coop Power-Loss Ping Monitor

> **Disclaimer:** This material is provided as-is, with no warranty
> of any kind. You are responsible for your own setup. Back up and
> test first, especially anything involving electrical loads or
> automations that control heat, water, or animals. The authors are
> not liable for damage, data loss, downtime, or injury resulting
> from use of this material, and no support is guaranteed. Read
> `NOTICE` before connecting real devices.

## The idea

You may not need a special power meter to learn that a coop breaker
tripped. If two network devices are powered by the coop circuit, their
disappearance from the network is the signal.

Watch both devices with an uptime monitor such as Uptime Kuma. If both
stop answering while the house network stays up, coop power is the
likely problem.

## What you need

- Two Wi-Fi devices powered by the coop circuit, such as smart plugs
  or sensors
- Stable local addresses for both devices, ideally reserved in your
  router
- An uptime monitor that can ping and send a notification
- Optional: a third coop-powered device with a lightweight status page

## Example settings

`monitor-settings.example.json` contains the pattern:

- Check every 60 seconds
- Retry every 60 seconds
- Alert after 2 retries
- Send 3 pings per check, so one dropped packet does not cry wolf

That gives an alert in roughly 2 to 3 minutes. For heat and water
protection, that delay is usually fast enough, and it avoids false
alarms from brief Wi-Fi hiccups.

## How to read the alerts

| What you see | Likely meaning |
| --- | --- |
| Both coop monitors down, house network up | Coop breaker tripped or coop power lost |
| Only one coop monitor down | That device died or fell off Wi-Fi |
| Coop monitors and house network all down | Router or whole-house outage |
| Coop monitors down, third witness still answers | Wi-Fi weirdness, not power loss |

## Important limits

- A ping monitor cannot tell you why power was lost.
- If the router or internet connection is down, a cloud notification
  may not get out. Consider a separate outside watchdog for whole-house
  outages.
- Some battery-saving sensors answer ping poorly even when healthy.
  Prefer devices that answer ping cleanly, or use a lightweight HTTP
  status check for that witness.
- This is an alarm, not protection. Keep independent safeguards for
  animals, heat, and water.

## Test it

After setup, test during the day while you are present. Confirm both
monitors report up, then use your monitor's test notification. If you
simulate a power loss, do it in a controlled way that does not leave
animals without heat or water.

## Questions

Questions are welcome at [code@stormrig.net](mailto:code@stormrig.net?subject=Coop%20Power-Loss%20Ping%20Monitor%20Question%20-%20%5Btopic%5D&body=Version%3A%0ASetup%20%28operating%20system%20and%20services%29%3A%0AQuestion%3A%0A%0APlease%20do%20not%20include%20passwords%2C%20tokens%2C%20or%20private%20network%20details.).
Messages are reviewed as time allows; support is not guaranteed.
Please do not send passwords, tokens, or private network details.
