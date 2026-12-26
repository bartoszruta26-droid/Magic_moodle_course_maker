# 5.8. 🧩 Pracownia formująca: dwie etykiety, dwie składowe i niejednoznaczność rozdzielenia

**Powiązanie programowe:** moduł 5, temat 5.8 „Badania densytometryczne (DXA/DEXA)”. Kompetencja pomocnicza: zrozumienie, że dwie różne reprezentacje ilości mogą identyfikować składowe w określonym modelu, lecz sama liczba zapisów i nawet jednoznaczność algebraiczna nie gwarantują niezależności lub stabilności wyniku. Ćwiczenie jest wyłącznie abstrakcyjną arytmetyką na papierowych kartach punktowych. Nie przedstawia sposobu wykonania, rekonstrukcji ani interpretacji rzeczywistego badania DXA, nie wykorzystuje współczynników fizycznych, parametrów urządzeń, jednostek medycznych, danych klinicznych, anatomii, ekspozycji czy kryteriów diagnostycznych. Nie wolno przenosić tabel i operacji na pracę ze sprzętem lub na decyzje medyczne.

**Czas:** 155 minut, w tym 115 minut samodzielnych pracowni. Nieoceniane, bez progu zaliczenia; do nauki indywidualnej. Potrzebujesz kartki, ołówka, opcjonalnie kalkulatora. Odpowiedzi i rubryka samooceny: [klucz](5_8_praktyka_dwie_etykiety_skladowe_klucz.md). Samosprawdzenie: [12 pytań](5_8_praktyka_dwie_etykiety_skladowe.gift). Nie wykonujemy żadnych rzeczywistych pomiarów, operujemy wyłącznie na już wydrukowanych fikcyjnych liczbach.

## 🎯 Cel dydaktyczny

Uczestnik odróżnia jedną sumę punktów od szczegółowej zawartości dwóch kategorii, czyta współczynniki przypisane składowym, odtwarza rozwiązanie układu prostych równań z dwiema niewiadomymi na kartach, odróżnia niezależne warunki od wielokrotności jednej etykiety, rozpoznaje sprzeczne wartości, ocenia wpływ niewielkiej zmiany zapisu na wynik matematyczny oraz wyraża ograniczenia w sposób, który nie przypisuje modelowi niewykazanej zgodności z rzeczywistością.

W kursie obrazowania warto odróżnić rezultat jednej reprezentacji od informacji dostępnej w kilku reprezentacjach. Nie każda druga liczba wnosi nową informację; nie każda para liczb daje jednoznaczny opis składowych, a nie każda jednoznaczna para jest odporna na błąd danych lub założeń. Poniżej poznajemy te trzy odrębne właściwości w zabawkowym modelu matematycznym. Szczegóły metody medycznej wykraczają poza zakres tej pracowni. Nie używamy jej do kalibracji, rekonstrukcji sygnałów, kontroli jakości rzeczywistych aparatów ani ustalania rodzaju badania.

Mamy dwie kategorie papierowych żetonów, X oraz Y, których liczba jest nieujemna. Dwie drukowane etykiety U oraz V przypisują kategoriom punkty według jawnych reguł. Etykieta U=aX+bY, V=cX+dY. Litery a,b,c,d oznaczają arbitralnie wymyślone liczby punktów za jeden żeton; nie reprezentują cech tkanek, absorpcji, energii, promieniowania ani żadnych danych z aparatury. W zadaniach przyjmujemy jawne założenie o całkowitej liczbie żetonów, a nie rzeczywistych wielkościach.

Jeżeli znamy tylko U, różne pary X i Y mogą dać tę samą etykietę. Druga etykieta może ograniczyć zbiór możliwości. Wartości zapisane na obu etykietach mogą też nie być zgodne z zadanymi regułami. Jeżeli U i V różnią się tylko wspólnym współczynnikiem (np. druga reguła jest dokładnie dwukrotnością pierwszej), nie zyskujemy nowego kryterium rozdzielania X od Y. Jeżeli prawa strona jednej etykiety nie respektuje tego współczynnika, para zapisów może być sprzeczna. 

Dla dwóch liniowych warunków w liczbach rzeczywistych OpenStax opisuje trzy sytuacje: jedno rozwiązanie, brak rozwiązań albo nieskończenie wiele rozwiązań. W pracowni dodatkowo ograniczamy liczbę żetonów do liczb całkowitych nieujemnych, więc zbiór matematycznych rozwiązań może zostać zawężony; zależny układ nie musi dawać nieskończenie wielu dopuszczalnych papierowych kombinacji. Przykład: X+Y=3 ma nieskończenie wiele rozwiązań rzeczywistych, ale cztery przy ograniczeniu do liczb całkowitych nieujemnych.

Wyznacznik ad−bc można wykorzystywać jako prosty znak niezależności dwóch liniowych warunków. Niezerowy wyznacznik zapewnia jedno rozwiązanie w liczbach rzeczywistych dla każdej pary prawych stron, nie gwarantuje jednak, że obie liczby są nieujemne i całkowite. Sam wyznacznik bez uwzględnienia skali współczynników nie jest uniwersalną miarą odporności na błędy. W naszej pracowni tę ostatnią cechę oceniamy wyłącznie porównaniem dwóch konkretnych kart i ich zmian. To ilustracja matematyczna, nie walidacja metody medycznej.

| Warstwa | Pytanie | Przykładowy błąd |
|---|---|---|
| reguły | ile punktów za X i Y na każdej karcie? | pomylenie etykiet |
| identyfikowalność | czy drugi warunek wnosi nowe ograniczenie? | uznanie wielokrotności za niezależny warunek |
| dopuszczalność | czy wynik spełnia oba równania i dziedzinę? | przyjęcie ujemnej liczby żetonów |
| wrażliwość | czy zmiana jednej liczby silnie zmienia rozwiązanie? | uznanie jednego rozwiązania za zawsze stabilne |

### 🔎 Rozwiązany przykład

W grze A etykieta U liczy U=X+Y, a V=2X+Y. Wydrukowano U=8,V=11. Z drugiego równania odejmujemy pierwsze, otrzymując X=3. Następnie Y=5. Sprawdzamy podstawieniem: 3+5=8 i 2·3+5=11. Oba warunki są spełnione, liczby nieujemne i całkowite. Bez V można by rozważyć dziewięć par X/Y sumujących się do 8.

W grze B przy tym samym U=8 zastosowano V=2X+2Y. Wydruk V=16 jest zgodny z pierwszym warunkiem, ale nie rozdziela X i Y: nadal istnieje dziewięć dopuszczalnych par. Wydruk V=15 nie jest zgodny: przy każdym X,Y spełniającym U=8 druga reguła daje 16. Nie wybieramy zatem „najbliższej” kombinacji bez jawnej nowej definicji zadania.

W grze C wyraźnie inne reguły przypisują tym samym kategoriom inne punkty, dlatego tych samych etykiet U/V nie można przenosić automatycznie między grami. Trzy wnioski mają różną treść: jednoznaczne X/Y w zdefiniowanym modelu; brak rozdzielenia, mimo zgodnych etykiet; sprzeczność etykiet z regułami. Żaden nie jest oceną kliniczną ani dowodem działania metody obrazowej.

![Schemat czterech warstw: reguły, warunki, rozwiązanie, wrażliwość](../assets/5_8_praktyka_dwie_etykiety_skladowe.svg)

Autorska infografika. [H5P cztery warstwy rozdzielenia](../h5p/5_8_praktyka_cztery_warstwy_rozdzielenia.h5p), rzeczywisty pakiet treści zweryfikowany statycznie, bez importu do Moodle.

```mermaid
flowchart TD
 A[Odczytaj dwie drukowane reguły] --> B[Porównaj ich współczynniki]
 B --> C{Czy drugi warunek jest wielokrotnością?}
 C -->|Tak| D[Sprawdź zgodność etykiet i możliwe pary]
 C -->|Nie| E[Rozwiąż układ papierowy]
 E --> F[Sprawdź dziedzinę i oba warunki]
 D --> F
 F --> G[Opisz niejednoznaczność albo wynik warunkowy]
```

Alternatywa: najpierw ustalamy obie reguły; sprawdzamy, czy są wielokrotnościami. W razie niezależności rozwiązujemy układ, w razie zależności porównujemy możliwe pary. Każdorazowo sprawdzamy dziedzinę i zgodność z oboma wydrukami, a na końcu zapisujemy ograniczenie modelu.

## 📝 Pracownia 1. Dwie karty w jednej grze (20 min)

Gra A znana z przykładu: U=X+Y, V=2X+Y. X,Y to nieujemne całkowite liczby żetonów papierowych. Rozwiąż cztery przypadki.

| karta | U | V |
|---|---:|---:|
| A1 | 6 | 9 |
| A2 | 10 | 14 |
| A3 | 7 | 7 |
| A4 | 4 | 10 |

A. Odejmij poprawnie równania i wyznacz X, potem Y. Każdy wynik sprawdź przez podstawienie obu reguł. Nie pomijaj A4: jeśli rozwiązanie wymaga liczby ujemnej, zapisz odrębnie formalne rozwiązanie w liczbach całkowitych i brak dopuszczalnej pary w grze.
B. Dla A1 porównaj zbiór możliwych par tylko przy U=6 ze zbiorem po dodaniu V=9. Wypisz wszystkie siedem par przy pierwszym warunku i wskaż, która pozostaje po drugim.
C. Dla A3 wyjaśnij różnicę między X=0 jako odtworzonym wynikiem z równań a brakującą etykietą V. Jeżeli V nie jest wydrukowane, czy można automatycznie wpisać zero dla X? Pokaż dwie możliwe pary przy U=7.
D. Ułóż zdanie warunkowe o każdej z czterech kart: „przy regułach gry A i podanym zapisie...” oraz wskaż, co znaczy ujemna liczba Y. Nie nazywaj jej wartością biologiczną albo wynikiem medycznym; jest sygnałem niedopuszczalności wobec definicji żetonów.

## 📝 Pracownia 2. Zależne reguły i sprzeczne etykiety (25 min)

Gra B stosuje U=X+Y, V=3X+3Y, a każda karta dotyczy innego niezależnego zestawu żetonów.

| karta | U | V |
|---|---:|---:|
| B1 | 4 | 12 |
| B2 | 4 | 11 |
| B3 | 0 | 0 |
| B4 | 5 | 15 |

1. Sprawdź, czy V jest wielokrotnością U na podstawie samych reguł. Oblicz wyznacznik. Dla każdej karty sprawdź zgodność wartości.
2. Dla B1 wypisz wszystkie dopuszczalne kombinacje. Dla B2 uzasadnij brak rozwiązania bez wybierania jednej najbliższej pary. Dla B3 zwróć uwagę, że zależny układ może mieć dokładnie jedną dopuszczalną kombinację w dziedzinie nieujemnych żetonów. Wyjaśnij tę szczególną sytuację.
3. Dla B4 podaj sześć dopuszczalnych par. W dodatkowym wariancie arkusz zawiera nową etykietę W=X+2Y z wydrukiem W=8. Rozwiąż B4+W i sprawdź trzy warunki. Czy nowa etykieta wnosi inne ograniczenie? 
4. Jeśli zamiast W=X+2Y nowa karta miałaby regułę W=5X+5Y oraz wartość 25, co zmieniłoby się w zbiorze dopuszczalnych par? Opisz to bez mylenia liczby zapisów z liczebnością możliwości.
5. Przygotuj tabelę wyników z osobnymi kolumnami „niezależność warunków”, „zgodność zapisów”, „liczba dopuszczalnych par”. Rozróżnij cechy układu i cechy konkretnych etykiet.

## 📝 Pracownia 3. Wrażliwość w dwóch konkretnych grach (25 min)

Dla porównania stosujemy dwie różne zabawkowe gry. X,Y oznaczają papierowe jednostki, tym razem mogą być wartościami rzeczywistymi nieujemnymi; nie są pomiarami.

- Gra S: U=X+Y, V=2X+Y.
- Gra T: U=X+Y, V=11X+10Y.

W obu grach prawdziwa w modelu para to X=3,Y=5. Oblicz etykiety i sprawdź, że każde równanie ma inne współczynniki. Zauważ, że wyznaczniki obu układów są takie same (−1), mimo różnej skali współczynników.

A. Zmień tylko zapis U o +0,1 jednostki papierowej, pozostaw V zgodne z pierwotną parą. Dla S i T wyznacz nowe rozwiązania i różnicę X/Y względem (3,5). Sprawdź oba równania po transformacji.
B. Zmień tylko zapis V o +0,1 przy pierwotnym U, oddzielnie w każdej grze. Porównaj zmianę X/Y. Wyjaśnij, dlaczego wrażliwość zależy od tego, którą etykietę zmieniamy i w jakiej skali.
C. Zmień w obu grach U o −0,1, V bez zmian. Oblicz kierunek różnic. Czy znak zmiany w obu składowych jest identyczny? Porównaj wielkość zmiany w obu grach.
D. Ułóż tabelę porównawczą: gra, etykieta zmieniona, różnica X, różnica Y. Nie uznawaj współczynników tych gier za instrukcję projektowania czegokolwiek fizycznego. Wyjaśnij jedynie, dlaczego jednoznaczność i stabilność rozdzielenia są odrębnymi cechami modelu.
E. Wskaż, czy można stwierdzić, że gra S zawsze jest „lepsza” od T: dane pokazują konkretne zabawkowe perturbacje w jednostkach punktowych, nie miarę dla dowolnych zmian i skali. Zapisz warunki, pod którymi sformułowana obserwacja jest prawdziwa.

## 📝 Pracownia 4. Inna wersja reguł, te same liczby (20 min)

Karty W1 i W2 mają wydruk U=8,V=11. Wersja reguły A stosuje U=X+Y,V=2X+Y. Wersja reguły C stosuje U=X+Y,V=X+2Y. Każda liczba żetonów jest całkowita i nieujemna.

1. Wyznacz pary X/Y w obu wersjach. Czy odpowiadają sobie po zamianie X i Y? Sprawdź, które wartości pozostają niezmienne między wersjami, a które nie.
2. Otrzymujesz kartę W3, na której U i V podano tak samo, ale nie zapisano wersji reguły. Dopuszczono tylko A i C. Wypisz dwa możliwe rozwiązania warunkowe. Nie wybieraj wersji tylko dlatego, że dane liczby są znajome.
3. W innej karcie zapisano wersję A, lecz brak drugiej wartości V. Policz, ile par dopuszcza U=8. Odróżnij brak zapisu od znanej wersji reguły. Ustal, czy posiadanie pełnego opisu V bez rzeczywistej wartości V pozwala ograniczyć pary.
4. Ułóż prostą kartę wyjściową dla W1: wersja A, U,V, rozwiązanie X/Y, sprawdzenie obu równań, dziedzina. Następnie przygotuj kartę z jawnie nierozstrzygniętą wersją W3, zachowując obie możliwości.
5. Własnymi słowami napisz jedno zdanie o tym, że identyczna para etykiet nie gwarantuje identycznej interpretacji bez znajomości przypisania punktów. Nie rozszerzaj wniosku na metody ani urządzenia medyczne.

## 📝 Pracownia 5. Czy dodatkowy warunek rozstrzyga? (25 min)

W grze D są tym razem trzy rozłączne klasy żetonów X,Y,Z, wszystkie liczby całkowite i nieujemne. Dwie etykiety mają U=X+Y+Z=8, V=2X+Y+Z=11. 

A. Wyznacz X oraz sumę Y+Z. Wypisz wszystkie dopuszczalne pary Y/Z. Dwie etykiety są różne, lecz liczba składowych jest większa niż liczba niezależnych warunków. Pokaż, jak pozostała niejednoznaczność wynika z identycznego wkładu Y i Z do obu etykiet.
B. Rozważ trzeci warunek W=Y+2Z i wydruk W=7. Wyznacz Y i Z. Sprawdź wszystkie trzy równania. 
C. W alternatywnym wariancie trzeci warunek W'=3X+3Y+3Z=24 jest wielokrotnością U. Co się zmienia w liczbie możliwości z części A? Uzasadnij.
D. W kolejnym wariancie W=Y+2Z=11. Wyznacz formalne rozwiązanie lub sprzeczność z dziedziną. Odróżnij błąd obliczenia od niewykonalnej kombinacji liczb papierowych przy zdefiniowanych regułach.
E. Zapisz krótkie podsumowanie porównujące brak jednoznaczności, rozwiązanie w dziedzinie, formalne rozwiązanie spoza dziedziny i zależny warunek. Przygotuj dla siebie dodatkową kartę z innymi małymi liczbami żetonów i samodzielnie sprawdź warunki. Nie wolno zamieniać tych liczb w parametry fizyczne lub medyczne.

## 📚 Źródła i multimedia

- OpenStax, [4.1 Solve Systems of Linear Equations with Two Variables](https://openstax.org/books/intermediate-algebra/pages/4-1-solve-systems-of-linear-equations-with-two-variables), EN, publikacja katalogowa ok. 2017; klasyfikacja układów i rozwiązania. Przykłady tutaj autorskie.
- OpenStax, [11.1 Systems of Linear Equations](https://openstax.org/books/algebra-and-trigonometry-2e/pages/11-1-systems-of-linear-equations-two-variables), EN, ok. 2021; rozwiązania i podstawienie sprawdzające.
- Gilbert Strang, MIT OpenCourseWare, [Lecture 2: Elimination with matrices](https://live.ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-2-elimination-with-matrices/), USA, EN, nagranie jesień 1999, wykład matematyczny.
- Khan Academy, [Rozwiązywanie układów równań metodą eliminacji](https://pl.khanacademy.org/math/algebra-home/alg-system-of-equations/alg-equivalent-systems-of-equations/v/solving-systems-of-equations-by-elimination), PL/EN wg metadanych, data nieustalona, film i transkrypcja.
- IIT Madras, [W2 L5 Solving system of three variables and two linear equations](https://www.youtube.com/watch?v=VVOZtEo5Leg), Indie, EN według tytułu/opisu, ok. 2024–2025; wykład o dwóch równaniach i trzech niewiadomych.
- IIT Madras, [W2 L2 Solving system of two linear equations](https://www.youtube.com/watch?v=f6bQKKynGcg), Indie, EN metadane, ok. 2024–2025; omówienie rodzajów rozwiązań.

Metadane sprawdzono 26.12.2026, filmów nie odtwarzano, nie kopiowano treści ani multimediów, licencje i regionalna dostępność niepotwierdzone. Nie przytaczamy rzeczywistych danych medycznych. Autorskie grafiki oraz animacja bez dźwięku.
