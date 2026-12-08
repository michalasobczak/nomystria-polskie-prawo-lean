-- Wygenerowane przez lean/generator/generuj_lean.py z lean/wyniki/edges.jsonl. Nie edytować ręcznie.
import Nomystria.Podstawy
import Nomystria.Akty.DU_1992_450
import Nomystria.Akty.DU_2017_8
import Nomystria.Akty.DU_2017_973
open Nomystria

example : Akt := «du_2017_8».akt
theorem «e0332360» : «du_2017_973».«art_3».«ust_1».status = .obecna := rfl
/-- DU/2017/973 art. 7 → art. 8: „art. 8 i art. 36 ust. 3” [poza listą] -/
theorem «e0332361» : «du_2017_973».«art_8».status = .pominieta := rfl
-- e0332362: DU/2017/973 art. 7 → art. 36 ust. 3: „art. 8 i art. 36 ust. 3” [watpliwe]
#brak «du_2017_973».«art_36».«ust_3»
example : Akt := «du_1992_450».akt
/-- DU/2017/973 art. 9 → art. 8: „art. 8” [poza listą] -/
theorem «e0332364» : «du_2017_973».«art_8».status = .pominieta := rfl
