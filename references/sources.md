# Sources, research, and limits

Research conducted on November 9, 2026. These links identify specifications or supporting foundations. Examples and recommendations are original syntheses, not direct quotations or universal guarantees of results.

## Primary and specialist sources

| ID | Source | Application |
| --- | --- | --- |
| S1 | [W3C - WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Semantics, color, reflow, focus, targets, status; distinguish A, AA, and AAA. |
| S2 | [W3C - Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | Normal/large text, backgrounds, exceptions, and contrast ratios. |
| S3 | [W3C - Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) | Necessary parts of controls and graphics. |
| S4 | [Nielsen Norman Group - Proximity Principle](https://www.nngroup.com/articles/gestalt-proximity/) | Grouping by distance and preserving mobile relationships. |
| S5 | [Nielsen Norman Group - Layer-Cake Pattern](https://www.nngroup.com/articles/layer-cake-pattern-scanning/) | Descriptive headings and hierarchy for scanning. |
| S6 | [Nielsen Norman Group - Memorable Imagery](https://www.nngroup.com/articles/7-tips-memorable-imagery/) | Concrete visuals, product context, and visual competition. |
| S7 | [MDN - text-wrap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap) | Balanced headings, fallback, and browser limitations. |
| S8 | [W3C - Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) | Announcing waiting, success, and failure without stealing focus; avoiding excessive announcements. |
| S9 | [GOV.UK - Text input](https://design-system.service.gov.uk/components/text-input/) | Visible labels, hints, and field associations. |
| S10 | [Material - Typography](https://m3.material.io/styles/typography/overview) | Type roles, tokens, and consistency; not copying visual identity. |
| S11 | [Material - Applying icons](https://m3.material.io/styles/icons/applying-icons) | Families, optical weight, sizes, text, and localization. |
| S12 | [MDN - prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) | Reducing, removing, or replacing nonessential motion. |
| S13 | [W3C - CSS Backgrounds and Borders, corner shaping](https://www.w3.org/TR/css-backgrounds-3/#corner-shaping) | Radius geometry, borders, and corner behavior. |

Supplements: [GOV.UK - Button](https://design-system.service.gov.uk/components/button/) for action wording and hierarchy; [MDN - font-variant-numeric](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-numeric) for tabular numerals; [OpenCode V2 - Skills](https://opencode.ai/v2/docs/skills) for installation and discovery.

## AI-slop discourse (editorial, not standards)

Research conducted December 2026. These catalogues document what practitioners flag as
generated-looking defaults; none proves authorship. Signals are synthesized in
[slop-signals.md](slop-signals.md).

| ID | Source | Application |
| --- | --- | --- |
| S14 | [BadHTML - AI-Slop Website Design: Spot It, Then Do Not Ship It](https://badhtml.com/ai-slop-website-design/) | 30-sign catalogue; separates slop patterns from general quality defects; notes the look shifting to beige/near-black. |
| S15 | [Undefault - The AI look: a catalogue of tells, and how to fix each one](https://undefaultstudio.com/tells) | "Signal, not verdict"; warns ban-lists just move the default; fix is deciding. |
| S16 | [925 Studios - AI Slop Fonts and Gradients: The Tells That Give Away AI Design](https://www.925studios.co/blog/ai-slop-design-tells) | Inter + indigo-to-purple fingerprint; Tailwind `indigo-500` origin and feedback loop. |
| S17 | [Ghulam Qadir - AI Design Slop: Why Every AI-Built Site Looks the Same](https://ghulamqadir.me/blog/ai-design-slop) | Counts Adrian Krebs's scan of 1,590 Show HN pages (dark theme 34%, gradients 27%, icon-card grids 22%); median-output mechanism; tokens as the durable fix. |
| S18 | [Sean Voisen - Vibe coding our way to design homogenization](https://seanvoisen.com/writing/vibe-coding-design-homogenization/) | Homogenization predates LLMs (Bootstrap/Material, IU study); fixation effect; libraries as today's vectors. |
| S19 | [UX Smell Guide - AI Gradient Cliché](https://uxuiprinciples.com/en/tools/ux-smells/ai-gradient-cliche) | Recognition checklist and fix steps for the gradient tell; test: "does this look AI-generated?" with users. |

## Standards versus judgment

Selection supplement: [MDN - ::selection](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::selection) documents highlight styling, supported properties, inheritance, accessibility considerations, and browser limitations. Native highlight shape is not itself evidence of a layout defect.

- **Standards:** applicable WCAG criteria and specified technology behavior. Understanding pages explain the standard; normative wording lives in the WCAG recommendation.
- **Supported heuristics:** proximity, clear headings, product prioritization, and consistent iconography. Apply according to task, content, and brand; studies do not prove every interface will respond identically.
- **Editorial synthesis:** removing empty badges, repeated labels, arbitrary italics/mono, and using accent/decorative effects intentionally. These are not style prohibitions or WCAG requirements.
- **Geometric derivation:** inner radius equals outer radius minus inset for uniform concentric cases. The specification explains CSS corners, not a universal formula for every nested component.
- **Examples:** recipe values, classes, and copy are illustrative, not approved tokens, real measurements, or code tested in a user's product.

## Updates

Check primary sources before changing thresholds, CSS features, or accessibility recommendations. Never update numbers from a blog or search snippet alone. Confirm compatibility against the project's supported browsers. Record relevant changes in README; do not require research dependencies for normal skill use.
