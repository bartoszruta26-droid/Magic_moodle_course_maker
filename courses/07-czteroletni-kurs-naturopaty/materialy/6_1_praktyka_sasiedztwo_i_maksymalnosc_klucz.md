# 6.1. Klucz: sąsiedztwo i maksymalność

## Stacja A

1. U i V niezależne; W niezależny; R ma konflikt 2–3.
2. U: niewybrane 1 ma sąsiada 2, 3 ma 2 lub 4, 5 ma 4. V: 2 ma 1 lub 3, 4 ma 3 lub 5. Oba są maksymalne.
3. Do (1) można pojedynczo dołączyć 3,4 lub 5, ale nie 2. To świadectwo niemaksymalności W. Należy dodatkowo sprawdzić konflikty między nowymi polami.
4. Każdy z trzech bloków wymusza wybór najwyżej jednego. α≤3; V ma 3 pola i brak konfliktu, zatem α=3. U ma 2 i jest maksymalny, lecz nie największy.
5. Kolejność 2,4,1,3,5: przyjmujemy 2 i 4, odrzucamy 1 z powodu 2, 3 z powodu 2 lub 4, 5 z powodu 4. Druga kolejność: przyjmujemy 1,3,5, odrzucamy 2 przez 1/3 i 4 przez 3/5. Wyniki to U i V.
6. U nie dopuszcza dołączenia pola bez zmiany wyborów, ale V zawiera więcej pól. Największa liczebność 3 wymaga także górnego ograniczenia, nie samego sprawdzenia sąsiadów.

## Stacja B

1. (H) jest niezależny, bo ma jedno pole. Wszystkie A,B,C,D mają wybranego sąsiada H, więc układ jest maksymalny.
2. W B zestaw A,B,C,D jest niezależny. Rozłączne bloki (H,A), (B), (C), (D) dają ograniczenie 4, które konstrukcja osiąga. α=4.
3. W B' A–B staje się konfliktem. Dwa największe układy to (A,C,D) i (B,C,D).
4. W bloku H,A,B są wszystkie trzy krawędzie H–A,H–B,A–B; można wybrać najwyżej jedno pole. Z dwoma singletonami α≤3, a obie konstrukcje mają trzy pola. α=3.
5. H jako pierwsze wyklucza wszystkie skrajne znaki w B i B', pozostaje (H). W drugiej kolejności B': A przyjęte, B odrzucone przez A, C i D przyjęte, H odrzucone przez A/C/D. Wynik największy (A,C,D).
6. Inna kolejność tej samej planszy zmienia otrzymany układ, nie definicję α. Dodanie krawędzi zmienia zbiór konfiguracji niezależnych i w tym przypadku zmniejsza największą liczebność z 4 do 3.

## Stacja C

1. (1,3) i (1,4) są niezależne, ale (1,3,4) nie jest, bo istnieje krawędź 3–4. Oddzielny brak konfliktu z 1 nie wyklucza konfliktu pomiędzy nowymi polami.
2. Po 1 przyjmujemy 3, odrzucamy 4 przez 3, 2 przez 1/3, przyjmujemy 5, odrzucamy 6 przez 5. Koniec (1,3,5) maksymalny.
3. Po 1 przyjmujemy 4, odrzucamy 3 przez 4, 2 przez 1, 5 przez 4, przyjmujemy 6. Koniec (1,4,6); inny zestaw, ta sama liczebność 3.
4. Wszystkie wskazane pary są krawędziami i tworzą rozłączne bloki. α≤3, oba zestawy są niezależne o 3 polach, więc największe.
5. W C' krawędź 3–4 nie istnieje, więc (1,3,4) jest niezależny i można dołożyć 6, nie ma połączenia 6 z żadnym z nich. Bloki zawierają krawędzie 1–2 i 4–5 oraz singletony 3,6. Ograniczenie 4 osiąga (1,3,4,6); α=4.
6. Oddzielne sprawdzenie wobec starego układu może nie obejmować konfliktu pomiędzy nowymi polami. W C właśnie 3–4 wyklucza łączny wybór. W C' usunięto krawędź i zmienił się zbiór możliwych konfiguracji, nie tylko porządek ich rozpatrywania.

## Stacja D

| Zestaw | D0 | D1 |
|---|---|---|
| X=(B,D) | niezależny, maksymalny, największy | konflikt B–D |
| Y=(A,C) | niezależny, maksymalny, największy | niezależny, maksymalny, największy |
| Z=(B) | niezależny, nie maksymalny ani największy | niezależny, nie maksymalny ani największy |

1. D0: A–B,C–D. D1: te same plus B–D. Y jest niezależny w obu. X niezależny tylko w D0.
2. Y: niewybrane B ma A, D ma C. Nie potrzebujemy informacji o B–D, bo oba są niewybrane.
3. Bloki (A,B), (C,D) wymuszają najwyżej po jednym polu. Konstrukcja Y ma dwa pola w obu planszach, α=2 w obu. Dodanie krawędzi nie zawsze zmniejsza α.
4. Dla Z=(B) w D0 można pojedynczo dołożyć C lub D, nie A. W D1 tylko C, bo B–D jest krawędzią.
5. Pierwsze zdanie prawdziwe w podanym zbiorze dwóch kompletacji. Drugie fałszywe: X jest największy w D0 i nie jest nawet niezależny w D1. Stabilność wartości 2 nie oznacza identyczności wszystkich optymalnych zestawów.
6. Tabela pokazuje zakres wniosków. Możemy dowieść α i własności Y w obu alternatywach, nie możemy bez statusu B–D potwierdzić X jako niezależnego w rzeczywiście zamierzonej kompletacji.

## Rubryka samooceny, bez punktów

| Umiejętność | Samodzielnie | Po przykładzie | Wracam do teorii |
|---|---|---|---|
| Rozpoznaję konflikt i jego brak | A1 i C1 | W | 2.1 |
| Wskazuję wybranego sąsiada każdego niewybranego | A2 i B1 | C2 | 2.2 |
| Rozróżniam maksymalność i największą liczebność | B2–4 | A4 | 2.3 |
| Rozumiem kolejność i jednoczesność | C2–6 | A5 | 2.4 |
| Nie przenoszę dowodu poza określony zakres danych | D1–6 | B3 | 2.1–2.3 |

Wybierz jeden układ końcowy, który błędnie uznałeś za największy, i rozdziel dowód maksymalności od dowodu liczebności. Jeżeli nie popełniłeś tego błędu, porównaj X i Y w D. Zapisz uzasadnienie, jakiej informacji potrzebujesz do oceny określonego zbioru, a jakiej do oceny największej liczebności. To samokontrola rozumowania na fikcyjnej tablicy, nie ocena kompetencji zawodowych, osób ani organizmów.
