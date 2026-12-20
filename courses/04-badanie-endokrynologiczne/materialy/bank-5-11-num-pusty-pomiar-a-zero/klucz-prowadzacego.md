# 5.11. DICOM SR NUM: klucz i rubryka (8 pkt)

| Kryterium | Oczekiwana odpowiedź | Punkty |
|---|---|---:|
| A: wartość | „0 mm”. Jest wartość liczbowa w przekazanym elemencie wraz z jednostką. | 1 |
| B: brak | „Brak wartości: pomiar nieudany” lub równoważny komunikat. | 1 |
| Różnica | A zawiera obserwowany wynik liczbowy; B zawiera wyjaśnienie braku wyniku, nie zero. | 1 |
| C | Przy pustej sekwencji wartości brakuje wymaganego kwalifikatora. | 1 |
| Obecność typu 2 | Brak pola nie jest pustą sekwencją. Typ 2 wymaga obecności atrybutu, choć w ramach tego makra sekwencja może mieć 0 elementów. | 1 |
| Brak jednostki | W pustej sekwencji B nie przekazano jednostki wyniku; nie należy przypisywać B jednostki z A ani uzupełniać liczby. | 1 |
| Reguła szablonu | Szablon raportu może żądać elementu pomiarowego; trzeba sprawdzić konkretny szablon. | 1 |
| Granica oceny | Omawiana tabela sprawdza tylko fragment makra, nie pełny dokument ani znaczenie kliniczne. | 1 |

Dopuść czytelne równoważne komunikaty. Nie uznawaj wstawienia 0 zamiast braku ani nie traktuj kwalifikatora jako zastępczej jednostki.

[Źródło: DICOM PS3.3, tabela C.18.1-1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.html#sect_C.18.1) · [DICOM PS3.16, CID 42](https://dicom.nema.org/medical/dicom/current/output/chtml/part16/sect_CID_42.html).
