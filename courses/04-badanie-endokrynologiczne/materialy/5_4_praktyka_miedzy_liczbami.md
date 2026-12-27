# 5.4 — Między dwiema liczbami: estymata a nowa obserwacja

**Powiązanie z tematem:** 5.4, Tomografia komputerowa (TK) w endokrynologii. Rozwijamy wyłącznie kompetencję wstępną czytania tabel i opisów przekształcenia informacji, w szczególności odróżniania wartości pierwotnej od pochodnej. Nie używamy rzeczywistych zdjęć, danych, oprogramowania, urządzeń, parametrów medycznych ani procedur badań. Nie jest to instrukcja przetwarzania obrazów klinicznych, oceny obrazowania, rozpoznania ani leczenia. Wszystkie liczby odnoszą się do wymyślonych kart w katalogu drukarni i nie mają żadnych jednostek fizycznych.

## 🎯 Cel dydaktyczny

Uczestnik potrafi w neutralnym modelu papierowym odróżnić wartość przypisaną do istniejącej kartki od wartości obliczonej między kartkami, porównać dwie proste konwencje interpolacji, rozpoznać dane poza zakresem znanych pól, odróżnić liczbę od kodu kategorii i wskazać, kiedy gęstszy zapis nie zwiększa liczby niezależnych informacji. Zamiast nazywać każdy nowy wynik obserwacją, opisuje jego pochodzenie. Jest to warsztat przygotowujący do krytycznego czytania opisu informacji, a nie do podejmowania jakiejkolwiek decyzji klinicznej.

## 📖 Pojęcia

W fikcyjnej drukarni katalog kart ma zapisane numery pozycji 0, 4 i 8. Każda zawiera arbitralną wartość liczbową określającą wzór katalogu. Pozycja o numerze 2 nie istnieje w pierwotnej kolekcji. Możemy zdefiniować regułę, według której obliczymy nową wartość dla pustego miejsca na papierowej osi. Taka wartość ma charakter pochodny. Nie odkrywa, co byłoby wpisane na nieistniejącej karcie, lecz wynika z założonej reguły i danych, które pochodzą z rzeczywiście dostępnych kart w naszym fikcyjnym modelu.

**Najbliższy sąsiad** w ćwiczeniu oznacza skopiowanie liczby z kartki o najmniejszej odległości od rozważanej pozycji. Jeżeli pozycja jest dokładnie w połowie, występuje remis; wcześniej ustalona reguła może wybrać lewą lub prawą, ale bez tej reguły nie wydajemy jednoznacznego wyniku. **Interpolacja liniowa** polega na umownym ułożeniu prostej pomiędzy dwoma znanymi punktami; liczbę w wybranym miejscu wyznacza jej położenie na tej prostej. Jeżeli odległość od lewego końca stanowi jedną czwartą całego odcinka, do liczby lewej dodajemy jedną czwartą różnicy pomiędzy prawą i lewą. Gdy oba końce są znane, obie metody mają charakter jawnych reguł przekształcania. Nie stanowią dodatkowego źródła wiedzy o obiekcie.

Przyjęte tu arbitralne liczby mogą być traktowane jako ilości w modelu matematycznym. Kody umowne, na przykład oznaczenie A zapisane cyfrą 2 i B cyfrą 8, nie muszą mieć takiej interpretacji. Wynika to nie z kształtu cyfr, lecz z tego, co uznaliśmy za znaczenie zapisu. Jeżeli połowa między 2 a 8 daje 5, to nie tworzy automatycznie nowej kategorii. Należy odróżniać warunek matematycznej obliczalności od warunku znaczeniowego. 

Interpolacja dotyczy miejsca między znanymi punktami. W miejscach poza obszarem, w którym dysponujemy dwiema otaczającymi kartami, zastosowanie podobnego wzoru stanowi już inne założenie o dalszym przebiegu, zwane ekstrapolacją. W naszych zadaniach nie stosujemy takiego przedłużenia. Podajemy „poza zakresem modelu”, gdy brakuje otaczających danych. Takie podejście chroni przed wpisaniem liczby, która mogłaby wyglądać identycznie jak wartość źródłowa.

![Cztery karty: źródła, najbliższa wartość, odcinek liniowy i granica](5_4_praktyka_miedzy_liczbami.svg)

```mermaid
flowchart TD
 A[Znane kartki] --> B{Pozycja istnieje}
 B -->|Tak| C[Wartość źródłowa]
 B -->|Nie| D{Między znanymi kartkami}
 D -->|Nie| E[Poza zakresem]
 D -->|Tak| F[Wynik wybranej konwencji]
 F --> G[Jawnie oznacz pochodzenie]
```

Alternatywa: najpierw sprawdź obecność pierwotnej kartki. Jeżeli brak i pozycja leży pomiędzy znanymi wartościami, wyliczony wynik oznacz jako pochodny, wymieniając konwencję. Poza zakresem nie dopisuj liczby. [Pakiet H5P](../h5p/5_4_praktyka_miedzy_liczbami.h5p) przedstawia cztery fazy z animacją. Wszystkie kroki mają odpowiedniki tekstowe; nie potwierdzono importu ani renderu na Moodle.

## ✅ Rozwiązany przykład

| Pozycja | 0 | 4 | 8 |
|---|---:|---:|---:|
| Wartość zapisana | 2 | 10 | 6 |

Rozważ pozycje 1, 2 i 3. W każdym przypadku otaczają je źródłowe kartki 0 i 4. Dla metody najbliższej, pozycja 1 ma bliżej do 0, więc uzyskuje umowną wartość 2. Pozycja 2 jest w połowie: przy wcześniej zadeklarowanym wyborze lewej kartki dostanie 2, a przy wyborze prawej 10. Pozycja 3 ma bliżej do 4, więc otrzymuje 10. W metodzie liniowej pozycja 1 znajduje się w ćwierci odcinka: wartość 2 + 1/4 × 8 = 4. Analogicznie pozycje 2 i 3 dają 6 i 8. Poniżej porównanie:

| Nowa pozycja | Najbliższa, remis w lewo | Liniowa | Status |
|---|---:|---:|---|
| 1 | 2 | 4 | pochodna |
| 2 | 2 | 6 | pochodna |
| 3 | 10 | 8 | pochodna |

Nie uznajemy jednego wyniku za rzetelniejszy wyłącznie dlatego, że zmienia się płynniej. To dwa różne założenia dotyczące zapisu, nie dwa nowe źródła. Pozycja 9 pozostaje poza zdefiniowanym zakresem. Pozycje 0, 4 i 8 są oryginalnymi kartkami; nie zastępujemy ich sztucznie obliczonym wierszem. 

## 📝 Praca samodzielna — sześć stacji

Każde zadanie wykonaj na kartce, bez programu. Obok każdej liczby zaznacz literę O, jeśli pochodzi z oryginalnej kartki, P, jeśli jest pochodna, albo znak „?” dla nieustalonego pola. Każda reguła obowiązuje tylko w podanym zadaniu. Po zakończeniu porównaj odpowiedzi z kluczem, przy czym ważne jest nie tylko otrzymanie liczby, lecz również jej poprawne opisanie.

### 1. Odstęp nie wyznacza niezależnej informacji

Drukarnia posiada kartkę przy pozycji 0 z wartością 4 oraz kartkę przy pozycji 6 z wartością 16. Wyznacz metodą liniową wartości dla pozycji 1, 2, 3, 4 i 5. Ponownie wykonaj porównanie metodą najbliższego sąsiada, przyjmując, że w remisie wygrywa kartka po prawej. Umieść wszystkie pozycje w jednej tabeli, wyraźnie zaznaczając źródłowe końce. Ustal, ile informacji pochodzi z oryginalnych kart, a ile nowych wartości jest wynikiem reguły. Czy fakt, że w wersji liniowej wszystkie pośrednie liczby są różne, dowodzi, że dysponujesz pięcioma nowymi kartkami? Podaj podpis, który wykluczy taką interpretację.

### 2. Nierówne odległości

Na papierowej osi mamy (0, 1), (2, 7), (8, 13). Oblicz liniowe wartości przy pozycjach 1, 3 i 5. Następnie dla każdej wybierz wartość najbliższą; jeżeli jest remis, wybierz lewą. Porównaj pozycję 1 z pozycją 5: obie leżą w połowie swojego właściwego odcinka, ale pozycja 3 znajduje się dużo bliżej jednej z nich. Nie używaj jednej wielkości kroku w obu przedziałach. Napisz, dlaczego proste uśrednianie sąsiadów zawsze po połowie nie daje odpowiedzi dla każdej pozycji. Zaznacz, że wynik przy pozycji 3 wynika z innego względnego położenia niż przy 5. Wszystkie otrzymane liczby są konwencją zapisu, nie zmierzoną własnością.

### 3. Wartość liczbowa a kod

Na karcie katalogowej symbol kształtu A zapisano cyfrą 2, a symbol B cyfrą 8. Przy pozycji 0 jest A, przy 4 jest B. Grafik chce w połowie odcinka wpisać symbol 5. Wyjaśnij, dlaczego średnia arytmetyczna kodów nie tworzy nowego symbolu, jeśli słownik go nie przewiduje. Porównaj tę sytuację z osobną papierową tabelą wartości liczbowych (0,2), (4,8), gdzie reguła liniowa jest zdefiniowana. Ułóż dwie odrębne noty katalogowe; w pierwszej podaj wynik tylko wtedy, gdy ustalono regułę wyboru kategorii, w drugiej oblicz liczbę. Zaproponuj alternatywną legendę, gdzie A ma kod 20, a B kod 80. Czy zmiana kodów modyfikuje tożsamość obu symboli? Poprzyj odpowiedź argumentem.

### 4. Dwa różne modele źródłowe

Dwie hipotetyczne kolekcje mają te same kartki końcowe (0,2) i (8,10). W modelu K kartka środkowa miałaby wartość 6; w modelu L mogłaby mieć 12. Żadnej z tych pośrednich kartek nie dostarczono. Oblicz wartość wynikającą z liniowej konwencji między znanymi końcami. Wyjaśnij, czy zgodność tej wartości z przewidywaniem K jest dowodem, że K odtwarza rzeczywistość. Zapisz alternatywny hipotetyczny przebieg, który nie jest linią, ale zachowuje końce. Napisz, jaka dodatkowa informacja pozwoliłaby w papierowej grze rozstrzygnąć, co znajduje się w pośrednim miejscu. Rozróżnij wynik reguły i wiedzę o rzeczywistym źródle w granicach fikcyjnego świata.

### 5. Ponowne przekształcenie

Z dwóch kartek (0,0) i (4,8) za pomocą reguły liniowej uzyskano kartkę pochodną przy pozycji 2 z wartością 4. Kolejny redaktor używa jej razem z oryginalną kartką 4 do wyliczenia liczby dla pozycji 3. Oblicz wynik. Podaj wynik bezpośrednio z oryginalnych końców i porównaj. Czy dwa zgodne obliczenia są dwiema niezależnymi obserwacjami? Narysuj ciąg pochodzenia obliczonych liczb. Następnie, w odrębnym hipotetycznym wariancie, redaktor popełnia pomyłkę i na pochodnej karcie 2 zapisuje wartość 6. Oblicz, jaki wynik uzyska teraz przy pozycji 3. Wskaż, skąd powstała różnica, bez przypisywania intencji redaktorowi.

### 6. Brak i sprawozdanie

Katalog zawiera pozycję 2 z wartością 6 i pozycję 6 z wartością 14; pozycja 8 jest wspomniana, lecz zapis wartości zaginął. Oblicz liniową wartość przy pozycji 4. Czy możesz według naszej zdefiniowanej reguły podać wartość przy pozycji 7? Wypisz co jest znane, czego brakuje, a co zależy od konwencji. Przedstaw fikcyjnemu odbiorcy dwuzdaniowy podpis pod tabelą, który nie miesza oryginalnych kartek z pochodnymi opisami. Jeżeli ktoś podał liczbę 16 przy pozycji 7, wyjaśnij, jakie dodatkowe założenie mógł przyjąć, ale nie odtwarzaj utraconego źródła jako faktu. Wskaż, dlaczego brak pola nie jest liczbą zero.

## 🌍 Źródła i multimedia

- UC Berkeley, [CS184/284A: Texture, Spring 2024](https://cs184.eecs.berkeley.edu/sp24/lecture/5-49/texture), EN, akademicki materiał o interpolacji w grafice.
- MathWorks, [Interpolation methods](https://www.mathworks.com/help/curvefit/interpolation-methods.html), EN, źródło opisujące różnice metod; nie używano programu i nie stosowano porad do obrazowania.
- Dr Mike Pound, [Resizing Images, Computerphile](https://www.youtube.com/watch?v=AqscP7rc8_M), Wielka Brytania, EN, około 2016, objaśnienie najbliższego sąsiada i biliniowej interpolacji.
- Universitat Politècnica de València, [Fases del proceso de corrección geométrica](https://www.youtube.com/watch?v=02sEf1EPsJ4), Hiszpania, ES, około 2016, kontekst różnych reguł tworzenia wartości pochodnych.
- NPTEL, [Digital Image Processing — Interpolation and Resampling](https://www.nptel.ac.in/courses/117105079/lesson/106698), Indie, EN, wykład instytucjonalny, dokładna data publikacji nieustalona.

Sprawdzono publiczne strony, tytuły i opisy, nie pełne odtworzenie i nie możliwość ponownego użycia nagrań. Podano odnośniki, bez kopiowania grafik, dźwięku, filmów i bez stosowania materiałów do technik klinicznych. Wszystkie modele na tej stronie są oryginalne. [Klucz](5_4_praktyka_miedzy_liczbami_klucz.md) i [samosprawdzenie](5_4_praktyka_miedzy_liczbami_samosprawdzenie.md) są osobnymi dokumentami nieocenianymi.