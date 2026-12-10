# Nomystria — Polish statutes in Markdown and Lean

[Polski](README.md) · **English**

The Constitution of the Republic of Poland and all Polish statutes in force, as Markdown, together with their structure in Lean 4, where `lake build` checks every cross-reference between provisions.

> Only the texts published in the Journal of Laws (Dziennik Ustaw) are legally binding. This is not an official source of law.

## Why?

To find defects in the statutes in force that can be fixed by amending the law. There are two kinds of defects, and each needs a different tool:

- **Lean 4 checks the structure.** Does the provision a statute refers to exist and is it still in force? Are unit numbers unique? This can be checked mechanically, without exceptions, across the whole corpus at once.
- **AI analysis looks for deeper gaps.** A procedure that never ends, a duty no one is responsible for, provisions that cannot be applied in practice. Finding these requires understanding how the statute is meant to work. For every defect found, the analysis proposes the wording of an amendment.

## How does it work?

- **Lean 4:** every editorial unit (article, paragraph, point) becomes a Lean constant with its status, and every cross-reference becomes a theorem about its target. `lake build` verifies all of them. A reference to a repealed or non-existent provision is a *dead reference*, a candidate for a clean-up amendment.
- **AI analysis:** every hour a script takes the next statute, newest first, has Claude analyse it with a fixed prompt, checks every quotation against the statute text, saves the report and updates the results table. The findings have not been reviewed by a lawyer; they are material for review, not ready legislative proposals.

Every dead reference that Lean reports as certain has also been reviewed one by one: whether it is real, whether it matters in practice, and whether the official consolidated text published in the Journal of Laws agrees ([review, in Polish](lean/wyniki/martwe-odeslania-przeglad.md)).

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
