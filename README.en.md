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

> Only the texts published in the Journal of Laws (Dziennik Ustaw) are legally binding. This is not an official source of law.

Nomystria looks for defects in the Polish statutes in force that could be removed by amending the law. It works on the Constitution and every statute currently in force, converted from the official PDFs into plain text, and it approaches them in two different ways.

The first is a check of structure. Every article, paragraph and point of every statute, together with every cross-reference between them, is recorded in Lean 4 and checked in a single run. This shows where a statute refers to a provision that has been repealed or never existed, and where numbering is duplicated. Each such finding is then reviewed in the context of the statute, and the reviews are cross-checked by a second, independent model.

Lean, as used here, is not a formalisation of the law. It holds the structure of the acts and checks its consistency, which could equally be done with other tools, and what Lean does here could likewise be achieved by other means. It does not encode the substance of provisions: duties, conditions, deadlines or procedures. Attempts to formalise that substance, whether automatically or by hand, in Lean or in a domain-specific language, are still ahead of us, and their feasibility is being assessed.

The second is an analysis of content. Statute by statute, Claude reads the text as a legislative drafter would and looks for places where the statute does not work as it assumes: a procedure with no end, a duty with no one responsible for it, two provisions that exclude each other, a deadline after which nothing is said to happen. Before reporting a defect it has to quote the provisions word for word, check the general rules that may already solve the problem, and try to argue the defect away. Every defect that survives comes with the proposed wording of an amendment and its justification.

None of the results has been reviewed by a lawyer. They are material for further review, not ready legislative proposals. The method, the prompts and every result are public, so each finding can be checked against its sources and the whole process can be repeated.

The repository contains the statute texts and their metadata in [`dane/`](dane/), the Lean project and its results in [`lean/`](lean/), one analysis report per statute in [`analizy/`](analizy/), the analysis prompt in [`prompty/`](prompty/), the scripts in [`narzedzia/`](narzedzia/), and a specification of every change in [`specs/`](specs/), with delivered changes listed in the [CHANGELOG](CHANGELOG.md). All files, code identifiers and reports are in Polish; results, examples and the current table of analyses are in the [Polish README](README.md).

## License

Code and prompts are released under the [MIT](LICENSE) licence. The statute texts are not subject to copyright under Polish law; the Markdown conversion, the index and the generated Lean files and results are released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Analyses, specifications and documentation are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
