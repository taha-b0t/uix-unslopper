---
name: uix-unslopper
description: "Kills generic AI interface slop and ships interfaces that could only belong to one product. Use for any UI/UX work: new pages, apps, dashboards, components, design systems, redesigns, UI reviews and fixes. Combines a hard anti-default method with a full professional rule stack, design tokens, and a runnable slop auditor that must pass before delivery."
---

# uix-unslopper

AI interfaces fail in two opposite ways. Most land on the same average look every time: the centered hero, the purple-blue gradient, three cards in a row, one rounded font, glass panels, soft shadows on everything. The rest overcorrect into random weirdness that nobody can use. This skill blocks both. Every interface must pass two tests at once: it could only belong to this product, and a stranger could use it without thinking.

## The one rule

Before designing anything, write one line, out loud in your working notes:

"The slop default for this brief is: ___"

Name the exact thing a lazy model would ship for this brief. The layout, the palette, the type, the section order, the headline words. If you cannot name it, you are already inside it. That default is banned for this job unless a fact about this product demands that exact piece, and you can say which fact.

Then build from the product, not from taste.

## Step 1. Anchor in the product

Extract three anchors before any visual choice. Each anchor is a fact, not a vibe.

1. **The hand anchor.** Who holds this, where, in what state? On a bus with one thumb, at a desk with a mouse, gloves on, sun on the screen, in a hurry, half asleep. This sets target sizes, density, contrast and how much can be on screen.
2. **The world anchor.** What does this product touch in the real world? Its material, its place, its tools, its paperwork, its sounds. A clinic touches appointment cards, white tile, a reception bell. A pipeline tool touches logs, terminals, cron clocks. Colors, type, shapes and words come from this world first.
3. **The odd anchor.** One true, specific detail of this product that no competitor would claim. A price in dirhams, a booking that happens on WhatsApp, a founder who answers the phone himself, data that arrives at 03:00. One section, one label or one visual move must be built on this detail.

If the brief is thin and an anchor is missing, do not stall on questions for short work. Roll one with `python3 scripts/anchor.py "<brief keywords>"` and state the guess in one line. For long or costly work, ask one short question that fills the missing anchor, then proceed.

## Step 2. Set the dials

State three dials, 1 to 10, before building. They stop every job drifting to the same middle settings.

| Dial | Low (1-3) | Mid (4-6) | High (7-10) |
|---|---|---|---|
| Variance | Centered, symmetric, calm | One offset or break | Asymmetric, editorial, bold composition |
| Motion | State changes only | Short fades and slides under 300ms | Choreographed, scroll-linked, playful |
| Density | Airy, 24-96px rhythm | Standard 16-64px rhythm | Dense, 8-32px rhythm, data-first |

Pick from the hand anchor and the product type, not from habit. A dashboard for daily work is density 7-9, motion 1-3. A wedding venue page is density 2-4, variance 5-7. Write the three numbers down. Every later choice must agree with them or say why not.

## Step 3. System before surface

Never style a screen before the system exists. Produce, in this order:

1. **Pattern.** The page or app skeleton named in one line: what comes first, what the primary action is, where it repeats. Sections follow the user's task order, not the marketing order.
2. **Tokens.** Three layers, as CSS variables or the stack's token format:
   - Primitive: raw values (the palette steps, the type scale, the spacing scale from the density dial).
   - Semantic: purpose names only (`--surface`, `--ink`, `--accent`, `--danger`, `--on-accent`). Components never use raw hex.
   - Component: per-component values that point at semantic tokens.
3. **Type pairing.** Two families at most. One carries the world anchor (a serif with print history for a law firm, a mono for a data tool), one carries legibility. State the pairing and the reason in one sentence each.
4. **Color.** Palette steps taken from the world anchor's materials. One hue leads. Accent is earned by the primary action only, never sprayed across decoration.

## Step 4. The priority stack

When rules fight, the higher one wins. Work down the stack; never trade a higher rule for a lower one's style.

| P | Rule | Hard checks |
|---|---|---|
| P0 | Accessibility | Text contrast 4.5:1 or better (3:1 for large text only), visible focus ring, every icon button has a text label for assistive tech, no meaning carried by color alone, reduced motion respected |
| P1 | Touch and input | Targets 44x44px or larger, 8px or more between targets, no hover-only actions, every action gives feedback within 100ms |
| P2 | Performance feel | Space reserved for images and async content (no layout jump), skeletons over spinners over blank, largest content visible first |
| P3 | Layout | Mobile first, no horizontal scroll, breakpoints at real content breaks (test 375, 768, 1024, 1440), zoom never disabled |
| P4 | Typography and color use | Body text 16px or larger, line height 1.5, line length 45-75 characters, semantic tokens only in components |
| P5 | Motion | Motion explains a state change or it is cut, exits faster than entries, one duration scale, nothing animates width or height |
| P6 | Forms and feedback | Visible label above every field (never placeholder as label), error text beside its field with how to fix it, helper text before the error happens, one primary button per form |
| P7 | Navigation | Back always goes where the user expects, main nav 5 items or fewer on mobile, current place always visible, deep links work |
| P8 | Data and charts | Every chart has a legend, tooltip or labels, and a non-color cue, tables beat charts for exact values, empty state says what to do next |
| P9 | Delight | Only after P0-P8 pass. One moment of character, tied to the odd anchor |

## Step 5. The distinctiveness budget

Spend novelty like money. Exactly **two signature moves** per interface. A signature move is a choice a screenshot would be recognized by: an unusual but justified layout break, a type treatment from the product's world, a real photo or texture treatment, an interaction nobody else in this category uses.

- Each signature move needs a one-sentence reason naming an anchor. "Looks cool" is not a reason.
- Everything that is not a signature move stays disciplined: standard patterns, standard controls, no decoration.
- Three or more signature moves means the interface is showing off, not serving. Cut back to two.
- Zero signature moves means slop. Go back to the anchors.

## Step 6. Unslop the copy

Interface words are design. Ban these on sight: seamless, elevate, unlock, empower, supercharge, next-level, cutting-edge, revolutionary, effortless, "welcome to", "your journey", "all-in-one solution", lorem ipsum in any delivered work.

- Headlines name the product's real thing and its real outcome: the service, the place, the number, the time saved, in the user's own words.
- Buttons say what happens: "Book on WhatsApp", "Export the run log", never "Get started" or "Learn more" as a primary action.
- Empty states, errors and confirmations are written for this product's world, with the next action inside the sentence.
- If a sentence could be pasted into a competitor's page unchanged, rewrite it until it cannot.
- Cross-check every label against the hand anchor. Read it as that person, in that place, at that hour. Team words (standup, workspace, squad, sync) are banned for a solo user, office words are banned on a building site, playful words are banned at a payment confirmation. A label the real user would never say is slop even when it is short and clear.

## Step 7. Ship the unhappy states

A surface designed only for its best day is half designed. For the main surface of the job, deliver these states as real, visible parts of the work, not as a sentence in the notes:

- **Empty or first run:** what the user sees before any data exists, with the one action that creates the first item.
- **Error or failure:** the thing that broke, in the user's words, plus the next action. In a dashboard this is the failure itself, shown in full, never as a lone colored dot.
- **All clear or success:** what "nothing is wrong" looks like, so its absence is never ambiguous.
- **Loading, when content arrives async:** a skeleton in the shape of the final content, never a bare spinner on a blank page.

On a static page, show the states as real sections or as clearly labelled state examples the user can toggle or scroll to. On a landing page, the closed state, the fully booked state or the out-of-hours state plays this role. If a state truly cannot occur for this surface, name it and say why in the delivery notes.

## Step 8. Build, then audit

Build the interface. Then run the auditor on the delivered files:

```
python3 scripts/audit.py <file-or-folder>
```

The auditor checks contrast pairs, target sizes, banned copy, emoji used as icons, gradient and glass overuse, raw hex inside components, missing labels, missing focus styles and more. It resolves variables through chains and pairs text with the surface it actually sits on. Two readings matter: the score, and the number of contrast pairs checked. Zero pairs checked means the contrast check did not run, which is a failed audit, not a clean one. Fix every FAIL. A WARN needs a written reason or a fix. Do not deliver with an open FAIL and call it done.

Then look with your own eyes:

- Render or screenshot at 375px and 1440px. Check nothing clips, wraps badly or scrolls sideways.
- Squint test: blur your eyes. One thing should clearly lead. If everything shouts, demote until one leads.
- Stranger test: could a first-time user find the primary action in 3 seconds and say what this product is in one sentence? If not, the pattern or the headline is wrong.
- Swap test: paste a competitor's name into the header. If nothing feels broken, the design is still generic. Strengthen the anchor-based choices, not the decoration.

## Step 9. Rotate your own escapes

This method creates its own habits. A move that saved one job becomes the new default on the next. Keep a short log in the project (`design-system/unslopper-log.md` or the delivery notes): the slop default you banned, your two signature moves, your dials.

Before reusing a signature move from the last job, check the log. Same move twice in a row is a default now. Pick a different kind of move, or keep it only with a fresh anchor reason for this product.

Watch these reflexes in yourself:

- The same "editorial" broken grid, huge serif and beige ground on every job.
- Dark mode plus one neon accent as the universal "not generic" costume.
- A mono font and terminal styling on products that have nothing to do with terminals.
- Grain, noise or wobble pasted over a clean layout to fake craft.
- Numbers and stats invented to look concrete. Concrete means true for this product, or clearly marked as placeholder in draft only, never in delivery.

## Product archetypes

Use `references/archetypes.md` for a starting pattern, dial ranges and the classic trap for 24 common product types. It is a start, not an answer: the anchors override it whenever they disagree.

## When the user wants the standard version

If the user asks for the plain, expected, corporate or template version, give it, and give it well. This skill governs choices left open to you. It never overrides an explicit instruction, a brand guide the user supplied, or an existing design system in their project. In that case apply only the priority stack and the audit.

## Delivery gate

Do not call UI work done until you can show:

- [ ] The banned slop default, in one line
- [ ] The three anchors
- [ ] The three dials
- [ ] Tokens exist and components use semantic names
- [ ] The two signature moves, each with its anchor reason
- [ ] The unhappy states of the main surface, delivered and visible
- [ ] Auditor output with zero FAIL and at least one contrast pair checked per text rule
- [ ] Screenshots or renders checked at 375px and 1440px
- [ ] Primary action findable in 3 seconds, product explainable in one sentence

## Changelog

- v2: Added the unhappy-states step and the copy cross-check against the hand anchor, after a blind benchmark showed every method, this one included, shipping only the happy path. Auditor v2: resolves variable chains of any depth, pairs text with the surface it sits on in the DOM, treats zero checked contrast pairs as a failed audit, and no longer counts text symbols such as checkmarks as emoji.
- v1: First version. Anchors, dials, tokens, priority stack, distinctiveness budget, copy bans, audit gate, escape rotation.
