# ARA 1050 — Waste Monitor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> See where every kilo goes — recycling, landfill or alert.

## What it does

Tracks waste flow by type (kg, recycled kg, landfill kg), computes recycling and landfill rates per type and overall, and raises alerts when a stream recycles under 50% or sends over half to landfill. The hero is the flow by type in the triage center.

![print](assets/print.png)

![chart](assets/grafico.svg)

## Deterministic demo

```text
total 2600 kg · recycled 1740 kg (66.9%) · landfill 680 kg (26.2%)
alert: mixed recycles only 18.0% and sends 76.0% to landfill
```

## Run

```sh
./bin/ara1050 demo
./bin/ara1050 monitorar exemplo/entrada.json
./bin/ara1050 grafico assets/grafico.svg
./bin/ara1050 serve   # http://127.0.0.1:10500
./bin/ara1050 --version
```

The web interface is complete in English, Portuguese and Spanish (EN/PT/ES selector, preference saved in localStorage, English by default).

## Local API

- `GET /api/health` → `{"ok":true,"agente":"ara1050","porta":10500}`
- `GET /api/demo`
- `POST /api/monitor` with the JSON shape of `exemplo/entrada.json`

## Tests

```sh
make check
```

Clean-room check: copy the folder elsewhere and run `make check` (tests, chart diff, demo and the main command on the example). Tests also cover the three UI languages (same i18n keys in EN/PT/ES, selector, saved preference) and the three linked READMEs.

## Privacy

Local and private: binds only to `127.0.0.1`, no external network, no CDN, no telemetry, standard library only, zero dependencies. Demo data is fictional and fixed.

## Honest limits

Indicators come only from the numbers you enter; weighing, classification and destination rules vary by municipality and contractor. It does not replace official waste reporting or environmental licensing.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
