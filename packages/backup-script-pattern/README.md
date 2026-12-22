# Backup Script Pattern

> **Disclaimer:** This material is provided as-is, with no warranty
> of any kind. You are responsible for your own setup. Back up and
> test first, especially anything involving electrical loads or
> automations that control heat, water, or animals. The authors are
> not liable for damage, data loss, downtime, or injury resulting
> from use of this material, and no support is guaranteed. Read
> `NOTICE` before connecting real devices.

A small, readable backup pattern: create a dated `.tar.gz`, write a
SHA-256 checksum beside it, and keep only the newest few archives.

## What you need

- Linux with Bash, `tar`, `find`, and `sha256sum`
- A source directory worth backing up
- A destination with enough free space, ideally on another device

## Try it safely

```bash
cp backup.env.example backup.env
# Edit backup.env. Start with a harmless test folder.
./backup-example.sh ./backup.env
```

Check the checksum:

```bash
cd /path/to/backup-directory
sha256sum -c my-homelab-YYYYMMDD-HHMMSS.tar.gz.sha256
```

## Restore test

A backup is only a hope until you have restored it. Extract one test
archive into an empty folder and confirm the files you care about are
really there:

```bash
mkdir restore-test
tar -xzf my-homelab-YYYYMMDD-HHMMSS.tar.gz -C restore-test
```

## Scheduling

Once a manual run and a restore test both work, schedule it with cron
or a systemd timer. Keep at least one copy somewhere other than the
machine being backed up.

## Questions

Questions are welcome at [code@stormrig.net](mailto:code@stormrig.net?subject=Backup%20Script%20Pattern%20Question%20-%20%5Btopic%5D&body=Version%3A%0ASetup%20%28operating%20system%20and%20services%29%3A%0AQuestion%3A%0A%0APlease%20do%20not%20include%20passwords%2C%20tokens%2C%20or%20private%20network%20details.).
Messages are reviewed as time allows; support is not guaranteed.
Please do not send passwords, tokens, or private network details.
