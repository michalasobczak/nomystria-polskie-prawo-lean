<p align="center">
  <a href="dane/indeks.csv"><img alt="law: Polish Constitution + 1176 statutes" src="https://img.shields.io/badge/law-Polish%20Constitution%20%2B%201176%20statutes-dc143c?style=for-the-badge"></a>
  <a href="specs/S003-przebieg-analiz.md"><img alt="AI analysis: Claude Opus" src="https://img.shields.io/badge/AI%20analysis-Claude%20Opus-d97757?style=for-the-badge"></a>
  <a href="specs/S007-niezalezna-weryfikacja-S006.md"><img alt="verification: GPT-6.2" src="https://img.shields.io/badge/verification-GPT--6.2-10a37f?style=for-the-badge"></a>
  <a href="specs/S005-weryfikacja-krzyzowa.md"><img alt="planned: Claude Fable · Gemini 4 Neon" src="https://img.shields.io/badge/planned-Claude%20Fable%20%C2%B7%20Gemini%204%20Neon-4285f4?style=for-the-badge"></a>
  <img alt="LegalTech" src="https://img.shields.io/badge/LegalTech-1f6feb?style=for-the-badge">
  <a href="https://isap.sejm.gov.pl"><img alt="source: ISAP · Sejm ELI API" src="https://img.shields.io/badge/source-ISAP%20%C2%B7%20Sejm%20ELI%20API-6e7781?style=for-the-badge"></a>
  <a href="CHANGELOG.md"><img alt="snapshot: 2026-11-05" src="https://img.shields.io/badge/snapshot-2026--11--05-6e7781?style=for-the-badge"></a>
</p>

# Nomystria — automated analysis of Polish law using AI

[Polski](README.md) · **English**

Automated analysis of the Constitution of the Republic of Poland and 1,176 statutes: Lean 4 checks cross-reference structure, Claude analyses statute content, and GPT independently verifies the cross-reference review. Corpus snapshot: 2026-11-05; S007 verification: 2026-12-10.

> Only the texts published in the Journal of Laws (Dziennik Ustaw) are legally binding. This is not an official source of law.

## Why?

To find defects in the statutes in force that can be fixed by amending the law. There are two kinds of defects, and each needs a different tool:

- **Lean 4 checks the structure.** Does the provision a statute refers to exist and is it still in force? Are unit numbers unique? This can be checked mechanically, without exceptions, across the whole corpus at once.
- **AI analysis looks for deeper gaps.** A procedure that never ends, a duty no one is responsible for, provisions that cannot be applied in practice. Finding these requires understanding how the statute is meant to work. For every defect found, the analysis proposes the wording of an amendment.

**Lean, as used here, is not a formalisation of the law.** It stores the structure of the acts (editorial units and cross-references) and checks its consistency. This is a structural check that could also be done with other tools, and what Lean does here could likewise be achieved by other means. Lean does not encode the substance of provisions: duties, conditions, deadlines or procedures. Attempts to formalise that substance, whether automatically or by hand, in Lean or in a domain-specific language (DSL), are still ahead of us; their feasibility is being assessed.

## How does it work?

- **Lean 4:** every editorial unit (article, paragraph, point) becomes a Lean constant with its status, and every cross-reference becomes a theorem about its target. `lake build` verifies the extracted references against that index. References to repealed or non-existent targets need further review to establish whether an amendment is appropriate.
- **AI analysis:** every hour a script takes the next statute, newest first, has Claude analyse it with a fixed prompt, checks every quotation against the statute text, saves the report and updates the results table. The findings have not been reviewed by a lawyer; they are material for review, not ready legislative proposals.

## Independently verified cross-reference results

**Claude and GPT independently confirmed 515 correctly addressed references to repealed or non-existent targets across 204 statutes**, from 585 initial findings ([Claude review, S006](specs/S006-przeglad-martwych-odeslan.md); [GPT audit, S007](specs/S007-niezalezna-weryfikacja-S006.md)).

| Specification / review | Result | Count |
| --- | --- | ---: |
| [S006](specs/S006-przeglad-martwych-odeslan.md) — Claude | Findings judged correct, including corrected addresses | **522 / 585 (89.23%)** |
| [S006](specs/S006-przeglad-martwych-odeslan.md) — Claude | Of these, in substantive provisions | **212 across 109 statutes** |
| [S006](specs/S006-przeglad-martwych-odeslan.md) — Claude | Of these, historical / no practical effect | **310** |
| [S007](specs/S007-niezalezna-weryfikacja-S006.md) — GPT | Correct target address, agreeing with Claude's positive S006 assessment | **515 / 585 (88.03%)** |
| [S007](specs/S007-niezalezna-weryfikacja-S006.md) — GPT | Of these, in S006's substantive-provision category | **208 across 107 statutes** |
| [S007](specs/S007-niezalezna-weryfikacja-S006.md) — GPT | Of these, in S006's historical / no-practical-effect category | **307** |
| [S007](specs/S007-niezalezna-weryfikacja-S006.md) — GPT | Wrong extracted address; the actual target is dead after manual correction | **7** |
| [S006](specs/S006-przeglad-martwych-odeslan.md) + [S007](specs/S007-niezalezna-weryfikacja-S006.md) — Claude and GPT | False alarms confirmed in both reviews | **63** |

The earlier **89.23% (522/585)** includes the seven manually corrected addresses. **88.03%** measures the precision of the original addresses. Deduplicating identical source–target pairs gives 506/575 = **88.00%**. These figures describe this findings list; they do not measure how many of all legal defects were detected.

The verification used official consolidated texts published in the Journal of Laws (PDF), updated consolidated texts maintained by the Sejm (PDF), original-version ELI HTML, and PDFs of specific amending statutes. HTML checked context in the original wording; later repeals were checked in newer texts and amendments. Each record states its available evidence. Not every finding has confirmation in every format, and the sources share the same publisher. The audit applies to the frozen S006 corpus.

The **515 confirmed findings concern structure**. The 208/307 split retains S006's categories after removing wrong addresses. Historical references can remain necessary for past events, so these numbers do not establish 515 legislative defects requiring amendment. The results have not been reviewed by a lawyer. See the [GPT audit and confirmed list](lean/wyniki/s007/audyt-gpt.md) and [all 585 decisions with sources](lean/wyniki/s007/audyt-gpt.json).

**S008 reviewed the 12,868 uncertain findings.** All 6,186 items outside a seven-rule filter were checked against ELI texts: 1,017 are real dead references, 187 of them in substantive provisions across 94 statutes. A fresh sample of the 6,682 filtered items found none (upper bound 5.6%). A blind second review of 309 items agreed on 306 (kappa 0.97). See [S008](specs/S008-przeglad-watpliwych-odeslan.md) and the [list of substantive findings](lean/wyniki/s008/trafne_merytoryczne.md).

Results, examples and the up-to-date table of analyses are in the [Polish README](README.md).

## What is in the repository?

- [`dane/`](dane/): texts of the Constitution and the statutes in Markdown, plus [`indeks.csv`](dane/indeks.csv) with metadata. Source: ISAP, downloaded through the Sejm ELI API and converted from PDF.
- [`lean/`](lean/): the Lean 4 project, its generator and the results (dead references, duplicate unit numbers).
- [`analizy/`](analizy/): AI analysis reports, one per statute.
- [`prompty/`](prompty/): the analysis prompt.
- [`narzedzia/`](narzedzia/): the script that runs the hourly analyses.
- [`specs/`](specs/): specifications of every change; delivered changes are in the [CHANGELOG](CHANGELOG.md).

All files, code identifiers and reports are in Polish.

## License

- Code and prompts (`lean/generator/`, the Lean definitions in `lean/Nomystria.lean` and `lean/Nomystria/Podstawy.lean`, `narzedzia/`, `prompty/`): [MIT](LICENSE).
- The texts of the statutes in `dane/` are not subject to copyright (Article 4(1) of the Polish Copyright Act). The Markdown conversion, `dane/indeks.csv` and the generated files in `lean/Nomystria/Akty/`, `lean/Nomystria/Odeslania/` and `lean/wyniki/`: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- Analyses in `analizy/`, specifications in `specs/` and the documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
