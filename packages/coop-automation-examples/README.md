# Coop Automation Examples

> **Disclaimer:** This material is provided as-is, with no warranty
> of any kind. You are responsible for your own setup. Back up and
> test first, especially anything involving electrical loads or
> automations that control heat, water, or animals. The authors are
> not liable for damage, data loss, downtime, or injury resulting
> from use of this material, and no support is guaranteed. Read
> `NOTICE` before connecting real devices.

Generic Home Assistant automation examples for a chicken coop:
temperature-based heat, water pump, brooder panel, and exhaust fan,
plus a simple light schedule.

## What you need

- Home Assistant
- A coop temperature sensor
- Switches or smart plugs rated for the actual loads they control
- Independent safeguards for animals, heat, and water

## Before you use these

1. Back up Home Assistant.
2. Replace every entity id in `automations.yaml` with your own.
3. Treat every temperature as an example value. Choose setpoints for
   your animals, coop, climate, and equipment.
4. Check plug, relay, cord, and circuit ratings yourself. Heaters are
   heavy loads.
5. Test while present. Watch the first on and off cycles.
6. Keep a manual override and an independent safeguard. Hobby
   automation must not be the only protection.

## Display-only outlet rule

If one outlet powers a water-heater controller or anything that must
never be switched off, do not put it in these automations. In a
dashboard, mark it display-only and have the server reject toggle
requests for it. A disabled button alone is not enough.

## Files

- `automations.yaml`: example automations with generic entity ids
- `entity-map.example.json`: a checklist of entities to replace
- `NOTICE`: full disclaimer
- `LICENSE`: MIT license draft

## Questions

Questions are welcome at [code@stormrig.net](mailto:code@stormrig.net?subject=Coop%20Automation%20Examples%20Question%20-%20%5Btopic%5D&body=Version%3A%0ASetup%20%28operating%20system%20and%20services%29%3A%0AQuestion%3A%0A%0APlease%20do%20not%20include%20passwords%2C%20tokens%2C%20or%20private%20network%20details.).
Messages are reviewed as time allows; support is not guaranteed.
Please do not send passwords, tokens, or private network details.
