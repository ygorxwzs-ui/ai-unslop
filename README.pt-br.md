<div align="center">

<img src="assets/banner-ptbr.png" alt="AI Unslop — Menos ruído de IA. Mais produto de verdade. Por Ygor Barbosa" width="100%">

[English](README.md) | **Português (Brasil)** | [Español](README.es.md)

[![GitHub stars](https://img.shields.io/github/stars/ygorxwzs-ui/ai-unslop?style=flat&color=f59e0b)](https://github.com/ygorxwzs-ui/ai-unslop/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/ygorxwzs-ui/ai-unslop?style=flat&color=6366f1)](https://github.com/ygorxwzs-ui/ai-unslop/forks)
[![Last commit](https://img.shields.io/github/last-commit/ygorxwzs-ui/ai-unslop?style=flat&color=10b981)](https://github.com/ygorxwzs-ui/ai-unslop/commits/main/)
[![Open issues](https://img.shields.io/github/issues/ygorxwzs-ui/ai-unslop?style=flat&color=0ea5e9)](https://github.com/ygorxwzs-ui/ai-unslop/issues)
[![tests](https://github.com/ygorxwzs-ui/ai-unslop/actions/workflows/test.yml/badge.svg)](https://github.com/ygorxwzs-ui/ai-unslop/actions/workflows/test.yml)
![License MIT](https://img.shields.io/badge/license-MIT-a21336?style=flat)
![Agent Skills](https://img.shields.io/badge/Agent%20Skills-open%20standard-111111?style=flat)

**Funciona com:** Claude Code · Codex · OpenCode · Hermes Agent · Cursor · GitHub Copilot · Cline · Windsurf · Gemini CLI · Amp · Goose — uma pasta `SKILL.md`, todos os harnesses. [Instalar no seu agente ↓](#início-rápido)

</div>

---

## O que faz

O AI-Unslop ajuda agentes de código a auditar e refinar interfaces com cara de template de IA, sem trocar um template por outro. Prioriza clareza do produto, acessibilidade e o design system que você já tem.

| Em vez de | Busque |
| --- | --- |
| Badges vazios e promessas vagas | Copy específica e informação verificável |
| Mockups decorativos escondendo o recurso | Visão clara do produto real |
| Todo card e botão competindo | Hierarquia intencional e ação primária clara |
| Caixas dentro de caixas e CTAs enormes | Limites com propósito, proporções naturais, grupos por espaçamento |
| Seções altas com quase nada a dizer | Espaçamento proporcional ao conteúdo, informação útil e verificada |
| Rótulos e links flutuando sem alinhamento | Âncoras de coluna compartilhadas, grupos coerentes, espaçamento consistente |
| Fontes, ícones e espaçamentos aleatórios | Tokens e componentes existentes e consistentes |
| Cliques silenciosos e skeletons eternos | Estados honestos de carregamento, sucesso e recuperação |

**Não é rebrand. Não é framework de UI. Não é removedor automático de classes.**

## Início rápido

### 1. Instale a skill

Com a [Skills CLI](https://github.com/vercel-labs/skills) (Node.js 22.20+):

```sh
npx skills add ygorxwzs-ui/ai-unslop
```

Global no OpenCode, sem prompts interativos:

```sh
npx skills add ygorxwzs-ui/ai-unslop --skill ai-unslop --agent opencode -g -y
```

Para ver as skills disponíveis sem instalar: `npx skills add ygorxwzs-ui/ai-unslop --list`

Sem pacote npm, sem chave de API, sem servidor MCP. O CLI baixa a skill deste repositório. O escopo padrão é o projeto atual; `-g` deixa disponível em todos os projetos.

Instalação manual — coloque a pasta inteira no diretório de skills do seu agente:

| Agente / harness | Global (copie/vincule para) | Por projeto |
| --- | --- | --- |
| [Claude Code](https://docs.anthropic.com/en/docs/claude-code/skills) | `~/.claude/skills/ai-unslop/` | `.claude/skills/ai-unslop/` |
| [Codex](https://developers.openai.com/codex/skills) | `~/.agents/skills/ai-unslop/` (ou `~/.codex/skills/`) | `.agents/skills/ai-unslop/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.config/opencode/skills/ai-unslop/` | `.opencode/skills/ai-unslop/` |
| [Hermes Agent](https://hermesagent.com/docs/user-guide/features/skills) | `~/.hermes/skills/ai-unslop/` (ou adicione `~/.agents/skills` em `external_dirs`) | `.hermes/skills/ai-unslop/` · `.agents/skills/ai-unslop/` |
| [Cursor](https://docs.cursor.com/context/skills) | `~/.cursor/skills/ai-unslop/` ou `~/.agents/skills/ai-unslop/` | `.cursor/skills/ai-unslop/` · `.agents/skills/ai-unslop/` |
| [GitHub Copilot](https://code.visualstudio.com/docs/agent-customization/agent-skills) (VS Code / CLI / app) | `~/.copilot/skills/ai-unslop/` ou `~/.agents/skills/ai-unslop/` | `.github/skills/ai-unslop/` |
| [Cline](https://docs.cline.bot/customization/skills) | `~/.cline/skills/ai-unslop/` | `.cline/skills/ai-unslop/` (também lê de `.claude/skills/`) |
| [Windsurf](https://docs.windsurf.com/windsurf/cascade/skills) | `~/.codeium/windsurf/skills/ai-unslop/` | `.windsurf/skills/ai-unslop/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills/ai-unslop/` ou `~/.agents/skills/ai-unslop/` | `.gemini/skills/ai-unslop/` · `.agents/skills/ai-unslop/` |
| **Amp, Goose, Pi, Zed e 40+ via Skills CLI** | `~/.agents/skills/ai-unslop/` | `.agents/skills/ai-unslop/` |

O Skills CLI também mira um agente específico, ex.:
`npx skills add ygorxwzs-ui/ai-unslop --skill ai-unslop --agent claude-code -g -y`
(troque `claude-code` por `codex`, `opencode`, `hermes-agent`, `cursor`, `github-copilot`, `cline`, `gemini-cli`, `goose`, …).

No OpenCode, mencione `@ai-unslop` ou peça para carregar `ai-unslop`. Se não aparecer, use `/reload`.

### 2. (Opcional) Rode o scanner estático primeiro

Um script só com a biblioteca padrão sinaliza padrões comuns de “slop” (gradiente roxo, glassmorphism, emoji como ícone, `!important`, estilos inline…) mapeados aos IDs dos princípios:

```sh
python scripts/audit.py src/styles.css src/components/Hero.tsx
python scripts/audit.py src --json   # para automação
```

```console
$ python scripts/audit.py src/styles.css
src/styles.css:42 [warn] (#11) Gradiente roxo/azul: cor é identidade ou template? (preserve se for da marca)
src/styles.css:87 [warn] (#13) Glassmorphism (backdrop blur): comunica estado/identidade ou só decora?
src/styles.css:120 [warn] (#05) !important: sinal de tokens competindo — resolva na fonte (05)

3 sinal(is). Confira cada um contra a marca e o contexto antes de mexer — sinal não é veredito.
```

Sinais são convites para olhar, não vereditos — confirme cada um na interface real.

### 3. Dê um alvo

**Auditar sem editar**

```text
Use o @ai-unslop para auditar /pricing. Não altere arquivos.
Reporte só problemas observados e como verificar cada correção.
```

**Refinar um componente existente**

```text
Aplique o @ai-unslop em ProductHero. Preserve a marca e reutilize tokens
existentes. Implemente e teste só as correções necessárias; não invente
capturas de tela nem métricas.
```

**Revisar uma captura com honestidade**

```text
Revise esta captura com o @ai-unslop. Separe observações visuais de
comportamento e acessibilidade que uma imagem não consegue provar.
```

## Os princípios

**19 regras práticas. Nenhuma estética universal.** Cada regra tem implementação, exceções e critérios de aceite na [referência completa](references/principles.md).

| Foco | Princípios |
| --- | --- |
| Remover ruído | Apagar badges de enchimento; cortar rótulos redundantes; remover itálicos arbitrários; monospace só onde precisa. |
| Mostrar o que importa | Mostrar o produto real; ampliar o recurso principal; manchetes específicas; enfatizar o CTA primário. |
| Construir coerência | Usar um design system; agrupar com espaçamento; cor de destaque intencional; ícones consistentes. |
| Refinar detalhes | Remover enfeites sem propósito; harmonizar raios internos/externos; melhorar contraste; quebrar manchetes direito; alinhar opticamente. |
| Responder ao usuário | Adicionar estados de carregamento; animar feedback útil. |

## Como funciona

```text
Entender -> Inspecionar -> Observar -> Triar -> Refinar -> Verificar
```

- **Antes de editar:** identificar a tarefa, preservar a marca e inspecionar tokens e consumidores existentes.
- **Durante:** priorizar bloqueadores de tarefa e acessibilidade; fazer a menor correção completa.
- **Antes de entregar:** conferir os mesmos estados e viewports, reportar evidência real e nomear o que ficou não verificado.

> Conteúdo útil e acessibilidade nunca são decoração descartável. Mantenha rótulos significativos, indicadores de status reais e escolhas intencionais de marca.

## Documentação

| Arquivo | Propósito |
| --- | --- |
| [SKILL.md](SKILL.md) | Gatilhos, limites, workflow e os 19 princípios. |
| [references/principles.md](references/principles.md) | Observação, implementação, aceite e exceções de cada princípio. |
| [references/implementation.md](references/implementation.md) | Receitas adaptáveis de semântica, CSS e estados. |
| [references/verification.md](references/verification.md) | Checklist de entrega e cenários de avaliação. |
| [references/sources.md](references/sources.md) | Referências de pesquisa e distinção padrões/heurísticas. |
| [scripts/audit.py](scripts/audit.py) | Scanner estático (só stdlib) de sinais de slop, mapeados aos princípios. |
| [tests/test_audit.py](tests/test_audit.py) | Testes do scanner (`python -m unittest discover tests`). |

## Roadmap

São propostas, não recursos entregues nem avaliações concluídas:

- [ ] **Estudos de caso antes/depois reais:** capturas aprovadas, viewports idênticas, mudanças concretas e o que foi preservado de propósito.
- [ ] **Rubrica de prioridade explícita:** bloqueadores de tarefa/acessibilidade, problemas de compreensão e inconsistências cosméticas sem fingir um “score de beleza” objetivo.
- [ ] **Cobertura completa de estados:** vazio, dados parciais, offline, permissão negada e ações destrutivas além do atual carregamento/sucesso/erro.
- [ ] **Fixtures repetíveis de regressão visual:** interface de exemplo autorizada, dados/viewports fixos, checagens de teclado e movimento reduzido com as ferramentas do projeto.
- [ ] **Avaliações de comportamento entre agentes:** rodar os cenários documentados em clientes/modelos suportados e publicar resultados reais, incluindo falhas e limitações.

Priorize evidência e repetibilidade acima de mais regras estéticas.

## Manutenção

Mantenha o ponto de entrada conciso e o detalhe nas referências. Antes de publicar, verifique links locais, frontmatter e cobertura dos IDs; depois rode os cenários comportamentais de [verification.md](references/verification.md) no ambiente-alvo.

<details>
<summary><strong>Histórico de versões</strong></summary>

- **1.1.0 - 2026-12-20:** scanner estático (`scripts/audit.py`) com testes; instalação multi-agente (Claude Code, Codex, OpenCode, Hermes, Cursor, Copilot…); metadados `agents/openai.yaml`; licença MIT; passo de quick scan e prompts de exemplo bilíngues no SKILL.md; banners e READMEs em EN/PT-BR/ES.
- **1.0.2 - 2026-11-10:** orientações sobre overboxing, densidade de informação, alinhamento estrutural/imagético e seleção de texto; checagens proporcionais de CTA; salvaguardas para anotação de capturas; onze cenários comportamentais de avaliação.
- **1.0.1 - 2026-11-09:** tradução completa para inglês; clareza/utilidade e acessibilidade como condições conjuntas de release; correção de atribuição de fontes; roadmap proposto.
- **1.0.0 - 2026-11-09:** criação dos 19 princípios revisados, instruções de auditoria/implementação, receitas, critérios de aceite, referências e cenários de avaliação.

</details>

---

**Achou útil?** [Dê uma estrela no AI-Unslop](https://github.com/ygorxwzs-ui/ai-unslop/stargazers) ou [compartilhe uma melhoria concreta](https://github.com/ygorxwzs-ui/ai-unslop/issues).
