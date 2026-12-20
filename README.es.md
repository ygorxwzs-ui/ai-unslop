<div align="center">

<img src="assets/banner-es.png" alt="AI Unslop — Menos ruido de IA. Más producto real. Por Ygor Barbosa" width="100%">

[English](README.md) | [Português (Brasil)](README.pt-br.md) | **Español**

[![GitHub stars](https://img.shields.io/github/stars/ygorxwzs-ui/ai-unslop?style=flat&color=f59e0b)](https://github.com/ygorxwzs-ui/ai-unslop/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/ygorxwzs-ui/ai-unslop?style=flat&color=6366f1)](https://github.com/ygorxwzs-ui/ai-unslop/forks)
[![Last commit](https://img.shields.io/github/last-commit/ygorxwzs-ui/ai-unslop?style=flat&color=10b981)](https://github.com/ygorxwzs-ui/ai-unslop/commits/main/)
[![Open issues](https://img.shields.io/github/issues/ygorxwzs-ui/ai-unslop?style=flat&color=0ea5e9)](https://github.com/ygorxwzs-ui/ai-unslop/issues)
[![tests](https://github.com/ygorxwzs-ui/ai-unslop/actions/workflows/test.yml/badge.svg)](https://github.com/ygorxwzs-ui/ai-unslop/actions/workflows/test.yml)
![License MIT](https://img.shields.io/badge/license-MIT-a21336?style=flat)
![Agent Skills](https://img.shields.io/badge/Agent%20Skills-open%20standard-111111?style=flat)

**Compatible con:** Claude Code · Codex · OpenCode · Hermes Agent · Cursor · GitHub Copilot · Cline · Windsurf · Gemini CLI · Amp · Goose — una carpeta `SKILL.md`, todos los harnesses. [Instalar en tu agente ↓](#inicio-rápido)

</div>

---

## Qué hace

AI-Unslop ayuda a los agentes de código a auditar y refinar interfaces con aspecto genérico de IA, sin reemplazar una plantilla por otra. Prioriza la claridad del producto, la accesibilidad y el sistema de diseño que ya tienes.

| En vez de | Busca |
| --- | --- |
| Insignias vacías y promesas vagas | Copy específico e información verificable |
| Mockups decorativos que ocultan la función | Una vista clara del producto real |
| Cada tarjeta y botón compitiendo | Jerarquía intencional y acción principal clara |
| Cajas dentro de cajas y CTA enormes | Límites con propósito, proporciones naturales y grupos por espaciado |
| Secciones enormes con casi nada que decir | Espaciado proporcional al contenido e información útil y verificada |
| Etiquetas y enlaces flotando sin alineación | Anclas de columna compartidas, grupos coherentes y espaciado consistente |
| Fuentes, iconos y espaciados aleatorios | Tokens y componentes existentes y consistentes |
| Clics silenciosos y skeletons eternos | Estados honestos de carga, éxito y recuperación |

**No es un rebranding. No es un framework de UI. No es un eliminador automático de clases.**

## Inicio rápido

### 1. Instala la skill

Con la [Skills CLI](https://github.com/vercel-labs/skills) (Node.js 22.20+):

```sh
npx skills add ygorxwzs-ui/ai-unslop
```

Global en OpenCode, sin prompts interactivos:

```sh
npx skills add ygorxwzs-ui/ai-unslop --skill ai-unslop --agent opencode -g -y
```

Para inspeccionar sin instalar: `npx skills add ygorxwzs-ui/ai-unslop --list`

Sin paquete npm, sin clave de API, sin servidor MCP. El CLI descarga la skill desde este repositorio. El alcance por defecto es el proyecto actual; `-g` la deja disponible en todos los proyectos.

Instalación manual — coloca la carpeta completa en el directorio de skills de tu agente:

| Agente / harness | Global (copia/enlaza esta carpeta a) | Por proyecto |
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

El Skills CLI también puede apuntar a un agente concreto, ej.:
`npx skills add ygorxwzs-ui/ai-unslop --skill ai-unslop --agent claude-code -g -y`
(sustituye `claude-code` por `codex`, `opencode`, `hermes-agent`, `cursor`, `github-copilot`, `cline`, `gemini-cli`, `goose`, …).

En OpenCode, menciona `@ai-unslop` o pide cargar `ai-unslop`. Si no aparece, usa `/reload`.

### 2. (Opcional) Ejecuta primero el scanner estático

Un script solo con la biblioteca estándar marca patrones habituales de “slop” (degradados morados, glassmorphism, emoji como icono, `!important`, estilos inline…) mapeados a los ID de los principios:

```sh
python scripts/audit.py src/styles.css src/components/Hero.tsx
python scripts/audit.py src --json   # para automatización
```

```console
$ python scripts/audit.py src/styles.css
src/styles.css:42 [warn] (#11) Gradiente roxo/azul: cor é identidade ou template? (preserve se for da marca)
src/styles.css:87 [warn] (#13) Glassmorphism (backdrop blur): comunica estado/identidade ou só decora?
src/styles.css:120 [warn] (#05) !important: sinal de tokens competindo — resolva na fonte (05)

3 sinal(is). Confira cada um contra a marca e o contexto antes de mexer — sinal não é veredito.
```

Las señales son invitaciones a mirar, no veredictos — confirma cada una en la interfaz real.

### 3. Dale un objetivo

**Auditar sin editar**

```text
Usa @ai-unslop para auditar /pricing. No cambies archivos.
Reporta solo problemas observados y cómo verificar cada corrección.
```

**Refinar un componente existente**

```text
Aplica @ai-unslop a ProductHero. Preserva la marca y reutiliza tokens
existentes. Implementa y prueba solo las correcciones necesarias; no
inventes capturas ni métricas.
```

**Revisar una captura con honestidad**

```text
Revisa esta captura con @ai-unslop. Distingue observaciones visuales de
comportamiento y accesibilidad que una imagen no puede probar.
```

## Los principios

**19 reglas prácticas. Ninguna estética universal.** Cada regla incluye implementación, excepciones y criterios de aceptación en la [referencia completa](references/principles.md).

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
| [scripts/audit.py](scripts/audit.py) | Scanner estático (solo stdlib) de señales de slop, mapeadas a los principios. |
| [tests/test_audit.py](tests/test_audit.py) | Tests del scanner (`python -m unittest discover tests`). |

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

- **1.1.0 - 2026-12-20:** auditor estático (`scripts/audit.py`) con tests; instalación multi-agente (Claude Code, Codex, OpenCode, Hermes, Cursor, Copilot…); metadatos `agents/openai.yaml`; licencia MIT; paso de quick scan y prompts de ejemplo bilingües en SKILL.md; banners y README en EN/PT-BR/ES.
- **1.0.2 - 2026-11-10:** guía sobre overboxing, densidad de información, alineación estructural/imagen y selección de texto; comprobaciones proporcionales de CTA; salvaguardas para anotar capturas; once escenarios de evaluación.
- **1.0.1 - 2026-11-09:** traducción completa al inglés; utilidad/accesibilidad como condiciones conjuntas de release; corrección de atribución de fuentes; roadmap propuesto.
- **1.0.0 - 2026-11-09:** creación de los 19 principios revisados, instrucciones de auditoría/implementación, recetas, criterios de aceptación, referencias y escenarios de evaluación.

</details>

---

**¿Te resultó útil?** [Dale una estrella a AI-Unslop](https://github.com/ygorxwzs-ui/ai-unslop/stargazers) o [comparte una mejora concreta](https://github.com/ygorxwzs-ui/ai-unslop/issues).
