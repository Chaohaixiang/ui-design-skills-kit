---
name: design-md-selector
description: Selects design Markdown references from the local VoltAgent/awesome-design-md repository before creating or redesigning HTML prototypes, React prototypes, landing pages, web apps, UI screens, dashboards, or Figma/FigJam/Figma Slides prototypes. Use whenever Codex is about to create a visual prototype or product UI and the user has not already chosen a specific design-md reference. The skill shortlists relevant DESIGN.md files, explains why each fits, and asks the user to confirm one before implementation.
---

# Design MD Selector

Use this skill to choose a design reference before building visual prototypes. Locate the reference repository from the user, project configuration, or CODEX_DESIGN_MD_REPO environment variable. In the examples below, substitute its absolute path for:

`<design-md-repo>`

If no repository is available, explain that the reference library must be obtained separately; do not assume an author-specific local path.

## Workflow

1. Extract the prototype brief from the user's request:
   - product/domain: SaaS, AI tool, fintech, commerce, consumer, automotive, editorial, docs, etc.
   - surface: landing page, dashboard, app screen, marketing site, admin tool, mobile-like mockup, Figma prototype.
   - desired tone: premium, playful, technical, editorial, calm, dense, cinematic, enterprise, retro, minimal.
   - constraints: avoid copying a brand logo or trademarked claims unless the user explicitly wants a brand-inspired concept.
2. Run the selector script when the repository is available:
   - `python scripts/select_design_md.py --repo "<design-md-repo>" --query "<brief>" --limit 8`
   - If `python` is not on PATH, use the Codex bundled Python executable.
3. Read the top candidate `DESIGN.md` files only as needed. Do not load the whole repository.
4. Present 3-5 candidates to the user with:
   - design name
   - `DESIGN.md` path
   - why it fits the requested prototype
   - likely tradeoff or risk
5. Ask the user to confirm which reference to use before creating HTML, React, or Figma output.
6. After confirmation, apply the selected design-md as a design influence, not a brand clone:
   - use its color, typography, spacing, interaction, component, and layout guidance.
   - adapt the visual language to the user's product and content.
   - avoid copying protected logos, brand names, proprietary illustrations, or exact marketing copy.

## Candidate Guidance

Use `references/design-md-map.md` for a fast human-readable map when the script output is too broad.

Strong default families:

- **SaaS/productivity/admin**: linear.app, notion, airtable, stripe, vercel, resend, intercom, posthog.
- **AI/devtool/technical**: cursor, claude, mistral.ai, cohere, together.ai, replicate, ollama, warp, supabase.
- **Finance/crypto/trading**: coinbase, binance, kraken, revolut, wise, mastercard.
- **Commerce/consumer**: shopify, nike, airbnb, pinterest, spotify, starbucks.
- **Premium automotive/luxury**: bmw, bmw-m, bugatti, ferrari, lamborghini, tesla.
- **Editorial/media**: wired, theverge, apple, nvidia.
- **Playful/collaborative/creative tools**: figma, miro, framer, webflow, raycast, lovable.

## Confirmation Prompt

Use a concise confirmation prompt like:

```text
I found a few design-md references that fit this prototype. Which direction should I use?

1. linear.app - precise SaaS dashboard language; best for dense workflow UI.
2. stripe - polished commercial/product surface; best for pricing or fintech flows.
3. raycast - command-driven, high-contrast utility feel; best for power-user tools.

My pick is linear.app because the request emphasizes repeated operational workflows.
```

Do not proceed to implementation until the user picks a design, unless the user has explicitly delegated the choice.
