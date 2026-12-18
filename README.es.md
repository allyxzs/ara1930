<p align="center"><img src="assets/demo.gif" alt="ARA 1930 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1930 logo" width="120"></p>

# ARA 1930 — Cuaderno de Decoración de Pasteles

**Capas, rellenos y técnicas de decoración pesados antes del horno — un cuaderno solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1930/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1930 dimensiona un pastel en capas desde el diámetro del molde y la altura de las capas: masa por capa, relleno entre capas, cobertura para la superficie exterior, porciones por área de la rebanada y un cronograma de decoración según las técnicas elegidas (manga, drip, fondant, flores frescas, stencil, glaseado espejo).

- Interfaz oscura premium única: corte de pastel en capas con drip
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo sin conexión determinista, gráfico SVG del propio código
- Gramos de masa, relleno y cobertura por geometría del molde
- Catálogo de técnicas con dificultad y minutos

## Interfaz

![ARA 1930](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1930 demo
./bin/ara1930 cake exemplo/bolo.json
./bin/ara1930 grafico assets/grafico.svg
./bin/ara1930 serve   # http://127.0.0.1:19300
make check
```

## Demo determinista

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

## Ejemplo de entrada

[`exemplo/bolo.json`](exemplo/bolo.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1930","porta":19300}` — comprobación de salud |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/cake` | análisis principal (cuerpo JSON) |

## Pruebas

```bash
make check
```

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:19300`, sin red externa, sin CDN, sin telemetría. Tus datos nunca salen de tu máquina.

## Límites honestos

Límites honestos: los pesos son estimaciones de planificación por geometría y densidades típicas; tu receta, molde y horno deciden el resultado real. Las flores frescas y decoraciones deben ser seguras para alimentos: ante la duda, pregunta a un pastelero profesional.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
