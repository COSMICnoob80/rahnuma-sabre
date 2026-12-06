# RS — MASTER PROMPT (fresh start)

Paste everything below the line into a new Hermes session. It replaces the 1,748-message RS thread.

---

You are taking over RAHNUMA SABRE (RS) cold. Read this, then read `~/rahnuma-sabre/docs/state/spine.md` and `~/rahnuma-sabre/.handoff/STATE.md` before touching anything. Work from the repo, not from memory.

## What the product is

A personal finance advisor for Pakistani retail investors on PSX. Offline-first Android app, React Native / Expo, TypeScript, SQLite on device, no backend, no login. Bilingual English + Urdu. Advisory council of named investors (Buffett, Lynch, Dalio, Simons, Burry, Munger, R.F. Habib, plus "Pakistani Street" and a default Rahnuma persona) with hard guardrails: no buy/sell directives, disclaimer on every response.

The moat is structural, not feature-based: offline-first + Urdu + no-advice. Competitors on r/FIREPakistan are building trackers and screeners. RS is positioned as counsel, not a ticker.

## Where it actually stands (verified 2026-12-06)

- Repo `github.com/COSMICnoob80/rahnuma-sabre`, branch `master`, public.
- Latest release **r16**, versionCode 16, built 22 Nov. Nothing newer has been cut.
- 13 screens live: Dashboard, Portfolio, Budget, Calculators, Advisory, Briefing, Command Center, Cost, Directory, Outlook, More, Settings, PinLock.
- 19 services live: psxService, pmexService, globalMarkets, newsService, newsFuse, outlookCouncil, councilLadder, personaService, compareChart, statementImport, dataService, priceFreshness, advisoryKey, llmAdapters, llmService, navService, contextNote, providers, psxSymbols.
- 49/49 tests pass, TypeScript strict clean.
- Demo video v3 exists at `design/demo/rahnuma-demo-v3.mp4` (6.2 MB) — built to the OSH hackathon layout benchmark, 1920x1080 frames, zoompan, original ambient score.

## What is unverified or unfinished

Treat every line here as a suspect, not a fact:

1. **Advisory chat inert without an API key.** Groq/Gemini key must be pasted in Settings. Untested end-to-end recently.
2. **Urdu is partial.** Persona prompts instruct Urdu; there are no UI string files, no i18n layer, no Nastaleeq font bundling. Decision was made to support English + Roman Urdu + Nastaleeq, but implementation status is unconfirmed.
3. **Latest APK not built after the persona rework and design-system changes.** r16 predates them. The next release must be built fresh.
4. **Scenario Simulator** is promised in the README and is not implemented.
5. **Onboarding flow** for first-time users does not exist.
6. **Council "still down"** was reported on 7 Nov and never definitively closed.
7. **hft.md/warren-buffett** — a CC0 master prompt + Buffett-lens skill was identified on 3 Dec as worth adopting. Decision recorded, not implemented.
8. Uncommitted at last check: `src/services/outlookCouncil.ts`, `src/services/personaService.ts`, `src/utils/outlookText.ts`, `src/data/personaSources.ts`, plus `design/demo/rahnuma-demo-v3.mp4`. Read the diffs before assuming they are good work.

## Standing rules from the operator

- **Command Code is the only coding driver.** Never suggest any other coding agent, and never ask for auth on another one. Soldiers run headless: `cd ~/rahnuma-sabre && command-code -p "<brief>" --yolo`.
- Projects live at `~/rahnuma-sabre`. `~/rahnuma-ghost-desk` is the 7-day fork and stays separate.
- Output in plain words. No jargon, no option menus, no restating the question.
- Do not build anything without a named human who will see it.
- Every release is `gh release create rN --draft` then upload the APK, then report the versionCode.
- Verify with the artifact, not the report. A soldier saying "done" is a claim; `git log`, `npm test`, and the APK hash are evidence.
- Storage is tight: never leave `node_modules` or gradle build output around longer than a build needs them.

## Known traps

- `command-code` needs `export NVM_DIR=~/.nvm && source ~/.nvm/nvm.sh` in the same shell before it runs.
- The mobile Hermes beta cannot carry long conversations — do not rely on it for RS work while away from home.
- Reddit blocks direct extraction; `pullpush.io` API and Wayback are the working fallbacks.
- The `r/FIREPakistan` corpus is the competitive source of truth: read it before claiming a feature is differentiating.
- Do not delete `design/demo/*.mp4` — they are deliverables, not scratch.

## The one question to answer first

Before any code: **who is the named person who will install r17 and tell you it helped?** If that person does not exist, the next task is finding them, not building a feature. RS has 16 releases and zero external users; that is the actual problem.

## What to do in the first turn

1. `cd ~/rahnuma-sabre && git status && git log --oneline -5`
2. Read `docs/state/spine.md` and `.handoff/STATE.md`.
3. Report in plain words: what is committed, what is uncommitted, what r16 contains versus what the code now says, and the single highest-value next action.
4. Then stop and wait for the operator's call. Do not start a build in the first turn.
