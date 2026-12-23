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

The findings are then checked twice:

- **Cross-check (Gemini 4 Neon).** A second model judges each finding blind, using the text of the statute ([S013](specs/S013-weryfikacja-krzyzowa-gemini.md)).
- **Final review (Claude Opus 5.6, Mistral Large 4 and GPT-6.3 Astra).** One model per statute searches the whole corpus and decides whether the finding is valid, whether another statute already closes the gap, and whether it is worth the legislator's time. It also sees the Gemini verdict and assesses it ([S018](specs/S018-kontrola-koncowa.md)).

## Results so far

**Structure:** 515 references to repealed or non-existent provisions, in 204 statutes, confirmed independently by Claude and GPT ([S007](specs/S007-niezalezna-weryfikacja-S006.md)).

**Content:** all 1176 statutes have been analysed. The analysis reported 2990 findings in 986 statutes, and Gemini confirmed 2876 of them (96%). The final review, completed on 2026-12-22, was much more selective:

| Decision | Findings | Share | Meaning |
| --- | ---: | ---: | --- |
| **worth considering** | **1474** | 49% | valid, of high (50) or medium (1424) importance; in 772 statutes |
| minor | 1381 | 46% | valid, but of low importance |
| rejected | 76 | 3% | not a real defect, or already covered by another provision |
| to be checked | 59 | 2% | depends on an act or ruling outside the corpus |

Full list: [summary of the final review](analizy/kontrola/zestawienie.md) (in Polish).

## What the courts say

**The administrative courts addressed 8 of the 20 findings checked and fully resolved none.** This is the result of a pilot ([S019](specs/S019-orzecznictwo-NSA-WSA.md)) completed on 2026-12-23. It covered findings of high importance whose provisions are cited most often by the Supreme Administrative Court (NSA) and the regional administrative courts (WSA).

| Assessment | Findings |
| --- | ---: |
| confirmed by the courts | 4 |
| partly resolved | 4 |
| resolved | 0 |
| conflicting rulings | 0 |
| no ruling on this defect | 12 |

**Conclusions:**

- **Case law does not replace amending the statute.** None of the 20 findings leaves the list. Four were lowered from high to medium importance.
- **Rulings improve the descriptions.** In 10 of the 20 findings they revealed an inaccuracy.
- **The search pays off where courts cite a provision often.** With at least 150 rulings, a relevant one was found for 8 of 13 findings; with fewer, for none of 7.
- **Extending the review makes sense for about 333 more findings,** the estimated number above that threshold. No decision has been made yet.

The rulings end on 2025-03-05 and do not include the ordinary courts. The model read 12 rulings per finding, so "no ruling" does not prove that none exists. Details: [report](analizy/orzecznictwo/raport.md) (in Polish).

## What comes next

Work on the substance of the provisions proceeds in four steps, in this order:

1. **Identifying phrases (done).** A catalogue of the recurring phrases by which statutes signal what a provision is (a duty, a definition, a sanction) and what it is made of (a condition, a deadline, a reference).
2. **Classification.** Assigning a type to every provision, based on the phrases it contains and its place in the statute.
3. **Trees.** Building a tree of each statute in which every provision carries its type and its relations to other provisions.
4. **Norms.** Only then, an attempt to express the norms themselves: who must or may do what, under which conditions and with what consequences.

Each step depends on the previous one, so norms are the last step and not the starting point.

## Status of the results

None of the results has been reviewed by a lawyer. They are material for further review, not ready legislative proposals. The method, the prompts and every result are public, so each finding can be checked against its sources and the whole process can be repeated.

The final review has known limits:

- It did not cover case law or regulations, so courts may already have settled some of the findings. Only 20 have been checked against rulings so far.
- The models are not equally strict. On the same statutes, GPT and Mistral chose "worth considering" more often than Claude, so the list may be too long.
- How consistent the decisions are when repeated has not been measured.

## Repository

The repository contains the statute texts and their metadata in [`dane/`](dane/), the Lean project and its results in [`lean/`](lean/), one analysis report per statute in [`analizy/`](analizy/), the cross-check verdicts in [`analizy/weryfikacja/`](analizy/weryfikacja/), the final review in [`analizy/kontrola/`](analizy/kontrola/), the catalogue of phrases in [`katalog-pojec/`](katalog-pojec/), the analysis prompt in [`prompty/`](prompty/), the scripts in [`narzedzia/`](narzedzia/), and a specification of every change in [`specs/`](specs/), with delivered changes listed in the [CHANGELOG](CHANGELOG.md). All files, code identifiers and reports are in Polish; the detailed results and the table of all analyses are in the [Polish README](README.md).

## License

Code and prompts are released under the [MIT](LICENSE) licence. The statute texts are not subject to copyright under Polish law; the Markdown conversion, the index and the generated Lean files and results are released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Analyses, specifications and documentation are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
