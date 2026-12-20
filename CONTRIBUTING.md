# Contributing to AI-Unslop

Thanks for helping make interfaces clearer. This guide is the short path — no bureaucracy.

## Before you start

- You need **Python 3.10+** (only for the scanner/tests) and **Node.js 22.20+** (only if you want to test the Skills CLI install). That's it — no API keys, no build step.

## Step by step

1. **Fork and clone**

   ```sh
   git clone https://github.com/<you>/ai-unslop.git
   cd ai-unslop
   ```

2. **Run the tests before changing anything** — they should pass on a clean checkout:

   ```sh
   python -m unittest discover tests
   ```

3. **Make your change.** Keep `SKILL.md` concise; put detail in `references/`. Preserve principle IDs (01–20) — they are referenced across documents.
4. **Run the tests again** and check nothing broke.
5. **Try the scanner on the bad example** (it should still flag the intentional slop):

   ```sh
   python scripts/audit.py examples/bad-ui
   ```

6. **Open a pull request** describing: what you observed, what you changed, and how you verified it. Screenshots are welcome when they show a real before/after (same viewport, no invented metrics).

## Good first contributions

- A documented before/after case study (see the Roadmap in the README).
- A new signal in `scripts/audit.py` **with a test** in `tests/test_audit.py`.
- A translation improvement in `README.pt-br.md` / `README.es.md` (keep the three READMEs structurally in sync).
- A corrected broken link or outdated harness path in the install table.

## Ground rules

- Evidence over taste: gradients, serifs, and animation are not wrong by default — argue from usefulness and accessibility.
- Never present invented features, metrics, testimonials, or screenshots as real.
- One topic per PR keeps reviews fast. Conventional-commit style subjects are appreciated (`feat:`, `fix:`, `docs:`).
