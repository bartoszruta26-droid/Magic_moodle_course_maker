# Zadanie oceniane: dwie próby, reguła „lub” i reguła „oraz”

**Cel:** policzyć czułość i swoistość dwóch reguł łączenia wyników na tych samych fikcyjnych kartach, bez liczenia jakiejkolwiek karty dwa razy.

## Teoria i przykład

W tym ćwiczeniu odniesienie mówi, czy karta ma umowną cechę. **Czułość** to odsetek kart z cechą uznanych przez regułę za dodatnie. **Swoistość** to odsetek kart bez cechy uznanych za ujemne. Przy regule „A lub B” wystarczy jeden wynik dodatni; gdy oba są dodatnie, nadal liczymy jedną kartę. Przy regule „A oraz B” dodatnie muszą być oba wyniki.

Przykład: wśród czterech kart z cechą jedna ma dwa dodatnie wyniki, dwie mają tylko A dodatnie, a jedna ma oba ujemne. Czułość „lub” wynosi 3/4, a „oraz” 1/4. Z tych czterech kart nie policzymy swoistości, bo nie ma wśród nich kart bez cechy.

## Zastosuj samodzielnie

Wszystkie liczby pochodzą z fikcyjnego zestawu. Każda karta występuje w jednej kolumnie.

| Wynik odniesienia | Obie próby dodatnie | Tylko A dodatnia | Tylko B dodatnia | Obie ujemne |
| --- | ---: | ---: | ---: | ---: |
| Cecha obecna | 4 | 3 | 2 | 1 |
| Cecha nieobecna | 1 | 2 | 1 | 6 |

1. Dla każdej reguły policz dodatnie wyniki wśród kart z cechą i ujemne wśród kart bez cechy.
2. Oblicz czułość i swoistość obu reguł. Pokaż liczniki i mianowniki.
3. Która reguła pomija mniej kart z cechą i o ile? Która daje mniej fałszywych alarmów i o ile?
4. Dlaczego nie można na tej podstawie wybrać reguły dla rzeczywistego badania?

## Klucz dla prowadzącego

- **„Lub”:** 4 + 3 + 2 = 9 dodatnich z cechą; 6 ujemnych bez cechy. Czułość **9/10 = 90%**, swoistość **6/10 = 60%**.
- **„Oraz”:** 4 dodatnie z cechą; 2 + 1 + 6 = 9 ujemnych bez cechy. Czułość **4/10 = 40%**, swoistość **9/10 = 90%**.
- „Lub” pomija 1 kartę zamiast 6, czyli o 5 mniej. „Oraz” daje 1 fałszywy alarm zamiast 4, czyli o 3 mniej.
- To fikcyjny zestaw, nie walidacja dla ludzi. Dobór reguły zależy od zastosowania, dowodów dla danej populacji i skutków obu rodzajów błędu. Większa czułość tutaj nie rozstrzyga, która reguła jest lepsza.

**Ocena (8 pkt):** po 1 pkt za każdą z czterech miar z poprawnym mianownikiem, 1 pkt za poprawne rozliczenie wspólnych wyników bez dublowania kart, po 1 pkt za porównanie pominięć i fałszywych alarmów, 1 pkt za uzasadnienie granicy wniosku.

[Program: moduł 104](../course.md) · [FDA: raportowanie czułości i swoistości względem metody odniesienia](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda).
