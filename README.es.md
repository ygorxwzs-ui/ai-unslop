<div align="center">

<img src="assets/banner-es.png" alt="AI Unslop — Menos ruido de IA. Más producto real. Por Ygor Barbosa" width="100%">

[English](README.md) | [Português (Brasil)](README.pt-br.md) | **Español**

[![GitHub stars](https://img.shields.io/github/stars/ygorxwzs-ui/ai-unslop?style=flat&color=f59e0b)](https://github.com/ygorxwzs-ui/ai-unslop/stargazers)
[![tests](https://github.com/ygorxwzs-ui/ai-unslop/actions/workflows/test.yml/badge.svg)](https://github.com/ygorxwzs-ui/ai-unslop/actions/workflows/test.yml)
![License MIT](https://img.shields.io/badge/license-MIT-a21336?style=flat)
![Agent Skills](https://img.shields.io/badge/Agent%20Skills-open%20standard-111111?style=flat)

</div>

---

## Vélo funcionando (30 segundos)

Una carpeta de skill para todos los agentes — Claude Code, Codex, OpenCode, Hermes, Cursor, Copilot, Cline, Windsurf, Gemini CLI, Amp, Goose. Audita interfaces genéricas de IA y corrige el ruido **sin reemplazar tu marca ni una plantilla por otra**.

El scanner incluido (solo biblioteca estándar) marca patrones de slop mapeados a los ID de los principios:

```console
$ python scripts/audit.py examples/bad-ui
examples/bad-ui/index.html:6 [warn] (#12) Emoji presente: se for ícone de UI, troque por ícone consistente da família (12)
examples/bad-ui/styles.css:3 [warn] (#11) Gradiente roxo/azul: cor é identidade ou template? (preserve se for da marca)
examples/bad-ui/styles.css:9 [warn] (#13) Glassmorphism (backdrop blur): comunica estado/identidade ou só decora?
examples/bad-ui/styles.css:13 [info] (#05) Fonte genérica como única definição: existe token/tipografia do produto? (05)
examples/bad-ui/styles.css:10 [info] (#14) Radius pill/full: harmonia com o raio interno do contêiner? (14)
examples/bad-ui/styles.css:13 [warn] (#05) !important: sinal de tokens competindo — resolva na fonte (05)

6 sinal(is). Confira cada um contra a marca e o contexto antes de mexer — sinal não é veredito.
```

Pruébalo: `python scripts/audit.py examples/bad-ui` — las señales son invitaciones a mirar, no veredictos.

## Inicio rápido

**1. Instala (un comando, Node.js 22.20+):**

```sh
npx skills add ygorxwzs-ui/ai-unslop
```

Global en OpenCode, sin prompts: `npx skills add ygorxwzs-ui/ai-unslop --skill ai-unslop --agent opencode -g -y`
Sin paquete npm, clave de API ni servidor MCP. `-g` = disponible en todos los proyectos.

<details>
<summary><strong>Otros agentes &amp; instalación manual (rutas por harness)</strong></summary>

Copia/enlaza esta carpeta al directorio de skills de tu agente:

| Agente / harness | Global | Por proyecto |
| --- | --- | --- |
| [Claude Code](https://docs.anthropic.com/en/docs/claude-code/skills) | `~/.claude/skills/ai-unslop/` | `.claude/skills/ai-unslop/` |
| [Codex](https://developers.openai.com/codex/skills) | `~/.agents/skills/ai-unslop/` (también `~/.codex/skills/`) | `.agents/skills/ai-unslop/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.config/opencode/skills/ai-unslop/` | `.opencode/skills/ai-unslop/` |
| [Hermes Agent](https://hermesagent.com/docs/user-guide/features/skills) | `~/.hermes/skills/ai-unslop/` (o añade `~/.agents/skills` en `external_dirs`) | `.hermes/skills/ai-unslop/` · `.agents/skills/ai-unslop/` |
| [Cursor](https://docs.cursor.com/context/skills) | `~/.cursor/skills/ai-unslop/` o `~/.agents/skills/ai-unslop/` | `.cursor/skills/ai-unslop/` · `.agents/skills/ai-unslop/` |
| [GitHub Copilot](https://code.visualstudio.com/docs/agent-customization/agent-skills) (VS Code / CLI / app) | `~/.copilot/skills/ai-unslop/` o `~/.agents/skills/ai-unslop/` | `.github/skills/ai-unslop/` |
| [Cline](https://docs.cline.bot/customization/skills) | `~/.cline/skills/ai-unslop/` | `.cline/skills/ai-unslop/` (también lee `.claude/skills/`) |
| [Windsurf](https://docs.windsurf.com/windsurf/cascade/skills) | `~/.codeium/windsurf/skills/ai-unslop/` | `.windsurf/skills/ai-unslop/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills/ai-unslop/` o `~/.agents/skills/ai-unslop/` | `.gemini/skills/ai-unslop/` · `.agents/skills/ai-unslop/` |
| **Amp, Goose, Pi, Zed y 40+ vía Skills CLI** | `~/.agents/skills/ai-unslop/` | `.agents/skills/ai-unslop/` |

El Skills CLI también apunta a un agente concreto, ej.:
`npx skills add ygorxwzs-ui/ai-unslop --skill ai-unslop --agent claude-code -g -y`
(sustituye `claude-code` por `codex`, `opencode`, `hermes-agent`, `cursor`, `github-copilot`, `cline`, `gemini-cli`, `goose`, …).
Ante la duda, `~/.agents/skills/` es el denominador común que la mayoría de clientes lee. En OpenCode, menciona `@ai-unslop` o ejecuta `/reload` si no aparece.

</details>

**2. Dale un objetivo:**

```text
Usa @ai-unslop para auditar /pricing. No cambies archivos.
Reporta solo problemas observados y cómo verificar cada corrección.
```

```text
Aplica @ai-unslop a ProductHero. Preserva la marca y reutiliza tokens
existentes. Implementa y prueba solo las correcciones necesarias; no
inventes capturas ni métricas.
```

## Qué hace

| En vez de | Busca |
| --- | --- |
| Insignias vacías, mockups decorativos, tarjetas compitiendo | Copy específico, producto real visible, jerarquía intencional |
| Cajas dentro de cajas, CTA enormes, secciones vacías altas | Límites con propósito, proporciones naturales, grupos por espaciado |
| Etiquetas flotando, fuentes/iconos aleatorios | Anclas de alineación, tokens y componentes existentes consistentes |
| Clics silenciosos, skeletons eternos | Estados honestos de carga, éxito y recuperación |

**No es un rebranding. No es un framework de UI. No es un eliminador automático de clases.**

## Los 19 principios (resumen)

**19 reglas prácticas. Ninguna estética universal.** Guía completa, excepciones y criterios de aceptación: [references/principles.md](references/principles.md).

| Foco | Principios |
| --- | --- |
| Eliminar ruido | Borrar insignias de relleno; quitar etiquetas redundantes; quitar cursivas arbitrarias; monoespaciada solo donde hace falta. |
| Mostrar lo que importa | Mostrar el producto real; agrandar la función principal; titulares específicos; enfatizar el CTA primario. |
| Construir coherencia | Usar un sistema de diseño; agrupar con espaciado; color de acento intencional; iconos consistentes. |
| Refinar detalles | Quitar adornos sin propósito; armonizar radios internos/externos; mejorar contraste; ajustar titulares; alinear ópticamente. |
| Responder al usuario | Añadir estados de carga; animar feedback útil. |

## Cómo funciona

```text
Entender -> Inspeccionar -> Observar -> Triar -> Refinar -> Verificar
```

- **Antes de editar:** identificar la tarea, preservar la marca e inspeccionar tokens y consumidores existentes.
- **Durante:** priorizar bloqueadores de tarea y accesibilidad; hacer la corrección completa más pequeña.
- **Antes de entregar:** comprobar los mismos estados y viewports, reportar evidencia real y nombrar lo no verificado.

> El contenido útil y la accesibilidad nunca son decoración prescindible. Mantén etiquetas significativas, indicadores de estado reales y decisiones de marca intencionales.

## Documentación

| Archivo | Propósito |
| --- | --- |
| [SKILL.md](SKILL.md) | Disparadores, límites, flujo de trabajo y los 19 principios. |
| [references/principles.md](references/principles.md) | Observación, implementación, aceptación y excepciones de cada principio. |
| [references/implementation.md](references/implementation.md) | Recetas adaptables de semántica, CSS y estados. |
| [references/verification.md](references/verification.md) | Checklist de entrega y escenarios de evaluación. |
| [references/sources.md](references/sources.md) | Referencias de investigación y distinción normas/heurísticas. |
| [references/slop-signals.md](references/slop-signals.md) | Catálogo de feedback público: señal × cuándo no es slop × menor corrección. |
| [scripts/audit.py](scripts/audit.py) | Scanner estático (solo stdlib) de señales de slop, mapeadas a los principios. |
| [examples/bad-ui](examples/bad-ui) | Ejemplo malo ejecutable — `python scripts/audit.py examples/bad-ui`. |
| [tests/test_audit.py](tests/test_audit.py) | Tests del scanner (`python -m unittest discover tests`). |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Cómo contribuir (paso a paso humanizado). |

## Roadmap

Son propuestas, no funciones entregadas ni evaluaciones completadas:

- [ ] **Casos de estudio antes/después reales:** capturas aprobadas, viewports idénticos, cambios concretos y qué se preservó intencionalmente.
- [ ] **Rúbrica de prioridad explícita:** bloqueadores de tarea/accesibilidad, problemas de comprensión e inconsistencias cosméticas sin fingir un “score de belleza” objetivo.
- [ ] **Cobertura completa de estados:** vacío, datos parciales, sin conexión, permiso denegado y acciones destructivas más allá de la guía actual de carga/éxito/error.
- [ ] **Fixtures repetibles de regresión visual:** una interfaz de ejemplo autorizada, datos/viewports fijos, comprobaciones de teclado y movimiento reducido con las herramientas del proyecto.
- [ ] **Evaluaciones de comportamiento entre agentes:** ejecutar los escenarios documentados en clientes/modelos soportados y publicar resultados reales, incluidos fallos y limitaciones.

Prioriza evidencia y repetibilidad sobre más reglas estéticas.

## Mantenimiento

Mantén el punto de entrada conciso y el detalle en las referencias. Antes de publicar, verifica enlaces locales, frontmatter y cobertura de ID; luego ejecuta los escenarios de [verification.md](references/verification.md) en el entorno objetivo.

<details>
<summary><strong>Historial de versiones</strong></summary>

- **1.1.1 - 2026-12-20:** `references/slop-signals.md` basado en feedback público + fuentes S14–S19; el scanner gana señales de texto en degradado, clases de degradado Tailwind, buzzwords/stats, numeración decorativa y movimiento decorativo (con tests).
- **1.1.0 - 2026-12-20:** auditor estático (`scripts/audit.py`) con tests; instalación multi-agente (Claude Code, Codex, OpenCode, Hermes, Cursor, Copilot…); metadatos `agents/openai.yaml`; licencia MIT; paso de quick scan y prompts bilingües en SKILL.md; banners y README en EN/PT-BR/ES.
- **1.0.2 - 2026-11-10:** guía sobre overboxing, densidad de información, alineación estructural/imagen y selección de texto; comprobaciones proporcionales de CTA; salvaguardas para anotar capturas; once escenarios de evaluación.
- **1.0.1 - 2026-11-09:** traducción completa al inglés; utilidad/accesibilidad como condiciones conjuntas de release; corrección de atribución de fuentes; roadmap propuesto.
- **1.0.0 - 2026-11-09:** creación de los 19 principios revisados, instrucciones de auditoría/implementación, recetas, criterios de aceptación, referencias y escenarios de evaluación.

</details>

---

**¿Te resultó útil?** [Dale una estrella a AI-Unslop](https://github.com/ygorxwzs-ui/ai-unslop/stargazers) o [comparte una mejora concreta](https://github.com/ygorxwzs-ui/ai-unslop/issues).
