# Slop signals: what people flag, what is not slop, and the smallest correction

Synthesized from public design discourse and catalogues (2025–2026). See
[sources.md](sources.md) S14–S19. **A signal is never proof** that AI made a page —
humans ship the same defaults, and a well-briefed model can avoid them. What
matters is the cluster: in one count of 1,590 Show HN landing pages, 22% carried
four or more of 16 tells [S17]. One tell is taste; several stacked mean nobody
decided anything.

## Why the defaults converge

- An underspecified prompt returns the statistical median of training data [S16][S17][S18].
- Tailwind's placeholder accent (`indigo-500`) flooded tutorials/templates, then
  training data — a framework default became a global look [S16][S17].
- Banning today's tell just moves the median: the 2025/26 follow-up look is
  cream paper, terracotta, and one italic serif word [S14][S15]. **Fix decisions, not colors.**
- The durable fix used by every serious source: constrain *before* generation —
  tokens, type scale, components, a named direction — so the median is unavailable [S17].

## Catalog

| Signal | Slop when | Not slop when | Smallest correction |
| --- | --- | --- | --- |
| Indigo→violet/purple/blue gradient (surface, button, or text) | Hue is the untouched framework default, repeated decoratively | Same-hue ramp of the brand palette, or one deliberate accent | Replace with a brand solid; if a gradient stays, use same-hue variants (#11) |
| Blurred color blobs / glow halos behind content | Large soft shapes carrying no information | Brand artwork or a real product visual | Remove or replace with the actual product (#13) |
| Glassmorphism everywhere | Frosted cards on most components by default | One surface needs separation over imagery | Keep one glass surface max; others solid (#13) |
| Gradient text (`background-clip: text`) | Decorative rainbow word in the H1 | Gradient is the logo/brand treatment | Solid ink; accent via weight or one brand word (#11) |
| Neon glow / colored shadows on dark UI | Every button/card glows; text often fails contrast | State feedback (selection, focus) with tested contrast | Neutral elevation; glow only for focus/state (#13/#15) |
| Decorative grid/aura backgrounds | Graph-paper lines or halos unrelated to the product | A canvas/map/diagram the content actually uses | Remove; spend the space on the product (#13) |
| Inter (or Geist/system) for *everything*, unchosen | No type decision anywhere; hierarchy is only size/weight | Paired with a display face, or the product's chosen system | Make one deliberate type choice and document it (#05) |
| Oversized H1 eating the first viewport | Headline shouts; product/action not visible | Editorial campaign page where the headline *is* the content | Size to the content; show the product above the fold (#07) |
| Italic serif accent word on beige | The current default editorial look, unchosen | The brand's actual editorial voice | Keep only if it is the brand's voice; otherwise plain hierarchy (#03) |
| Pill badge above the H1 (“New”, “Now in beta”, “Powered by AI”) | Says nothing verifiable, precedes every hero | Announces a real, dated change users must notice | Delete, or put the news in the headline/copy (#01) |
| Centered hero → paragraph → two CTAs → logo strip | Formula order with no product-specific reason | Documentation/marketing convention users already scan well | Lead with the product or the concrete benefit (#07/#10) |
| Three (or six) identical icon cards | Rounded-square icon + heading + blurb, equal weight | Three truly parallel, equal-importance options | Vary by importance; show one real artifact instead (#06) |
| Fake dashboard / decorative mockup hero | Styled divs pretending to be the product | Real screenshot or live embed | Use the actual product UI (#06) |
| Giant stat banner (10K+, 99.9%, 24/7) | Round numbers, no unit/date/source | Measured, sourced, dated metrics | Replace with verifiable specs or remove (#06) |
| Buzzword copy (“seamless”, “supercharge”, “elevate”, “unlock”, “delve”) | Verbs that could sell anything; no capability named | The word is the product's literal, demonstrable action | Rewrite as a plain verb + object the product does (#09) |
| Forced contrast slogans (“Not just X. A revolution.”) | Rhetoric inflation without a concrete claim | A true positioning contrast with evidence | State the concrete difference (#09) |
| Emoji/sparkles as feature icons | Rockets/sparkles substitute for icon system | Brand voice genuinely uses emoji as content | Use the icon family consistently (#12) |
| Pulsing dots/badges, hover-scale on everything | Motion with no state change behind it | Live status that really changes; feedback that explains | Keep motion for state/feedback; respect reduced motion (#18/#20) |
| Decorative section numbering (`01 / VISION`) | Sections are not a real sequence | An actual multi-step sequence users must follow in order | Number only real steps (#02) |
| Beige/cream editorial + serif as default look | The new median (2025/26), unchosen | The brand's paper/ink identity | Decide palette from the product, not the year (#11) |
| Stock section order + untouched shadcn/Tailwind tokens | Hero→logos→features→stats→testimonials→pricing→FAQ by rote | The established pattern of the product/category | Keep the pattern, change the decisions inside it (#05) |
| Hand-typed one-off spacing (`mt-[13px]`) | Values that ignore the spacing scale | A one-off optical adjustment with a reason | Snap to tokens (#17) |

## Reading the cluster

1. Count strong tells first (gradient system, glass everywhere, card grid, fake stats).
2. Weak tells (Inter alone, one pill badge) only matter next to strong ones.
3. Ask the counter-question per signal: **“What decision produced this?”** No answer = default = candidate for the smallest correction.
4. Verify after: same viewports/states, keyboard, contrast, reduced motion — per [verification.md](verification.md).

## Sources

Catalogues and counts behind the table are listed as S14–S19 in [sources.md](sources.md).
They are editorial discourse, not standards: use them to spot defaults, never as
authorship proof or as a ban list.
