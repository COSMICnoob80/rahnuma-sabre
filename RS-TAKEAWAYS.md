# RS session — key takeaways

Extracted from the 1,748-message RS thread (`20261015_203633_d2436f`), 15 Oct to 6 Dec 2026. 141 real operator asks. This is the summary; `MASTER-PROMPT-RS-FRESH.md` is the thing you paste to start again.

## The arc

| Period | What happened |
|---|---|
| 15–21 Oct | Beta-ready baseline. 49/49 tests, design system in, 6-persona council. OpenDesign used to produce mockups. |
| 21–27 Oct | Volume phase: r1→r6 APKs forged. Bilingual decision (English + Roman Urdu + Nastaleeq). Logo rebuilt twice (first attempt rejected as "crappy"). |
| 28 Oct–7 Nov | Feature surge: stock dropdown, Command Center, PMEX assets, bank/FBR import, advisor directory, r7→r13. |
| 22 Nov | r14, r15, r16 in one day. ETF + re-anchoring work. Ghost desk forked as separate 7-day project. |
| 26 Nov | Demo video v1 rejected outright — "sucks a lot yuck", no interaction, no music, no animation. |
| 3–6 Dec | Competitive intel on r/FIREPakistan, hft.md/warren-buffett identified, demo v2 built then rejected, v3 built to OSH benchmark. |

## What went right

- **Consistent release discipline.** 16 tagged releases, each a draft with an APK. That habit is rarer than the code.
- **The moat held.** Offline-first + Urdu + no-advice never got diluted into a generic tracker.
- **Guardrails are real.** `enforceNoDirective()` and BASE_RULES mean the council cannot tell a user to buy or sell. That is the compliance story.
- **Design system survived.** Theme tokens, components, 4pt grid — the app does not look vibe-coded.

## What went wrong, plainly

1. **Sixteen releases, zero external users.** No one outside you has installed this. That is the whole problem, and no amount of r17 fixes it.
2. **Feature count grew faster than verification.** Urdu is "partial" for seven weeks. Scenario Simulator is promised in the README and absent. Council "still down" was never closed.
3. **Stage-gating didn't happen.** r14, r15, r16 shipped the same day — that is not iteration, that is batch output.
4. **Demo videos were rejected twice** because they were built before deciding what a demo must prove.
5. **The same competitive panic recurred** (Oct 19 "another PSX product", Dec 3 "what it means for RS"). Each time the answer was the same: distribution, not features.

## The three lessons worth keeping

1. **Build the send, not the release.** r17 with no installer is worth less than one r/FIREPakistan post that names a real user's problem.
2. **A feature is not done until a stranger can use it without you.** Urdu has been "done" for weeks by that standard and is not done.
3. **Decide the artifact before the work.** Two demo videos died because the benchmark was chosen after the render.

## What the fresh session must not repeat

- Do not start with code. Start with the named human.
- Do not accept a soldier's "done" as evidence.
- Do not cut a release to feel progress.
- Do not rebuild the demo a fourth time without first writing down what it must prove in one sentence.
