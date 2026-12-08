# SIGINT — TBT Podcast, "A Stock App Founder Explains Why PSX Still Locks You Out"
### Guest: Saad (Saeed) Pasta — founder/engineer, **Nafa** (Nafa PSX Stocks & Trading)
### Source: youtu.be/FtU3A-jd2Tw · TBT / Muzamil Hasan · published 7 Dec 2026 · 64 min
### Collected 8 Dec 2026 · transcript: 7,181 words (auto-captions, English original track)

---

## 0 · What this actually is, in one paragraph

Nafa is **the closest competitor Rahnuma has ever had — and it is not a competitor at all, because it does the one thing Rahnuma refuses to do.** Nafa is a *transaction* app: open a brokerage sub-account under **Chase Securities** (SECP-licensed, PSX TREC holder), fund it by Raast, buy and sell PSX stocks at the **0.15% minimum commission**. Rahnuma is a *records and arithmetic* app: no brokerage, no orders, no custody. The founder's own numbers say the transaction layer is barely monetisable yet (5,000 signups, ~4,000 active users needed just to break even on commission). That is either the strongest vindication of Rahnuma's positioning or the clearest signal that the PSX retail market is still too thin to pay anyone — and the podcast supplies the evidence for both readings.

---

## 1 · ELINT — hard facts stated on the record

### Company and product
| Fact | Value |
|---|---|
| Product name | **Nafa** (نفع, "profit") |
| Legal entity | **PolygotLabs (Pvt) Ltd** — the app is the consumer face; the privacy policy names PolygotLabs as operator |
| Sister product | **tickeranalysts.com** — the PSX research/data portal Nafa grew out of |
| Broker partner | **Chase Securities** — SECP-licensed securities broker, PSX TREC holder |
| Chain per trade | Nafa (app) → Chase Securities (broker) → PSX (exchange) → **NCCPL** (clearing) → **CDC** (custody, shares in the user's own sub-account) |
| Fee | **0.15% per side** — the floor of the PSX-permitted band (0.15%–0.50%) |
| Account minimum | **Rs 1,000**, no minimum balance, no account fee |
| Funding rail | **Raast** (instant, any Pakistani bank) |
| Founders | **3** (Saad full-time; two part-time/separate) + 1 full-time employee |
| Funding | **Self-financed. No VC. Founders take no salary.** Burning cash |
| Launched app | Built in **3 months** after a 92 Disrupt VC told them to extend from data portal → education → transaction |

### Traction (his numbers, on the record)
| Metric | Value |
|---|---|
| Signups | **5,000+** |
| Accounts opened | "thousands" |
| Cumulative traded volume | **PKR 200–250 million** |
| Break-even on commission alone | **~4,000 active investors** |
| Self-sustaining (with more product lines) | **15,000–20,000 active users** |
| Market context he cites | **~700,000 total PSX investor accounts nationwide** |
| Market context he cites | **~7 million Pakistanis have used Binance** — i.e. crypto already proved retail appetite |

### What the episode says about the PSX rails (the important part)
- **SECP circular, 11 July 2026:** "SECP enables digital KYC through IBAN-based verification." Nafa read it, was excited, and reports that **it changed nothing in practice** — because the requirement is enforced *not* by SECP but by **NCCPL / CDC / the broker** as their own compliance policy. Broker-level and PSX-level rules outlive the regulator's circular.
- **The KYC chain has three gatekeepers for one account:** CDC, NCCPL, and the broker. Each adds its own document demands (CNIC, cheque picture, IBAN proof, income proof for non-residents).
- **Two residency flows:** resident (CNIC) and non-resident (CNIC/NICOP/POC + Pakistani IBAN + proof of income). Non-residents are explicitly supported — relevant, since a large share of Rahnuma's r/FIREPakistan audience is diaspora.
- **Existing-broker users can be "tagged"** and migrated into a Nafa/Chase account without closing the old one.
- **GTC orders:** Nafa ships Good-Till-Cancel with a **30-day expiry** — they call it out as their single biggest differentiator versus incumbent brokers, borrowed from Robinhood.
- **PSX itself is pushing account opening toward ~15 minutes** at the exchange level; the friction sits in broker/NCCPL documents, not in PSX's own rails.
- **Commission compression is structural:** PSX already forced the band down to 0.15% minimum; he expects 0.10% and eventually 0%.

### What he says about AI and team size
- Sada Pay peaked at **~50 engineers**; he claims it now runs on **~3 engineers with agents**.
- Nafa's pipelines — KYC monitoring, customer support, marketing, engineering — are each described as **AI-handled**.
- His thesis: "**building is easy now, selling is hard**" — hence founders becoming influencers; one-person teams with agent stacks below them.
- (Podcast-side data point from the host: his own podcast cost **PKR 1M/month in 2020, PKR 50k/month now**, with more output.)

---

## 2 · SIGINT — what it means for Rahnuma Sabre

### 2.1 The competitive map just became clear, and Rahnuma is not on the same axis

| Layer | Who owns it now | Can Rahnuma enter? |
|---|---|---|
| Brokerage licence / order routing | Chase Securities (Nafa), KTrade, ARN, Young's Capital, incumbents | **No.** Needs a TREC + SECP licence + compliance team. Nafa itself chose to rent instead of own. |
| KYC / account opening | NCCPL + CDC + broker | **No.** Three-gatekeeper chain, not an app problem. |
| **Records, cost basis, fees paid, FIRE arithmetic, tax** | **nobody, credibly** | **Yes — this is Rahnuma's entire lane.** |
| Education / discovery | Nafa (500+ PSX companies, charts, financials, Shariah screen), tickeranalysts | Crowded and free. |
| Gold / US stocks / ETFs | Nafa's roadmap, PMEX brokers, banks | Not Rahnuma's lane; also capital-heavy. |

**The single most valuable sentence in the episode for you:** *"we have not hit financial institutions' critical mass at all"* — and his break-even numbers prove it. 4,000 active investors to survive on commission; the whole country has 700k accounts. **The transaction layer cannot yet pay for itself, which means the layer underneath it — knowing what you own, what it cost, what it returned — is not being served by anyone with a business model.**

### 2.2 What Nafa has that Rahnuma should copy — cheaply

1. **The broker-partner pattern.** Nafa did not get a licence; it rented Chase Securities. Rahnuma does not need to rent anything, but the *credibility move* is the same: name the regulated entity you rely on. Rahnuma's equivalent is **naming its data sources and their vintage** (already in `docs/DATA-SOURCES.md`) and printing them on screen — the "freshness" label is the same instinct as "shares held in your own CDC sub-account".
2. **Raast as the mental model for money movement.** Not applicable technically, but it tells you what users expect: instant, free, bank-agnostic. Rahnuma's budget module should read that way.
3. **GTC-30 as proof that small UX wins beat big features.** One borrowed Robinhood idea is their headline differentiator. Rahnuma's equivalent already exists — the **panic-day briefing** — but it is buried.
4. **The 0.15% floor as a fee anchor.** Nafa prints the band (0.15–0.50%) so users can see what they save. **Rahnuma's fee grid should print the same band per broker, with the source and date** — that is the "cost X-ray" made concrete and it costs nothing to build.

### 2.3 What Nafa proves about the market Rahnuma is betting on

**Bull case (light at the end of the tunnel):**
- Crypto already trained ~7M Pakistanis to move money digitally; the appetite exists and needs no education.
- PSX account opening is being compressed to minutes at the exchange level; the friction is broker paper, not infrastructure.
- The host's India curve — 16M accounts (2010) → 32M (2019) → ~160M (2025) — is the trajectory being bet on, with 30–40M projected for Pakistan by 2030–2032.
- New listings (non-traditional companies) are widening the supply side, which is what keeps retail engaged.
- **Nobody in that chain is selling records and cost basis.** Nafa sells execution. Tickeranalysts sells data. Neither sells "what did this actually cost me, in fees and tax, over three years".

**Bear case (the tunnel is longer than it looks):**
- **700k accounts is the entire market.** A freemium records app on top of 700k accounts, of which maybe 30k are active retail, is a very small pond.
- The *paying* behaviour in this market is commission, and commission is being compressed to zero by PSX itself. If brokers can't make money on transactions, they will not pay an app to sit above them.
- Nafa is **self-funded, unpaid founders, burning cash, at 5,000 signups**. The most credible team in this space — founding engineer of a $50M-exit fintech — is not yet at break-even. That is a warning, not just an inspiration.
- AI has collapsed the cost of building an app like this to ~3 months and 3 people. Whatever moat a UI has, it is short.

### 2.4 The strategic conclusion — and it is uncomfortable

**Rahnuma should not become Nafa, and should stop half-pretending it might.** Nafa has the licence partnership, the funding stamina and the founder pedigree for the transaction layer. Rahnuma has neither and cannot get them without a brokerage relationship.

But Nafa's own break-even math says the transaction layer is **not yet a business**. So the honest positioning is:

> **Rahnuma is the record-keeping and cost layer that works whether or not you ever switch broker.** It does not need 4,000 active traders to survive; it needs a few hundred people who want to know what they own. It can sit above Chase, KTrade, ARN or all three at once, because it never touches an order.

That is a smaller business than Nafa is aiming at, and a much cheaper one to prove. It also makes the pilot ask coherent: a **records + fee-grid + cost-X-ray** tool that a broker's customer service cannot provide, offered *to* brokers as a white-label retention tool rather than competing with their app.

### 2.5 Concrete changes this episode justifies

| # | Change | Effort |
|---|---|---|
| 1 | Print the **PSX commission band (0.15%–0.50%)** next to every fee figure, with source + date | 1 hour |
| 2 | Add **Chase Securities / Nafa** as a supported broker in the fee grid, with the 0.15% floor | 1 hour |
| 3 | Add the **non-resident (NICOP/POC) flow** to the account-setup guidance — the diaspora audience is explicitly served by Nafa and is the same audience as r/FIREPakistan | half day |
| 4 | Promote the **panic-day briefing** out of the dashboard into a first-class screen — it is Rahnuma's GTC-30 | half day |
| 5 | Add a **"which broker should I use"** table that is honest: Nafa (cheapest, newest, waitlist), KTrade (largest, worst UX per the host), ARN/Young's (relationship-led) — with no recommendation, only the fee and the constraint | half day |
| 6 | Write the **white-label pitch** to a broker: "your customers cannot see their own cost basis; we can give it to them under your brand" | 1 hour (text only) |

---

## 3 · Verdict

**Not cooked. But the tunnel is narrower than the pitch deck says.**

The episode is a gift because it removes an illusion: you were never going to win the transaction layer, and now there is a named, funded, well-connected competitor proving how expensive that layer is to build and how slowly it pays. That is *good news* — it means the fight you cannot win is not the fight you have to fight.

What Nafa's numbers also say, plainly, is that **the retail PSX market is 700k accounts and one commission-compressed revenue line.** A records app on that base is a genuinely useful tool and a genuinely small business. If the plan is "get acquired by a broker who wants retention", that is now a credible path with a named counterparty type. If the plan is "grow to millions of users", the market does not exist yet and the timeline is 2030+.

**The one thing to stop doing:** presenting Rahnuma as a would-be investment app. The differentiation is that it is *not* one — it is the receipt.

---

## Appendix · Source integrity

- Transcript derived from YouTube's **English original** auto-caption track (`en-orig`), 7,181 words, 66 min. Auto-captions garble names and rupee figures; every number above was cross-checked against **nafa.com.pk** and the App Store listing (commission 0.15%, Rs 1,000 minimum, Chase Securities as broker, polygotlabs as entity, waitlist in batches).
- Figures attributed to the guest (**700k accounts, 5,000 signups, 200–250M volume, 4,000 / 15–20k break-even users, 7M Binance users, the India account curve**) are **his claims on the record**, not verified statistics. They are reported as claims, not as facts.
- The India curve (16M 2010 → 32M 2019 → 160M 2025 → ~250M) is the **host's** figure, not the guest's.
- `SECP enables digital KYC through IBAN-based verification`, dated **11 July 2026**, is quoted as the host read it; the substantive claim — that broker/NCCPL policy still enforces the old documents — is the guest's report and is **not independently verified** in this document.
