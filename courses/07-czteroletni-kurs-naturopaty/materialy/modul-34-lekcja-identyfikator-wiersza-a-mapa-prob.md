# Moduł 34. Numer wiersza nie zastępuje udokumentowanej tożsamości próbki

**Cel:** uczestnik potrafi połączyć wyniki dwóch odczytów wyłącznie wtedy, gdy istnieje wiarygodne powiązanie oznaczeń. Ćwiczenie można wykonać z papierowymi kartonikami; nie dotyczy prawdziwych próbek.

## Teoria

Każdy wiersz arkusza może mieć niepowtarzalny numer techniczny. Taki klucz pozwala odróżniać wiersze, ale nie mówi sam, który kartonik był mierzony. Dwa arkusze mogą numerować wiersze niezależnie. Potwierdzony rejestr powiązań oznaczeń, uwzględniający źródło arkusza, pozwala wskazać tę samą próbę. Brak lub konflikt rejestru nie pozwala zastąpić identyfikacji zgadywaniem.

W bazie danych klucz główny identyfikuje wiersz, a klucz obcy może wymusić odwołanie do istniejącego rekordu. Takie ograniczenia wspierają kontrolę spójności, lecz nie gwarantują poprawności faktycznego oznaczenia próbki.

## Przykład rozwiązany

Arkusz A zawiera wiersze 1 (kartonik K, wynik 7) i 2 (L, wynik 11). Arkusz B zawiera wiersze 1 (L, wynik 14) i 2 (K, wynik 9). Rejestr sprawdzono na obu kartonikach. Połączenie po numerze wiersza dawałoby 14−7=7 oraz 9−11=−2. Rzeczywiste pary według rejestru dają K: 9−7=2, L: 14−11=3. Średnia obu zestawów jest akurat taka sama (2,5), ale poszczególne różnice i liczba prób z poprawą są inne. Równa średnia nie weryfikuje powiązania.

## Ćwiczenie samodzielne

Z dwóch arkuszy odczytano:

| Numer wiersza A | Wynik (j.u.) | Numer wiersza B | Wynik (j.u.) |
|---|---:|---|---:|
| 1 | 12 | 1 | 7 |
| 2 | 5 | 2 | 15 |
| 3 | 8 | 3 | 19 |

Sprawdzony rejestr podaje A1→B2 i A2→B1. Dla A3 rejestr jest sprzeczny: istnieją dwa nieuzgodnione wpisy, B2 i B3. Nie poprawiaj go samodzielnie.

1. Wskaż zweryfikowane pary i oblicz różnice B−A.
2. Ile wynosi średnia zmiana wśród potwierdzonych par i jaki odsetek pierwszego arkusza można na razie zestawić?
3. Oblicz średnią, którą dałoby automatyczne parowanie po numerach wierszy. Co jest błędnego w tym wyniku?
4. Zaproponuj sposób sprawdzenia rejestru na fikcyjnych papierowych kartonikach. Jak opisać A3 do czasu wyjaśnienia?

## Odpowiedź i uzasadnienie

1. A1→B2: 15−12=3; A2→B1: 7−5=2.
2. (3+2)/2=2,5 j.u. Pokrycie 2/3≈66,7%.
3. Po numerze wiersza: −5, 10, 11; średnia 16/3≈5,33. Nie są to trzy potwierdzone różnice, a trzeciej pary nie wolno dopisać tylko dlatego, że B3 pozostaje wolne.
4. Porównać pierwotne etykiety, zapis kolejności kartoników i rejestr obu odczytów. W razie niemożności uzgodnienia: „A3 niesparowane, tożsamość nierozstrzygnięta”. Nie usuwać pierwotnych wpisów ani nie przypisywać średniej wszystkim trzem kartonikom.

Ćwiczenie uczy jakości dokumentacji i arytmetyki; nie zastępuje procedur laboratoryjnych, nie wymaga materiału biologicznego ani decyzji klinicznych.

Źródło techniczne: [PostgreSQL 17, Constraints, §§5.5.4–5.5.5](https://www.postgresql.org/docs/17/ddl-constraints.html) – różnica między kluczem identyfikującym wiersz a regułą odwołania do rekordu.
