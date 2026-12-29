# Rahnuma Sabre — timeline and next vector

Measured 29 Dec 2026 from the repo, releases and the written spec. No estimates
except where marked.

## How long it actually took

- **Vision written:** February 2026. `CLAUDE.md` line 4 names the codename:
  **SABRE = Strategic Advisory for Budget, Returns & Equity**.
- **First git commit:** 9 May 2026 (`d4237d1 Initial commit: Rahnuma SABRE app`).
- **Today:** 29 Dec 2026. That is **234 days (7.7 months) since the first
  commit**, or about **10.5 months since the February vision**.
- **Commits:** 116.
- **The single biggest delay:** 11 May → 23 Sep 2026, **135 days with no
  commits** (4.4 months). That gap is the difference between "about four
  months of work" and "most of a year".
- **When the work actually happened:** October 40 commits, November 35,
  December 32, September 4, May 5. The product was built almost entirely in
  the last three months.
- **Releases:** r4 beta 25 Oct; r7 31 Oct; r8 1 Nov; r9 2 Nov; r10–r12 4–5 Nov;
  r13 7 Nov; r14–r16 22 Nov; records-preview (R17, versionCode 17) 12 Dec.
- **Films:** v6 28 Dec (`13188c6`), v7 29 Dec (`cc8df92`).

Other real causes, in order of cost:
1. The 135-day gap.
2. Android release plumbing: local SDK/JDK/Gradle absent, CI setup failed once,
   signing keystore missing, debug-signed previews.
3. Data sourcing: PSX/CDC/NCCPL/FBR PDFs, PMEX live feed blocked, some rows
   still marked "not verified".
4. LLM provider churn: Gemini 3.8 returned 503, 2.5 retired, ladder fixed and
   retested; prompt needed computed ledger facts.
5. Repeated UI and demo feedback rounds.
6. Your 12-hour hospital shifts and exhaustion; the project is not your day job.

## What is actually done

- 294/294 tests, `tsc --noEmit` clean, versionCode 17 build `ef2aea5` on the
  `records-preview` release (debug-signed; uninstall r16 first).
- PMEX snapshot fallback is in R17: `PMEX_SNAPSHOT_LABEL` at
  `pmexService.ts:55`; `0e0634d` is an ancestor of `ef2aea5`. The board shows
  `SNAPSHOT 2026-11-04 · live feed blocked` when the live feed fails.
- Demo v7: 45.0 s, 1920x1080, no caption bar, logo intro/outro, SABRE
  expansion, compare graph, fusion strip, FIRE, rulebook, council debate,
  PMEX snapshot. `design/demo/rahnuma-demo-v7.mp4`.
- Arena intel: `docs/INTEL-PSX-ARENA-2026-12-28.md`.

## The council and the no-advice rule

The council does not contradict the no-advice doctrine. `COUNCIL_DEBATE_PERSONAS`
is `['oracle','munger','risk_manager']` — Warren Buffett, Charlie Munger,
Michael Burry. The app asks each one separately, then Rahnuma synthesises.
`enforceNoDirective` runs on every review and on the synthesis. It bans buy,
sell and hold calls. The film shows the three reviews debating *what to
examine* (moat, permanent loss, tail risk), then a synthesis that ends "No
buy. No sell. No hold." The cards are labelled "AI PERSONA · NOT THE PERSON".

## What not to do on X

- Do **not** tag @pakstockexgltd. It is the official exchange account, not a
  launch amplifier, and tagging it looks like asking for an implied stamp.
- Do **not** say "I vibe coded this". For an app that asks for holdings and
  tax facts, that phrase signals low rigour and invites "did the AI hallucinate
  the fees?" replies.
- Sarmaaya Financials' founder/CEO is **Laeeq Ahmad**; the company handle is
  @sarmaayapk. Abdul Rehman Najam is a value investor/educator who appears on
  Sarmaaya Talks, not a Sarmaaya founder. No "Amit" at Sarmaaya was verified.
- Best first post: native v7 film, the plain 254-character caption from the
  intel brief, no tags. If you want a specific person's eyes, send one direct
  question or ask for a critique; do not spray founders and the exchange.

## Vector

1. Sleep. Then install R17, uninstall r16 first, paste the Gemini key in
   Settings, test the advisory and the PMEX fallback.
2. Post v7 standalone with the plain caption. No "vibe coded", no tag spray.
3. Ask one named person for a critical look; log the send.
4. Stop building. The bottleneck is now the send and the first named user,
   not another feature.
