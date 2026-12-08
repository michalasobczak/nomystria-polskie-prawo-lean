/-
Podstawy formalizacji strukturalnej ustaw (S004).

Każdy akt to stała `«du_RRRR_POZ».akt`, a każda jednostka redakcyjna
(artykuł, ustęp, paragraf, punkt, litera, tiret) to stała w przestrzeni
nazw aktu, np. `«du_2018_1540».«art_16».«ust_9».«pkt_2».«lit_a»`.
Odesłanie jest twierdzeniem o statusie jednostki docelowej, więc Lean
musi znaleźć jej stałą, a kernel sprawdza dowód `rfl`.
-/
import Lean

namespace Nomystria

/-- Status jednostki w tekście ujednoliconym. -/
inductive Status where
  /-- jednostka obowiązuje -/
  | obecna
  /-- „(uchylony)” w tekście -/
  | uchylona
  /-- jednostka pominięta w tekście ujednoliconym (np. przepisy zmieniające) -/
  | pominieta
  deriving DecidableEq, Repr

/-- Jednostka redakcyjna aktu: adres czytelny i status. -/
structure Jednostka where
  adres : String
  status : Status

/-- Akt w korpusie: adres ELI i tytuł. -/
structure Akt where
  eli : String
  tytul : String

open Lean Elab Command in
/-- `#brak n` przechodzi tylko wtedy, gdy w środowisku nie ma stałej `n`.
Służy do zapisania odesłania do jednostki, której w akcie docelowym nie ma. -/
elab "#brak " id:ident : command => do
  let n := id.getId
  if (← getEnv).contains n then
    throwError "odesłanie zapisane jako martwe, ale jednostka {n} istnieje"

end Nomystria
