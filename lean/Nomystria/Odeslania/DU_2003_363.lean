-- Wygenerowane przez lean/generator/generuj_lean.py z lean/wyniki/edges.jsonl. Nie edytować ręcznie.
import Nomystria.Podstawy
import Nomystria.Akty.DU_1964_296
import Nomystria.Akty.DU_2003_363
open Nomystria

-- e0136676: DU/2003/363 art. 9 ust. 3 → art. 9 § 4 pkt 5: „§ 4 pkt 5” [watpliwe]
#brak «du_2003_363».«art_9».«par_4».«pkt_5»
example : Jednostka := «du_2003_363».«art_9»
-- e0136677: DU/2003/363 art. 10 ust. 2 → art. 62613 § 2: „art. 62613 § 2 ustawy z dnia 17 listopada 1964 r. – Kodeks postępowania cywilnego” [watpliwe]
#brak «du_1964_296».«art_62613».«par_2»
theorem «e0136678» : «du_2003_363».«art_10».«ust_3».status = .obecna := rfl
theorem «e0136679» : «du_2003_363».«art_12».«ust_1».status = .obecna := rfl
theorem «e0136680» : «du_2003_363».«art_15».«ust_2».status = .obecna := rfl
theorem «e0136681» : «du_2003_363».«art_18».«ust_1».status = .obecna := rfl
theorem «e0136713» : «du_2003_363».«art_23».status = .obecna := rfl
theorem «e0136714» : «du_2003_363».«art_24».status = .obecna := rfl
example : Akt := «du_2003_363».akt
theorem «e0136716» : «du_2003_363».«art_24».«pkt_7».status = .obecna := rfl
