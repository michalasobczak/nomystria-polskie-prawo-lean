<p align="center">
  <a href="dane/indeks.csv"><img alt="law: Polish Constitution + 1176 statutes" src="https://img.shields.io/badge/law-Polish%20Constitution%20%2B%201176%20statutes-dc143c?style=for-the-badge"></a>
  <a href="specs/S003-przebieg-analiz.md"><img alt="statute analysis: Claude" src="https://img.shields.io/badge/statute%20analysis-Claude-d97757?style=for-the-badge"></a>
  <a href="specs/S007-niezalezna-weryfikacja-S006.md"><img alt="reference check: GPT" src="https://img.shields.io/badge/reference%20check-GPT-10a37f?style=for-the-badge"></a>
  <a href="specs/S013-weryfikacja-krzyzowa-gemini.md"><img alt="analysis check: Gemini" src="https://img.shields.io/badge/analysis%20check-Gemini-4285f4?style=for-the-badge"></a>
  <img alt="LegalTech" src="https://img.shields.io/badge/LegalTech-1f6feb?style=for-the-badge">
  <a href="https://isap.sejm.gov.pl"><img alt="source: ISAP · Sejm ELI API" src="https://img.shields.io/badge/source-ISAP%20%C2%B7%20Sejm%20ELI%20API-6e7781?style=for-the-badge"></a>
  <a href="CHANGELOG.md"><img alt="snapshot: 2026-11-05" src="https://img.shields.io/badge/snapshot-2026--11--05-6e7781?style=for-the-badge"></a>
</p>

# NOMYSTRIA

**Automated analysis of Polish law using AI**

[Polski](README.md) · **English**

> Only the texts published in the Journal of Laws (Dziennik Ustaw) are legally binding. This is not an official source of law.

## What it does

Nomystria looks for defects in the Polish statutes in force that could be removed by amending the law. It works on the Constitution and every statute currently in force, converted from the official PDFs into plain text, and it approaches them in two different ways.

## Structure check (Lean 4)

The first is a check of structure. Every article, paragraph and point of every statute, together with every cross-reference between them, is recorded in Lean 4 and checked in a single run. This shows where a statute refers to a provision that has been repealed or never existed, and where numbering is duplicated. Each such finding is then reviewed in the context of the statute, and the reviews are cross-checked by a second, independent model.

Lean, as used here, is not a formalisation of the law. It holds the structure of the acts and checks its consistency, which could equally be done with other tools, and what Lean does here could likewise be achieved by other means. It does not encode the substance of provisions: duties, conditions, deadlines or procedures. Attempts to formalise that substance, whether automatically or by hand, in Lean or in a domain-specific language, are still ahead of us, and their feasibility is being assessed.

## Content analysis (AI)

The second is an analysis of content. Statute by statute, Claude reads the text as a legislative drafter would and looks for places where the statute does not work as it assumes: a procedure with no end, a duty with no one responsible for it, two provisions that exclude each other, a deadline after which nothing is said to happen. Before reporting a defect it has to quote the provisions word for word, check the general rules that may already solve the problem, and try to argue the defect away. Every defect that survives comes with the proposed wording of an amendment and its justification.

## What comes next

Work on the substance of the provisions proceeds in four steps, in this order:

1. **Identifying phrases (in progress).** A catalogue of the recurring phrases by which statutes signal what a provision is (a duty, a definition, a sanction) and what it is made of (a condition, a deadline, a reference).
2. **Classification.** Assigning a type to every provision, based on the phrases it contains and its place in the statute.
3. **Trees.** Building a tree of each statute in which every provision carries its type and its relations to other provisions.
4. **Norms.** Only then, an attempt to express the norms themselves: who must or may do what, under which conditions and with what consequences.

Each step depends on the previous one, so norms are the last step and not the starting point.

## Status of the results

None of the results has been reviewed by a lawyer. They are material for further review, not ready legislative proposals. The method, the prompts and every result are public, so each finding can be checked against its sources and the whole process can be repeated.

## Repository

The repository contains the statute texts and their metadata in [`dane/`](dane/), the Lean project and its results in [`lean/`](lean/), one analysis report per statute in [`analizy/`](analizy/), the analysis prompt in [`prompty/`](prompty/), the scripts in [`narzedzia/`](narzedzia/), and a specification of every change in [`specs/`](specs/), with delivered changes listed in the [CHANGELOG](CHANGELOG.md). All files, code identifiers and reports are in Polish; results, examples and the current table of analyses are in the [Polish README](README.md).

## License

Code and prompts are released under the [MIT](LICENSE) licence. The statute texts are not subject to copyright under Polish law; the Markdown conversion, the index and the generated Lean files and results are released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Analyses, specifications and documentation are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
