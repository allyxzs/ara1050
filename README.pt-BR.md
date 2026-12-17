# ARA 1050 — Monitor de Resíduos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Veja para onde vai cada quilo — reciclagem, aterro ou alerta.

## O que faz

Acompanha o fluxo de resíduos por tipo (kg, kg reciclados, kg para aterro), calcula taxas de reciclagem e aterro por tipo e no total e levanta alertas quando um fluxo recicla menos de 50% ou manda mais da metade para o aterro. O herói é o fluxo por tipo na central de triagem.

![print](assets/print.png)

![chart](assets/grafico.svg)

## Demo determinística

```text
total 2600 kg · recycled 1740 kg (66.9%) · landfill 680 kg (26.2%)
alert: mixed recycles only 18.0% and sends 76.0% to landfill
```

## Como rodar

```sh
./bin/ara1050 demo
./bin/ara1050 monitorar exemplo/entrada.json
./bin/ara1050 grafico assets/grafico.svg
./bin/ara1050 serve   # http://127.0.0.1:10500
./bin/ara1050 --version
```

A interface web é completa em inglês, português e espanhol (seletor EN/PT/ES, preferência salva em localStorage, inglês padrão).

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1050","porta":10500}`
- `GET /api/demo`
- `POST /api/monitor` with the JSON shape of `exemplo/entrada.json`

## Testes

```sh
make check
```

Verificação em pasta limpa: copie a pasta para outro lugar e rode `make check` (testes, diff do gráfico, demo e comando principal no exemplo). Tests also cover the three UI languages (same i18n keys in EN/PT/ES, selector, saved preference) and the three linked READMEs.

## Privacidade

Local e privado: escuta só em `127.0.0.1`, sem rede externa, sem CDN, sem telemetria, só biblioteca padrão, zero dependências. Os dados da demo são fictícios e fixos.

## Limites honestos

Os indicadores vêm só dos números digitados; pesagem, classificação e regras de destino variam por município e contratada. Não substitui relatórios oficiais de resíduos nem licenciamento ambiental.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
