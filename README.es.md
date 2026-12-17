# ARA 1050 — Monitor de Residuos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Vea adónde va cada kilo: reciclaje, vertedero o alerta.

## Qué hace

Sigue el flujo de residuos por tipo (kg, kg reciclados, kg a vertedero), calcula tasas de reciclaje y vertedero por tipo y en total y levanta alertas cuando un flujo recicla menos del 50% o envía más de la mitad al vertedero. El héroe es el flujo por tipo en el centro de clasificación.

![print](assets/print.png)

![chart](assets/grafico.svg)

## Demo determinista

```text
total 2600 kg · recycled 1740 kg (66.9%) · landfill 680 kg (26.2%)
alert: mixed recycles only 18.0% and sends 76.0% to landfill
```

## Cómo ejecutar

```sh
./bin/ara1050 demo
./bin/ara1050 monitorar exemplo/entrada.json
./bin/ara1050 grafico assets/grafico.svg
./bin/ara1050 serve   # http://127.0.0.1:10500
./bin/ara1050 --version
```

La interfaz web es completa en inglés, portugués y español (selector EN/PT/ES, preferencia guardada en localStorage, inglés por defecto).

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1050","porta":10500}`
- `GET /api/demo`
- `POST /api/monitor` with the JSON shape of `exemplo/entrada.json`

## Pruebas

```sh
make check
```

Verificación en carpeta limpia: copie la carpeta a otro lugar y ejecute `make check` (pruebas, diff del gráfico, demo y comando principal en el ejemplo). Tests also cover the three UI languages (same i18n keys in EN/PT/ES, selector, saved preference) and the three linked READMEs.

## Privacidad

Local y privado: escucha solo en `127.0.0.1`, sin red externa, sin CDN, sin telemetría, solo biblioteca estándar, cero dependencias. Los datos de la demo son ficticios y fijos.

## Límites honestos

Los indicadores vienen solo de los números escritos; el pesaje, la clasificación y las reglas de destino varían por municipio y contratista. No sustituye los informes oficiales de residuos ni las licencias ambientales.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
