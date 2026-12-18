<p align="center"><img src="assets/demo.gif" alt="ARA 1930 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1930 logo" width="120"></p>

# ARA 1930 — Caderno de Confeitaria de Bolos

**Camadas, recheios e técnicas de decoração pesados antes do forno — um caderno só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1930/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1930 dimensiona um bolo em camadas a partir do diâmetro da forma e da altura das camadas: massa por camada, recheio entre camadas, cobertura para a superfície externa, porções pela área da fatia e um cronograma de decoração das técnicas escolhidas (bico, drip, pasta americana, flores frescas, stencil, glacê espelhado).

- Interface escura premium única: corte de bolo em camadas com drip
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código
- Gramas de massa, recheio e cobertura pela geometria da forma
- Catálogo de técnicas com dificuldade e minutos

## Interface

![ARA 1930](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1930 demo
./bin/ara1930 cake exemplo/bolo.json
./bin/ara1930 grafico assets/grafico.svg
./bin/ara1930 serve   # http://127.0.0.1:19300
make check
```

## Demo determinística

```text
ARA 1930 — Cake Decorating Notebook (demo, 2026-12-18)
4 layers · 20 cm pan · buttercream frosting · 11 servings · height 17.5 cm
Layer 1 · vanilla            779 g batter   filling: brigadeiro
Layer 2 · chocolate          779 g batter   filling: brigadeiro
Layer 3 · vanilla            779 g batter   filling: brigadeiro
Layer 4 · chocolate          779 g batter   filling: brigadeiro
Filling total                518 g          3 gaps
Frosting · buttercream       636 g          outside surface 1414 cm2
Technique · piping           35 min         difficulty 2/5 · borders and rosettes; chill the crumb coat first
Technique · drip             20 min         difficulty 2/5 · ganache at 32-34 C over a cold cake
schedule 130 min (decorating 55 min)
! Structure looks sound for a home celebration cake.
```

## Exemplo de entrada

[`exemplo/bolo.json`](exemplo/bolo.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1930","porta":19300}` — verificação de saúde |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/cake` | análise principal (corpo JSON) |

## Testes

```bash
make check
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:19300`, sem rede externa, sem CDN, sem telemetria. Seus dados nunca saem da sua máquina.

## Limites honestos

Limites honestos: os pesos são estimativas de planejamento por geometria e densidades típicas; sua receita, forma e forno decidem o resultado real. Flores frescas e decorações precisam ser seguras para alimentos — na dúvida, pergunte a um confeiteiro profissional.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
