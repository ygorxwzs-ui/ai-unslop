<div align="center">

<img src="assets/banner-en.png" alt="AI Unslop — Less AI noise. More actual product. By Ygor Barbosa" width="100%">

**English** | [Português (Brasil)](README.pt-br.md) | [Español](README.es.md)

[![GitHub stars](https://img.shields.io/github/stars/ygorxwzs-ui/ai-unslop?style=flat&color=f59e0b)](https://github.com/ygorxwzs-ui/ai-unslop/stargazers)
[![tests](https://github.com/ygorxwzs-ui/ai-unslop/actions/workflows/test.yml/badge.svg)](https://github.com/ygorxwzs-ui/ai-unslop/actions/workflows/test.yml)
![License MIT](https://img.shields.io/badge/license-MIT-a21336?style=flat)
![Agent Skills](https://img.shields.io/badge/Agent%20Skills-open%20standard-111111?style=flat)

</div>

---

## See it work (30 seconds)

One skill folder for every agent — Claude Code, Codex, OpenCode, Hermes, Cursor, Copilot, Cline, Windsurf, Gemini CLI, Amp, Goose. It audits generic AI-looking interfaces and fixes the noise **without replacing your brand or one template with another**.

The bundled scanner (stdlib only) flags common slop signals mapped to principle IDs:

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

Try it yourself: `python scripts/audit.py examples/bad-ui` — then read each signal against the real interface before changing anything. Signals are prompts to look, not verdicts.

## Quick start

**1. Install (one command, Node.js 22.20+):**

```sh
npx skills add ygorxwzs-ui/ai-unslop
```

Global in OpenCode, no prompts: `npx skills add ygorxwzs-ui/ai-unslop --skill ai-unslop --agent opencode -g -y`
No npm package, API key or MCP server needed. `-g` = available across projects.

<details>
<summary><strong>Other agents &amp; manual install (paths per harness)</strong></summary>

Copy/symlink this folder to your agent's skills directory:

| Agent / harness | Global install | Project install |
| --- | --- | --- |
| [Claude Code](https://docs.anthropic.com/en/docs/claude-code/skills) | `~/.claude/skills/ai-unslop/` | `.claude/skills/ai-unslop/` |
| [Codex](https://developers.openai.com/codex/skills) | `~/.agents/skills/ai-unslop/` (also `~/.codex/skills/`) | `.agents/skills/ai-unslop/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.config/opencode/skills/ai-unslop/` | `.opencode/skills/ai-unslop/` |
| [Hermes Agent](https://hermesagent.com/docs/user-guide/features/skills) | `~/.hermes/skills/ai-unslop/` (or add `~/.agents/skills` as `external_dirs`) | `.hermes/skills/ai-unslop/` · `.agents/skills/ai-unslop/` |
| [Cursor](https://docs.cursor.com/context/skills) | `~/.cursor/skills/ai-unslop/` or `~/.agents/skills/ai-unslop/` | `.cursor/skills/ai-unslop/` · `.agents/skills/ai-unslop/` |
| [GitHub Copilot](https://code.visualstudio.com/docs/agent-customization/agent-skills) (VS Code / CLI / app) | `~/.copilot/skills/ai-unslop/` or `~/.agents/skills/ai-unslop/` | `.github/skills/ai-unslop/` |
| [Cline](https://docs.cline.bot/customization/skills) | `~/.cline/skills/ai-unslop/` | `.cline/skills/ai-unslop/` (also read from `.claude/skills/`) |
| [Windsurf](https://docs.windsurf.com/windsurf/cascade/skills) | `~/.codeium/windsurf/skills/ai-unslop/` | `.windsurf/skills/ai-unslop/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills/ai-unslop/` or `~/.agents/skills/ai-unslop/` | `.gemini/skills/ai-unslop/` · `.agents/skills/ai-unslop/` |
| **Amp, Goose, Pi, Zed & 40+ via Skills CLI** | `~/.agents/skills/ai-unslop/` | `.agents/skills/ai-unslop/` |

The Skills CLI can also target a specific agent:
`npx skills add ygorxwzs-ui/ai-unslop --skill ai-unslop --agent claude-code -g -y`
(replace `claude-code` with `codex`, `opencode`, `hermes-agent`, `cursor`, `github-copilot`, `cline`, `gemini-cli`, `goose`, …).
When in doubt, `~/.agents/skills/` is the shared denominator most clients read. In OpenCode, mention `@ai-unslop` or run `/reload` if it is not listed yet.

</details>

**2. Give it a target:**

```text
Use @ai-unslop to audit /pricing. Do not change files.
Report only observed issues and how to verify each correction.
```

```text
Apply @ai-unslop to ProductHero. Preserve the brand and reuse existing
tokens. Implement and test only necessary corrections; do not invent
screenshots or metrics.
```

## What it does

| Instead of | Aim for |
| --- | --- |
| Empty badges, decorative mockups, competing cards | Specific copy, the actual product visible, intentional hierarchy |
| Boxes inside boxes, oversized CTAs, tall empty sections | Purposeful boundaries, natural proportions, spacing-led groups |
| Floating labels, random fonts/icons/spacing | Shared alignment anchors, consistent existing tokens and components |
| Silent clicks, endless skeletons | Honest loading, success, and recovery states |

**Not a rebrand. Not a UI framework. Not an automatic class remover.**

## The 19 principles (summary)

**19 practical rules. No universal aesthetic.** Full guidance, exceptions, and acceptance criteria: [references/principles.md](references/principles.md).

| Focus | Principles |
| --- | --- |
| Remove noise | Delete filler badges; drop redundant labels; remove arbitrary italics; use monospace only where needed. |
| Show what matters | Show the actual product; enlarge the main feature; make headlines specific; emphasize the primary CTA. |
| Build coherence | Use a design system; group with spacing; use an accent color intentionally; keep icons consistent. |
| Refine the details | Remove purposeless embellishments; harmonize inner and outer radii; improve text contrast; wrap headlines properly; align optically. |
| Respond to the user | Add loading states; animate useful feedback. |

## How it works

```text
Understand -> Inspect -> Observe -> Triage -> Refine -> Verify
```

- **Before editing:** identify the task, preserve the brand, and inspect existing tokens and consumers.
- **During the work:** prioritize task blockers and accessibility; make the smallest complete correction.
- **Before delivery:** check the same states and viewports, report actual evidence, and name anything unverified.

> Useful content and accessibility are never expendable decoration. Keep meaningful labels, real status indicators, and intentional brand choices.

## Documentation

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Triggers, boundaries, workflow, and the 19 principles. |
| [references/principles.md](references/principles.md) | Observation, implementation, acceptance, and exceptions for every principle. |
| [references/implementation.md](references/implementation.md) | Adaptable semantic, CSS, and state recipes. |
| [references/verification.md](references/verification.md) | Delivery checklist and agent evaluation scenarios. |
| [references/sources.md](references/sources.md) | Research references and standards/heuristics distinction. |
| [references/slop-signals.md](references/slop-signals.md) | Public-feedback catalogue: signal × when it is not slop × smallest correction. |
| [scripts/audit.py](scripts/audit.py) | Stdlib-only static scanner for slop signals (mapped to principle IDs). |
| [examples/bad-ui](examples/bad-ui) | Runnable bad example — `python scripts/audit.py examples/bad-ui`. |
| [tests/test_audit.py](tests/test_audit.py) | Unit tests for the scanner (`python -m unittest discover tests`). |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to contribute (human-readable, step by step). |

## Roadmap

These are proposals, not shipped features or completed evaluations:

- [ ] **Real before/after case studies:** approved screenshots, identical viewports, concrete changes, and an explanation of what was intentionally preserved.
- [ ] **Explicit priority rubric:** distinguish task/accessibility blockers, comprehension problems, and cosmetic inconsistencies without pretending to calculate an objective "beauty score".
- [ ] **Complete state coverage:** expand guidance for empty, partial-data, offline, permission-denied, and destructive-action states beyond the existing loading/success/error guidance.
- [ ] **Repeatable visual regression fixtures:** a small authorized example interface, fixed data/viewports, keyboard checks, and reduced-motion comparisons using the project's existing test tools.
- [ ] **Agent behavior evaluations:** run the documented scenarios across supported clients/models and publish actual results, including failures and tool limitations.

Prioritize evidence and repeatability over more aesthetic rules. Keep framework-specific recipes optional and avoid adding runtime dependencies to the skill.

## Maintenance

Keep the entry point concise and detailed guidance in references. Before publication, verify local links, frontmatter, and ID coverage; then run behavioral scenarios from [verification.md](references/verification.md) in the target environment. File integrity is not model-behavior evaluation.

<details>
<summary><strong>Version history</strong></summary>

- **1.1.1 - 2026-12-20:** research-backed `references/slop-signals.md` (public feedback) + sources S14–S19; scanner gains gradient-text, Tailwind gradient classes, buzzword/vanity-stat, eyebrow-numbering and decorative-motion signals (with tests).
- **1.1.0 - 2026-12-20:** static auditor script (`scripts/audit.py`) with unit tests; multi-agent install instructions (Claude Code, Codex, OpenCode, Hermes, Cursor, Copilot…); `agents/openai.yaml` UI metadata; MIT license; quick-scan step and bilingual example prompts in SKILL.md; banners and READMEs in EN/PT-BR/ES.
- **1.0.2 - 2026-11-10:** added overboxing, information-density, structural/image-alignment, and text-selection guidance; proportional CTA checks; screenshot-annotation safeguards; and eleven behavioral evaluation scenarios.
- **1.0.1 - 2026-11-09:** translated every document, prompt, comment, and UI example into English; clarified usefulness/accessibility as joint release conditions; corrected source attribution for numeric typography and CTA guidance; added a proposed improvement roadmap.
- **1.0.0 - 2026-11-09:** created 19 revised principles, audit/implementation instructions, recipes, acceptance criteria, references, and evaluation scenarios.

</details>

---

**Found it useful?** [Give AI-Unslop a star](https://github.com/ygorxwzs-ui/ai-unslop/stargazers) or [share a concrete improvement](https://github.com/ygorxwzs-ui/ai-unslop/issues).
