# 4.1 | Klucz formujący: seria, metoda i porównanie wewnątrz bloku

Porównaj własne rozwiązania z komentarzami. Nie wystawiaj sobie stopnia; klucz ma pomóc znaleźć błędy zakresu, obliczeń i opisu. Liczby w [zadaniu](4_1_praktyka_seria_i_blok.md) dotyczą jedynie fikcyjnych papierowych kart. Gdy proponujesz inny kontrprzykład, sprawdź jego zgodność z widocznymi wartościami zamiast porównywać dosłownie z naszym wzorem.

## A. Równa liczebność nie gwarantuje wspólnego kontekstu

| Katalog | Blok | Liczba A | Liczba B |
|---|---|---:|---:|
| P | X | 2 | 0 |
| P | Y | 0 | 2 |
| R | X | 1 | 1 |
| R | Y | 1 | 1 |

**A1–A2.** W P w komórce X/B oraz Y/A brak wartości, choć liczba wpisów w tych komórkach wynosi zero. To różne role zera: wolno ustalić, że nie istnieje żaden zgłoszony element w komórce, ale nie wolno uznać, że średnia wartości tej komórki wynosi zero. Średnia A z obserwowanych wpisów wynosi (10+12)/2=11; średnia B wynosi (22+24)/2=23. Różnica surowa B−A to 12. Obie reguły mają po dwa wpisy, jednak porównujemy całkowicie różne bloki. Nie ma żadnego dostępnego kontrastu wewnątrz X ani Y. Nawet większa liczba podobnie rozmieszczonych kart nie wypełni tej luki.

**A3.** W R różnica w X to 12−10=2; w Y to 24−22=2. Przy równych wagach średnia A to (10+22)/2=16; B to (12+24)/2=18, różnica 2. Oba porównania wykorzystują te same dwa bloki, każdy z identycznym udziałem. To jest różnica projektu, a nie cecha samej liczebności. Nie twierdzimy, że na podstawie dwóch bloków potwierdzono metodę lub że taka różnica wystąpi w dowolnym miejscu.

**A4.** Dwa modele zgodne z P w zakresie średnich: I — podstawa X=11, Y=21, przesunięcie B=2; II — podstawa X=11, Y=23, przesunięcie B=0. W modelu I hipotetyczna średnia B w X wynosi 13, w modelu II 11. Oba odtwarzają obserwowane 11 dla A/X i 23 dla B/Y. Nie są modelami poszczególnych dwóch liczb w obrębie komórki, które różnią się od średniej; do ich analizy potrzebna byłaby dodatkowa składowa zmienności. W zadaniu mówimy wprost o średnich.

Istnieją też modele z ujemną różnicą, np. przesunięcie B=−3, podstawa Y=26, X=11. B w Y nadal wynosi 23. Taki kontrprzykład pokazuje, że nie jest wyznaczony nawet kierunek hipotetycznego przesunięcia. To wniosek o informacyjnej strukturze P, nie dowód, że faktycznie występuje jeden z trzech modeli.

**A5.** „P: X ma tylko A, Y tylko B; brak wspólnych kombinacji”. „R: w X i Y po jednej A i B; dwa wspólne bloki”. Takie dwie linie dają o wiele więcej informacji o pokryciu niż suma brzegowa 2 i 2. W zapisie warto zachować również identyfikatory kart, bo liczba wpisów nie gwarantuje liczby różnych obiektów.

**A6.** Dobra odpowiedź: „P ma większą surową różnicę między zapisami pochodzącymi z odmiennych bloków, ale nie umożliwia obliczenia różnicy wewnątrz wspólnego bloku. R umożliwia takie porównanie i w obu dostępnych blokach ma wynik 2. Nie ma podstaw do stwierdzenia, że P dowodzi większego efektu reguły”. Unikaj ogólnego stwierdzenia „P jest błędne”; liczby są rzeczywiste w obrębie fikcji, jednak odpowiadają na inne pytanie.

## B. Skład zbiorów odwraca kierunek porównania

**B1.** Przykładowa lista: X/A/01 ma 10; X/B/02,03,04 mają po 12; Y/A/05,06,07 mają po 30; Y/B/08 ma 32. Każda karta ma swój identyfikator, zaś wspólna wartość dwóch kart nie czyni ich automatycznie kopiami: tutaj zgodnie z definicją są osobnymi elementami. Uproszczenie podane w zadaniu (wspólna wartość w komórce) pozwala dokładnie odtworzyć średnie z listy.

**B2.** Surowa średnia A = (1·10+3·30)/4 = 25. Surowa średnia B = (3·12+1·32)/4 = 17. Różnica B−A = −8. W X kontrast to 2, zatem ma przeciwny znak. Reguła A ma przewagę liczebną w bloku o wyższej podstawie, B w bloku o niższej. Jeśli napisałeś tylko „A większe”, dodać trzeba zakres i rodzaj porównywanego zestawienia.

**B3.** W Y 32−30=2, więc przy wspólnej wadze 1/2 obu bloków średnia kontrastów wynosi 2. Wartości brzegowe 25 i 17 wykorzystują odmienne rozkłady wag: A ma w X wagę 1/4, B ma 3/4. Rachunki odpowiadają innym pytaniom i mogą mieć odmienny kierunek. Nie wolno automatycznie poprawić wyniku −8 przez skreślenie znaku; to prawidłowy wynik różnicy konkretnych zbiorów.

**B4.** W zrównoważonym zestawieniu po dwie karty każdej kombinacji oznaczamy np. A: 10,10,30,30; B: 12,12,32,32. Średnia A wynosi 20, B 22, różnica 2. Zmiana składu nie zmieniła żadnej średniej w komórce. Porównanie odpowiada teraz wspólnemu rozkładowi bloków. Nie oznacza to, że wolno przepisywać liczbę kart historycznych. Nowe zestawienie jest osobnym modelem papierowym, a nie korektą rzeczywistych obserwacji.

**B5.** Przy wspólnej wadze X=1/4, Y=3/4 otrzymujemy dla A 0,25·10+0,75·30=25; dla B 0,25·12+0,75·32=27. Różnica 2. Tożsamy wynik różnicy przy tych i poprzednich wspólnych wagach wynika z identycznych kontrastów komórkowych: średnia dowolnie ważona stałej jest stałą, o ile wagi sumują się do jedności. Gdyby kontrasty nie były identyczne, wynik zależałby od wspólnych wag. Samo użycie wspólnych wag poprawia spójność celu porównania, ale nie rozstrzyga, jakie wagi odpowiadają określonemu pytaniu.

**B6.** Wniosek b jest poprawny: B większe o 2 w X oraz Y z dostępnych danych. Wniosek a myli surowy wynik z uniwersalnym. Wniosek c przenosi wynik poza obserwowane bloki, których nie zdefiniowano. Podaj oba kontrasty liczbowo zamiast ograniczać odpowiedź do słów „różnica wynika z bloków”.

## C. Zmienność kontrastu i niepełny blok

| Blok | Dostępny kontrast | Wariant T1 | Wariant T2 |
|---|---:|---:|---:|
| X | 2 | 2 | 2 |
| Y | 4 | 4 | 4 |
| Z | brak | 2 | 8 |
| Średnia | 3 dla X/Y | 8/3 | 14/3 |

**C1–C2.** W X różnica wynosi 7−5=2; w Y 19−15=4. Średnia dwóch dostępnych kontrastów to (2+4)/2=3. Ten opis nie obejmuje Z. Różnice X i Y nie są równe, więc opis „wszędzie 3” zaciera znane zróżnicowanie. Sam fakt, że w Z zapisano A, nie mówi niczego jednoznacznego o B.

**C3.** W wariancie T1 B/Z 27 daje 27−25=2, średnia wszystkich trzech różnic 8/3. W T2 B/Z 33 daje 8, średnia 14/3. Wszystkie znane wartości w obu wariantach są takie same. Inne jest tylko założone pole B/Z. Dlatego nie możemy z obserwowanej tabeli wyznaczyć jednej średniej dla wszystkich trzech bloków.

**C4.** Gdyby istniała jedna stała b dodawana przez B we wszystkich blokach, musiałaby jednocześnie wynosić 2 oraz 4. To sprzeczne. Opis addytywny o stałym kontrastowym przesunięciu nie odtwarza dokładnie tych dwóch par. Można zdefiniować bardziej złożony model z różnicami właściwymi blokom lub osobnym składnikiem zmienności, ale to inne założenia. Nie ma w zadaniu informacji, które pozwoliłyby ustalić przyczynę tej zmienności.

**C5.** 28 jest wynikiem reguły 25+3 wybranej przez autora. Zapis powinien zachować informację: „wartość pochodna modelowo z założenia średniego kontrastu X/Y”. Gdyby przyjąć ją jako niezależną obserwację, kontrasty 2,4,3 wyglądałyby na trzy dostępne pary; średnia pozostałaby 3, ale liczba rzeczywiście obserwowanych par byłaby fałszywa. Pozorna zgodność średniej nie dowodzi poprawności sposobu dokumentacji. Pochodna informacja zawiera już te same dane X/Y i nie powinna dostawać statusu nowego źródła.

**C6.** Przykład zawiadomienia: „Dwa kompletne bloki X i Y mają kontrasty odpowiednio 2 i 4. W Z brakuje B, więc nie możemy wyznaczyć obserwowanego kontrastu Z. Liczba 28 wynika z przedstawionego dodatkowego założenia, że różnica w Z równa się średniej dwóch pozostałych. Nie ustalono średniej kontrastów wszystkich trzech bloków z obserwowanych par”. 

## D. Reguła i pozycja kolejności

**D1.** K1: B−A = 15−10=5. K2: B−A = 12−13=−1. Średnia kontrastów wynosi (5−1)/2=2. Różnice drugiej minus pierwsza pozycja są inne: K1 15−10=5, K2 13−12=1. Zamiana roli pierwszej pozycji z A na B zmienia znak kontrastu, nie zaś jego definicję. Do porównania reguł zawsze zachowujemy B−A.

**D2.** Model warunkowy daje z K1 równanie b+k=5, z K2 b−k=−1. Dodanie równań daje 2b=4, b=2. Podstawienie daje k=3. To poprawne rozwiązanie w założonej postaci modelu. Różnica baz poszczególnych kart nie przeszkadza, bo odejmujemy wartości wewnątrz tej samej karty. Nie twierdzimy jednak, że rzeczywiste procesy pomiarowe mają takie własności; liczby i model są sztuczne.

**D3.** Dla K3 układ A najpierw, B później przy tych samych założeniach przewiduje kontrast 5. K3 daje 20−20=0. Oznacza to, że konkretny wspólny model b=2, k=3 nie odtwarza tej trzeciej pary. Nie identyfikujemy przyczyny. Wystarcza formalne wskazanie sprzeczności z przewidywaniem oraz odróżnienie dopasowania modelu do dwóch kart od jego zgodności z trzecią.

**D4.** Są nadal dwie różne karty. Naiwna średnia trzech zapisów 5,−1,5 wyniesie 9/3=3. Średnia dwóch kart pozostaje 2. Różnica wynika z nadania K1 większej wagi przez skopiowanie, nie z nowej informacji. Jeżeli celem jest statystyka liczby dokumentów, kopia może być dodatkowym dokumentem, ale to odrębna jednostka liczenia.

**D5–D6.** Przykładowe metadane: „obiekt K1; dokument D1; pozycja 1 A; pozycja 2 B”, a kopia: „obiekt K1; dokument D3; pochodna D1”. Z samego tekstu można wyjaśnić: „K1 daje różnicę B−A równą 5, a K2 równą −1, średnia 2. Model addytywny warunkowo rozdziela stały wkład reguły 2 i wkład drugiej pozycji 3. K3 nie spełnia tego samego przewidywania, kopia K1 nie tworzy nowej karty. Nie potwierdzono modelu jako ogólnej reguły”.

## 🧭 Samoocena bez punktów

| Umiejętność | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Pokrycie | Buduję tabelę i opisuję brak komórek | Patrzę tylko na sumy brzegowe | A1–A3 |
| Wagi | Rozdzielam średnią kart od wspólnego porównania | Mylę znak różnicy | B2–B5 |
| Model | Buduję dwa zgodne warianty i nazywam założenie | Traktuję pochodną jako obserwację | C3–C5 |
| Jednostka i kolejność | Rozpoznaję kopię oraz kontrast niezależny od porządku | Zmieniam definicję kontrastu | D1–D5 |

Nie dodawaj kategorii do siebie ani nie licz wyniku egzaminacyjnego. Powróć do stacji, którą oceniasz jako wymagającą ćwiczenia, narysuj nową fikcyjną tabelę i sprawdź, czy umiesz opisać zakres bez klucza.
