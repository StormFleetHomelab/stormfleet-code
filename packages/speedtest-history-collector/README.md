# Speed-Test History Collector

> **Disclaimer:** This material is provided as-is, with no warranty
> of any kind. You are responsible for your own setup. Back up and
> test first, especially anything involving electrical loads or
> automations that control heat, water, or animals. The authors are
> not liable for damage, data loss, downtime, or injury resulting
> from use of this material, and no support is guaranteed. Read
> `NOTICE` before connecting real devices.

Runs an internet speed test, appends one small JSON record, and keeps
only the newest entries. A dashboard can read the history file and
show the trend instead of one isolated result.

## What you need

- Python 3.9 or newer
- A command-line speed-test program that can output JSON in the
  Ookla Speedtest CLI shape (`download.bandwidth`,
  `upload.bandwidth`, and `ping.latency`)
- A scheduler such as cron, if you want it to run automatically

Install the speed-test program yourself and review its own license
and terms before accepting them. This package does not bundle it.

## Try it

```bash
cp config.example.env config.env
# Edit config.env for your paths, then load it in your shell/scheduler.
python3 run_speedtest.py
cat history.json
```

## Example schedule

Every six hours, at minute 17:

```cron
17 */6 * * * cd /path/to/speedtest-history-collector && SPEEDTEST_HISTORY=/path/to/history.json /usr/bin/python3 run_speedtest.py >> speedtest.log 2>&1
```

## Settings

- `SPEEDTEST_HISTORY`: history JSON path (default `history.json`)
- `SPEEDTEST_KEEP`: number of records to keep (default `60`)
- `SPEEDTEST_CMD`: command to run, if yours differs

The history file is replaced atomically, so a dashboard reading it
should not see a half-written file.

## Questions

Questions are welcome at [code@stormrig.net](mailto:code@stormrig.net?subject=Speed-Test%20History%20Collector%20Question%20-%20%5Btopic%5D&body=Version%3A%0ASetup%20%28operating%20system%20and%20services%29%3A%0AQuestion%3A%0A%0APlease%20do%20not%20include%20passwords%2C%20tokens%2C%20or%20private%20network%20details.).
Messages are reviewed as time allows; support is not guaranteed.
Please do not send passwords, tokens, or private network details.
