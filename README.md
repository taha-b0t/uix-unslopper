# uix-unslopper

An agent skill that kills generic AI interface slop and ships interfaces that could only belong to one product.

Most AI-built interfaces land on the same average look: centered hero, purple-blue gradient, three cards, one rounded font, glass panels, soft shadows on everything. The opposite failure is random weirdness nobody can use. This skill blocks both with one method:

1. **Name the slop default** for the brief in one line, and ban it.
2. **Anchor in the product**: the hand that holds it, the world it touches, one odd true detail no competitor would claim.
3. **Set three dials** (variance, motion, density) so jobs stop drifting to the same middle settings.
4. **System before surface**: pattern, three-layer tokens, type pairing and palette from the product's world.
5. **A priority stack** (accessibility first, delight last) that settles every conflict.
6. **A distinctiveness budget**: exactly two signature moves, each with a reason from the anchors. Everything else stays disciplined.
7. **Unslopped copy**: banned filler phrases, buttons that say what happens, labels cross-checked against the real user.
8. **The unhappy states**: empty, error, all-clear and loading ship as real parts of the work.
9. **A runnable auditor** that must pass before delivery: WCAG contrast with real surface pairing, touch targets, focus styles, form labels, banned copy, gradient and glass overuse, raw hex outside tokens.
10. **Escape rotation**: the skill logs its own signature moves so yesterday's escape does not become tomorrow's default.

## Install

Copy this folder into your agent's skills directory, for example:

```
git clone https://github.com/taha-b0t/uix-unslopper ~/.claude/skills/uix-unslopper
```

The scripts need Python 3 and nothing else.

## Scripts

`scripts/anchor.py "dental clinic whatsapp booking"` rolls a starting anchor (hand, world, odd detail to hunt, signature-move kinds) when a brief is too thin to anchor from facts.

`scripts/audit.py <file-or-folder>` audits delivered HTML/CSS and prints a score with FAIL/WARN lines. Exit code 1 while any FAIL is open. A run that checks zero contrast pairs is reported as a failed audit, not a pass.

## Proof

See [BENCHMARK.md](BENCHMARK.md): two real briefs, four methods, blind judging, and the failure that produced v2. The winning example pages are in `examples/`.

## Files

- `SKILL.md` — the skill itself
- `references/archetypes.md` — starting pattern, dial ranges and the classic trap for 24 product types
- `references/rubric.md` — the 100-point scoring rubric used by the benchmark
- `scripts/anchor.py`, `scripts/audit.py`
- `examples/` — the two benchmark-winning pages, built with this skill

## License

MIT
