# Real outreach targets — tailored emails (researched 2026-12-25 via arXiv API)

*These are real, currently-publishing researchers whose recent arXiv papers map directly onto your design's pillars. Each email references a specific paper so it can't be mistaken for mass spam. Verify each person's current affiliation/email from the paper before sending — never guess an address.*

**Honest expectation:** a high-school cold email gets a 10–30% reply rate even when well-targeted. Send 5–8, expect 1–3 replies. Prioritize whoever is geographically closest or most reachable. Do NOT send the same text to two people.

---

## Why these people (your design maps onto 4 live research fronts)

| Your pillar | Their recent paper (arXiv) | Why they fit |
|---|---|---|
| Jaynes-Cummings-Hubbard photonic lattice | 2606.02756 (Radulaski et al.) | JCH polariton hopping between cavities — literally your model |
| Erasure-biased code, ~40–50% threshold | 2610.01923 (Hanks, Kim, Leung et al.) | 50% interface-erasure threshold — your exact scaling claim |
| Erasure-dominated photonic decoding | 2611.13630 (Barter, Farrelly et al.) | PRISM decoder accurate to 50% of erasure threshold |
| Dual-rail erasure qubits | 2604.16292 (Hung, Levine, Painter et al.) | Dual-rail encoding → loss becomes heralded erasure |
| Emitter–cavity coupling at RT | 2506.01917 (Lange, Hood, Huang et al.) | Lifetime-limited emitters in a photonic crystal cavity |
| Room-T SiC color centers (memory) | 2612.27781 / 2512.02235 (Nishikawa, Mizuochi et al.) | RT spin coherence in SiC — your memory-layer option |
| RT single-photon source + SiN photonics | 2602.14736 (Baldazzi, Couteau, Pavesi et al.) | SiV nanodiamond on integrated SiN — your integration path |
| Erasure-qubit precision limits | 2603.11807 (Arieli, Retzker, Gefen) | Erasure detectability → relaxed limits; your budget reasoning |

---

## Tier 1 — most likely to reply (mid-career, exact intersection)

### 1. Marina Radulaski — UC Davis ECE, Associate Professor (JCH photonic lattices)  ✅ VERIFIED
**Email:** `mradulaski@ucdavis.edu`  ·  **Profile:** https://ece.ucdavis.edu/directory/marina-radulaski
**Paper to cite:** arXiv:2606.02756 (photonic JCH → lattice gauge theory, polariton hopping)

> **✅ Verified (2026-12-25) via the official UC Davis ECE directory + her profile page:** **Associate Professor, Dept. of Electrical and Computer Engineering, UC Davis**; email **`mradulaski@ucdavis.edu`**. (The earlier "UC Merced" was wrong; and `marinama@ethz.ch` on the paper belongs to co-author Marina Krstic Marinkovic, ETH Zürich — do NOT use it.)

> **Subject:** HS student's room-temperature JCH lattice — question about your polariton-hopping JCH work
>
> Dear Prof. Radulaski,
>
> I'm a high-school student independently working on a room-temperature, all-optical quantum lattice: a photonic-crystal cavity array where polaritonic excitations hop between sites (the Jaynes-Cummings-Hubbard model), protected by stacked spectral gaps so it needs no cryostat.
>
> Your paper on photonic analog simulation using the JCH model in the strong-coupling regime (arXiv:2606.02756) is exactly the model I'm building on — especially your mapping of polariton hopping between cavities. I've simulated the JCH Hamiltonian in QuTiP (blockade, band gaps, Mott plateaus) and validated the error-correction layer on IBM hardware; the code and draft are public.
>
> I'm preparing a paper and would value either a quick question about your JCH results, or — since I'm a first-time arXiv submitter — an endorsement. I've attached a 1-page summary and can run the simulations live (they take minutes).
>
> Thank you,
> Daniel Osinor Momoh · Abuja, Nigeria
> Code + paper: https://github.com/danielosinor123-gif/aircraft-schemes

### 2. Michael Hanks — Imperial College London, Blackett Laboratory (loss-tolerant photonic erasure)
**Paper to cite:** arXiv:2610.01923 (loss-tolerant distributed lattice surgery, 50% interface-erasure threshold)
**Email:** ⚠️ grab manually — see note (not auto-extractable here)

> **⚠️ Institution corrected (2026-12-25):** an earlier draft said "Xanadu / Waterloo" — that was wrong. arXiv:2610.01923 lists Hanks at **Blackett Laboratory, Imperial College London** (the whole author group is Imperial). His exact email can't be auto-extracted in this environment (Imperial's site is JS-rendered and every search engine is bot-blocked). **Get it in ~1 min in your browser:** Google `Michael Hanks Imperial College London Blackett` → open his `imperial.ac.uk/people/...` profile → his email + job title are listed. Set the salutation (Dr./Prof.) from his title.

> **Subject:** HS student — your 50% erasure-threshold result and my room-temperature photonic lattice
>
> Dear Dr. Hanks,
>
> I'm a high-school student working on a room-temperature, all-optical quantum lattice where photon loss is the dominant error — so I encode qubits as dual-rail polaritons and convert loss into heralded erasures, exactly the regime your loss-tolerant distributed lattice-surgery paper addresses (arXiv:2610.01923, with the 50% interface-erasure threshold).
>
> That 50% erasure threshold is the quantitative backbone of my design: it's why I use an erasure-biased surface code (d = 9–13 → ~10⁻⁷–10⁻¹⁰ logical error) instead of a Pauli code. I've validated the QEC pipeline on IBM hardware and simulated the physics in QuTiP.
>
> I'm preparing a paper and would be grateful for either a quick question about your erasure-threshold analysis or, as a first-time arXiv submitter, an endorsement. 1-page summary attached; happy to run the sims live.
>
> Thank you,
> Daniel Osinor Momoh · Abuja, Nigeria
> Code + paper: https://github.com/danielosinor123-gif/aircraft-schemes

### 3. Terry Farrelly — Durham University (erasure-dominated photonic decoding)
**Paper to cite:** arXiv:2611.13630 (PRISM ML decoder for erasure-dominated fusion-based photonic QC)

> **Subject:** HS student — erasure-dominated decoding (PRISM) and my photonic erasure lattice
>
> Dear Prof. Farrelly,
>
> I'm a high-school student researching a room-temperature, all-optical quantum lattice in which photon loss dominates, so the whole architecture is erasure-biased. Your PRISM decoder paper (arXiv:2611.13630) — a transformer decoder that stays accurate at erasure rates up to 50% of threshold for fusion-based photonic computing — is directly relevant to how I plan to decode my erasure-biased surface code.
>
> I've simulated the blockade/band-gap physics in QuTiP and validated measurement-based computation on IBM hardware. I'm preparing a paper and would value either a short question about erasure-dominated decoding or, as a first-time arXiv submitter, an endorsement. 1-page summary attached; I can run the simulations live.
>
> Thank you,
> Daniel Osinor Momoh · Abuja, Nigeria
> Code + paper: https://github.com/danielosinor123-gif/aircraft-schemes

### 4. Harry Levine — Stony Brook University (dual-rail erasure qubits)
**Paper to cite:** arXiv:2604.16292 (symmetrically-coupled dual-rail erasure detection)

> **Subject:** HS student — dual-rail erasure qubits and my room-temperature dual-rail polariton lattice
>
> Dear Dr. Levine,
>
> I'm a high-school student working on a room-temperature, all-optical quantum lattice. My qubits are dual-rail polaritons so that photon loss becomes a heralded erasure — the same erasure-conversion idea as your symmetrically-coupled dual-rail erasure-detection work (arXiv:2604.16292).
>
> Your result of fast, low-dephasing single-shot erasure detection is what convinced me dual-rail encoding is the right choice for a loss-dominated architecture. I've simulated the lattice physics in QuTiP and validated the QEC/MBQC layers on IBM hardware, and I'm preparing a paper.
>
> As a first-time arXiv submitter I'd be grateful for an endorsement, or even a quick question about your erasure-detection fidelities. 1-page summary attached; happy to run the sims live.
>
> Thank you,
> Daniel Osinor Momoh · Abuja, Nigeria
> Code + paper: https://github.com/danielosinor123-gif/aircraft-schemes

---

## Tier 2 — strong fit (emitter/integration side)

### 5. Jonathan D. Hood (and Libai Huang) — cavity QED with molecular defects
**Paper to cite:** arXiv:2506.01917 (lifetime-limited emitters tuned into collective resonance in a photonic crystal cavity)

> **Subject:** HS student — lifetime-limited emitters in a photonic crystal cavity
>
> Dear Dr. Hood,
>
> I'm a high-school student building a room-temperature, all-optical quantum lattice from photonic-crystal cavities coupled to single emitters. Your paper on bringing lifetime-limited emitters into collective resonance in an integrated photonic cavity (arXiv:2506.01917) speaks directly to the emitter–cavity coupling problem I'm trying to solve at 300 K, where phonon broadening is the main obstacle.
>
> I've simulated the Jaynes-Cummings-Hubbard lattice in QuTiP and validated the error-correction layer on IBM hardware. I'm preparing a paper and would value either a question about your spectral-tuning method or, as a first-time arXiv submitter, an endorsement. 1-page summary attached; I can run the simulations live.
>
> Thank you,
> Daniel Osinor Momoh · Abuja, Nigeria
> Code + paper: https://github.com/danielosinor123-gif/aircraft-schemes

### 6. Norikazu Mizuochi / Tetsuri Nishikawa — room-temperature SiC color centers
**Papers to cite:** arXiv:2612.27781 and 2512.02235 (RT V2 silicon vacancies in 4H-SiC)

> **Subject:** HS student — room-temperature SiC color centers for a no-cryostat quantum lattice
>
> Dear Prof. Mizuochi,
>
> I'm a high-school student designing a room-temperature, all-optical quantum lattice that needs no cryostat. For the spin-memory layer I'm considering silicon-vacancy centers in 4H-SiC precisely because of their room-temperature spin coherence — your work on room-temperature V2 silicon vacancies in isotopically purified SiC (arXiv:2612.27781 and 2512.02235) is the measured evidence that this is viable.
>
> I've simulated the photonic-lattice physics in QuTiP and validated the error-correction layer on IBM hardware. I'm preparing a paper and would be grateful for a question about room-temperature SiC linewidths, or — as a first-time arXiv submitter — an endorsement. 1-page summary attached; I can run the simulations live.
>
> Thank you,
> Daniel Osinor Momoh · Abuja, Nigeria
> Code + paper: https://github.com/danielosinor123-gif/aircraft-schemes

### 7. Lorenzo Pavesi (and Christophe Couteau) — RT single-photon source in SiN photonics
**Paper to cite:** arXiv:2602.14736 (SiV nanodiamond single-photon source on integrated SiN)

> **Subject:** HS student — room-temperature single-photon source in SiN for a photonic lattice
>
> Dear Prof. Pavesi,
>
> I'm a high-school student working on a room-temperature, all-optical quantum lattice built from silicon-nitride photonics and solid-state emitters. Your coupled photonic quantum memristor fed by a room-temperature silicon-vacancy single-photon source in a nanodiamond on a SiN circuit (arXiv:2602.14736) is close to the integration I'm proposing: a room-temperature color-center source coupled to an integrated photonic lattice.
>
> I've simulated the Jaynes-Cummings-Hubbard physics in QuTiP and validated the computation layer on IBM hardware. I'm preparing a paper and would value either a question about your SiV–SiN integration or, as a first-time arXiv submitter, an endorsement. 1-page summary attached; I can run the simulations live.
>
> Thank you,
> Daniel Osinor Momoh · Abuja, Nigeria
> Code + paper: https://github.com/danielosinor123-gif/aircraft-schemes

### 8. Alex Retzker — Hebrew University (erasure-qubit limits)
**Paper to cite:** arXiv:2603.11807 (optimal metrology with erasure qubits)

> **Subject:** HS student — erasure-qubit precision limits and my erasure-biased lattice
>
> Dear Prof. Retzker,
>
> I'm a high-school student working on a room-temperature, all-optical quantum lattice in which photon loss is converted to heralded erasures, so the architecture is erasure-biased throughout. Your paper on optimal metrology protocols with erasure qubits (arXiv:2603.11807) — showing how erasure detectability relaxes precision limits — is directly relevant to how I reason about the erasure threshold in my noise budget.
>
> I've simulated the lattice physics in QuTiP and validated the error-correction layer on IBM hardware. I'm preparing a paper and would be grateful for either a short question or, as a first-time arXiv submitter, an endorsement. 1-page summary attached; I can run the simulations live.
>
> Thank you,
> Daniel Osinor Momoh · Abuja, Nigeria
> Code + paper: https://github.com/danielosinor123-gif/aircraft-schemes

---

## Stretch targets (senior — low reply probability, but the papers are the field's anchors)

- **Irfan Siddiqi** (UC Berkeley) — dual-rail erasure qubits, arXiv:2610.10432. Open with: "Your dynamically-protected dual-rail erasure qubit (2610.10432) is the erasure-conversion result my whole budget builds on…"
- **Dapeng Yu / Yuan Xu** (Shenzhen Univ.) — biased-erasure cavity qubit, arXiv:2601.21616 (erasure bias >265). Open with: "Your biased-erasure cavity qubit with >265 erasure bias (2601.21616)…"
- **Oskar Painter** (Caltech) — dual-rail / all-to-all erasure, arXiv:2611.01180.

These are long shots from a cold email, but if one replies it's a career-making endorsement. Send only after Tier 1/2, and keep them to 3 sentences.

---

## How to find each person's email (do NOT guess)

> **Why manual:** in the agent environment every search engine (Bing, DuckDuckGo, Brave, Ecosia, Mojeek, Startpage, Google Scholar) is bot-blocked and the built-in web search is disabled, so emails can't be auto-extracted reliably. Do these 30-second steps in your own browser. **Never send to a guessed or unverified address.**

0. **Fastest — the paper's PDF footnote:** open the arXiv abstract → click "View PDF" → the first page's author footnote / `*thanks:` line or the `Correspondence` line usually gives the corresponding author's email + current affiliation. (For 2606.02756 the only printed email is a co-author's, so you must confirm Radulaski's separately.)
1. **Open the arXiv abstract page** (e.g. arxiv.org/abs/2606.02756) → the PDF's first page or the published journal version usually lists the **corresponding author's email**.
2. **University faculty directory:** search "[full name] [institution] email" — most faculty pages list it.
3. **Google Scholar / ResearchGate profile:** often shows the institutional email.
4. **Lab group page:** senior PIs list contact info there.
5. If you genuinely can't find an email, use the department's contact form or skip that person — never send to a guessed address.

## Rules before you hit send

- **Verify the affiliation** from the paper (people move; the arXiv entry lists current affiliations).
- **One person per email** — never BCC a list, never reuse the text.
- **Attach the 1-page summary** (`00_READ_ME_FIRST.md`) every time.
- **Send from a professional address** (school or clean personal — not a nickname).
- **Follow up once** after ~1 week, then stop (see `outreach-emails.md`, Email 5).
- **Log who you emailed and when** — don't double-contact the same person.

## Suggested order

1. Today: your own teacher (JEI submitter — see `outreach-emails.md` Email 3).
2. Then Tier 1 (#1–4) — one every day or two, not all at once.
3. Then Tier 2 (#5–8).
4. Stretch only if Tier 1/2 are silent after a week.
