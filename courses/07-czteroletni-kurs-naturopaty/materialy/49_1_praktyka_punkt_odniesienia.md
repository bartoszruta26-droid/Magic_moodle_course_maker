# 49.1 – Punkt odniesienia i anomalia: porównywanie fikcyjnych danych środowiskowych

🌦️ **Nieoceniane ćwiczenie formujące**, semestr IV, czteroletni kurs naturopaty. Celem jest krytyczne rozumienie dokumentów klimatologicznych, a nie kwalifikowanie do klimatoterapii, balneologii, hydroterapii czy termoterapii. Nie prowadzimy rzeczywistych obserwacji pogody, pomiarów temperatury, prób, zabiegów, dawkowania ekspozycji ani oceny reakcji organizmu. Dane opisują wymyślone punkty katalogu Q, w jednostkach umownych, nie temperaturę ani realny wskaźnik biometeorologiczny. Symbole miejsc i czasów nie odnoszą się do rzeczywistych miejsc, dat, osób ani warunków zdrowotnych.

## Teoria: co oznacza punkt odniesienia?

Światowa Organizacja Meteorologiczna przedstawia normy klimatologiczne jako średnie obliczone dla określonych okresów odniesienia. Służą one między innymi porównywaniu warunków bieżących lub niedawnych z odniesieniem. W [WMO Climatological Normals](https://community.wmo.int/site/knowledge-hub/programmes-and-initiatives/climate-services/wmo-climatological-normals) rozróżnia się średnie za dany okres oraz standardowe normy obliczane dla kolejnych okresów 30-letnich. WMO zachowuje także okres 1961–1990 jako wspólną podstawę długookresowych ocen zmian klimatu. Różne cele mogą więc uzasadniać różne okresy referencyjne. W [komunikacie IMGW-PIB o normach klimatycznych](https://imgw.pl/imgw-pib-zestaw-norm-klimatycznych-dla-polski/) opisano normy dla Polski oraz znaczenie kompletności i jakości danych dla ich wyznaczania.

Słowo „norma” używane w klimatologii nie jest normą biologiczną ani kryterium odpowiedniości warunków dla konkretnego człowieka. Informacja „powyżej średniej” nie jest sama w sobie dowodem zagrożenia lub korzyści zdrowotnej. W kursie uczymy się identyfikowania odniesienia przed porównaniem danych, nie wnioskowania o osobie.

W fikcyjnym modelu A oznacza wartość obserwowaną na karcie w jednostkach Q, B oznacza wartość odniesienia, D=A−B. D nazywamy odchyleniem od zdefiniowanego odniesienia. Jest to zwykła różnica liczb, a nie rzeczywista anomalia meteorologiczna wyrażona w jednostce fizycznej. Relacja D zależy od A i B; zmianę A trzeba odróżnić od zmiany B. 

| Symbol | Znaczenie w ćwiczeniu | Co pozostaje nieznane |
|---|---|---|
| A | zapisana wartość karty Q | właściwości człowieka ani jego otoczenia |
| B | ustalona wartość odniesienia | czy opisuje inny zakres lub cel, jeśli brak metadanych |
| D | różnica A−B | przyczyna zmiany A lub B |
| V | wersja odniesienia | bez nazwy nie można ustalić porównywalności |

W prawdziwych materiałach środowiskowych istotne jest również to, jakiego wskaźnika dotyczy porównanie. Odchylenie w jednostce pomiarowej i procentowy stosunek to odmienne wielkości. W zadaniu nie zamieniamy skali ani nie stosujemy kategorii klinicznych. Różnicę D można liczyć tylko wtedy, gdy wartości A i B są wyrażone w tej samej zdefiniowanej skali i odnoszą się do porównywalnej wielkości. Same liczby mogą nie wystarczyć do rozpoznania tej zgodności.

## Przykład rozwiązany: jedna obserwacja, dwa odniesienia

Karta K ma A=12. Wersja B1 wynosi 9, wersja B2 wynosi 11. Zatem D1=12−9=3, D2=12−11=1. Wartość A pozostała niezmieniona, a wyrażona różnica jest mniejsza o dwa punkty Q. Nie ma podstaw do stwierdzenia, że obserwacja się zmieniła. Zmieniło się wyłącznie B. 

Dodajmy drugą kartę J z A=14. Gdy obie karty porównamy z B1, ich odchylenia wyniosą 3 oraz 5; względem B2 wyniosą 1 oraz 3. W każdym wspólnym odniesieniu różnica między J i K wynosi 2, tak samo jak różnica wartości A. Jeżeli jednak dla K wybierzemy B1, a dla J B2, otrzymamy odchylenia 3 i 3, mimo że wartości obserwowane różnią się o 2. Wtedy nie można użyć porównania samych odchyleń jako porównania wartości A, bo zastosowano inne B. Właściwy opis mówi, względem jakiej podstawy obliczono każde D. 

[Autorska infografika SVG](49_1_praktyka_punkt_odniesienia.svg) przedstawia kartę 12 z dwiema wartościami B i różnicami D. Nie pokazuje temperatur, właściwości organizmu ani zaleceń pogodowych.

```mermaid
flowchart LR
 A["A = 12"] --> B1["B1 = 9"]
 A --> B2["B2 = 11"]
 B1 --> D1["D1 = 3"]
 B2 --> D2["D2 = 1"]
 D1 --> K["Ta sama A, inne odniesienie"]
 D2 --> K
```

Alternatywa: dla tej samej wartości 12 odejmujemy kolejno 9 oraz 11, uzyskując 3 i 1. Nie zmieniono wartości źródłowej.

## 📝 Sześć stacji papierowych

Rozwiązuj zadania na podstawie poniższych tabel. W każdym podaj rachunek, nazwę odniesienia oraz ograniczenie interpretacji. Nie potrzeba żadnego sprzętu ani dostępu do realnych danych. Nie zamieniaj przykładowych wartości Q na stopnie, energię, dawki, czas ekspozycji lub wskaźniki medyczne.

### A. Odchylenie i jego znak

| Karta | A | B | D |
|---|---:|---:|---:|
| A1 | 15 | 12 | ? |
| A2 | 10 | 12 | ? |
| A3 | 12 | 12 | ? |
| A4 | 15 | 16 | ? |
| A5 | 15 | ? | 2 |
| A6 | 15 | ? | ? |

Uzupełnij pierwsze cztery D i B dla A5. Wskaż parę kart o tej samej A, ale przeciwnym znaku D. Czy dodatni znak D oznacza sam w sobie korzystny wynik? W modelu mówi tylko, że A przewyższa B. Brak danych B dla A6 pozostaje nierozstrzygnięty. Ułóż dwa dopuszczalne uzupełnienia A6 z różnymi znakami D i uzasadnij, dlaczego żadne z nich nie jest ustaloną wartością. Nie dobieraj liczby według domyślnej normy.

### B. Zmiana podstawy w szeregu

Wersja raportu B1 stosuje wspólne odniesienie 8, wersja B2 stosuje wspólne odniesienie 11. Dla trzech kolejnych fikcyjnych okresów t1, t2, t3 zapisano A: 10, 12, 9. Oblicz D dla obu podstaw, a następnie zmiany od t1 do t2 i od t2 do t3 w obu wersjach. Czy zmiana odniesienia odwraca kierunek różnicy między dowolną parą okresów, jeśli stosujemy je wspólnie do całego szeregu? Wykaż arytmetycznie.

Teraz sporządź niejednorodny raport trzech okresów: t1 względem 8, t2 względem 11, t3 względem 8. Oblicz jego trzy D i zmiany sąsiednie. Porównaj z przebiegiem A. Wyjaśnij dlaczego zestawienie niejednorodnych odniesień może zniekształcać przebieg. Nie próbujemy oceniać trendu realnej pogody; uczymy się zasady zachowania wspólnej podstawy w prostym modelu, aby raport wskazywał, które wartości porównywane.

### C. Dwie różne definicje w raporcie

Fikcyjna karta C1 zawiera A=18, B=12 i pole „odchylenie bezwzględne” z wartością 6. Karta C2 z identycznym A i B zawiera pole „iloraz A/B” z wartością 1,5. Karta C3 zawiera pole „zmiana względem B” wyrażone jako (A−B)/B. Oblicz C3. W C4 zapisano jedynie „odchylenie 1,5” bez definicji, wartości A i B. Czy można przypisać temu wpisowi tę samą interpretację co C2? 

W osobnym wierszu C5 mamy A=4, B=0. Oblicz różnicę i wyjaśnij, dlaczego dwóch pozostałych wyrażeń z B w mianowniku nie można w tym zadaniu obliczyć. Zero jest tutaj jawnie zadaną liczbą, nie brakującym odczytem. Nie zamieniaj oznaczeń w raportach według tego, który wynik wydaje się bardziej intuicyjny. Wszystkie trzy formuły odnoszą się do abstrakcyjnych punktów, nie interpretacji rzeczywistych wskaźników klimatycznych.

### D. Różne miejsca modelowe

W raporcie fikcyjnego archiwum miejsca X i Y zastosowano odrębne lokalne odniesienia. X: A=14, B=10; Y: A=18, B=17. Oblicz D dla obu. Które miejsce ma wyższe A, a które większe odchylenie względem własnego B? Czy porządek jest zgodny? Przepisz porównanie w dwóch zdaniach, jedno o danych, drugie o odniesieniach.

Następnie stwórz drugi przykład dwóch fikcyjnych miejsc o różnym A i równym D. Wybierz niewielkie całkowite wartości Q oraz wskaż ich odrębne podstawy B. Wyjaśnij, że równa różnica nie prowadzi automatycznie do identycznej obserwowanej wartości ani identycznego środowiska. W modelu nie ma żadnych informacji o rzeczywistym mikroklimacie i nie wolno wyciągnąć wniosków dotyczących przedmiotów lub osób.

### E. Brak okresu i zmiana zakresu

Zestaw E ma trzy fikcyjne wartości odniesienia: 6, 8, 10. Ustal średnią z kompletu i odchylenie dla A=11. W drugiej wersji zestawu brak ostatniego pola; widoczne wyłącznie 6 i 8. Oblicz średnią dostępnych dwóch wartości i D dla A=11. Czy ta średnia jest dokładną średnią pełnego zestawu? 

W raporcie F utrzymano wspólną referencję B=8 z kompletnego zestawu, ale nie zobaczyliśmy trzeciej obserwacji A w serii 10,12,?. Ustal odchylenia w dwóch dostępnych obserwacjach oraz zaznacz brak w trzeciej. Wyjaśnij różnicę między brakiem części podstawy a brakiem obserwacji porównywanej z ustaloną podstawą. Nie wprowadzaj metody uzupełniania rzeczywistych danych; każde zadanie pozwala jedynie wskazać, które rachunki są określone.

### F. Notatka końcowa

Popraw cztery zdania z fikcyjnego opracowania: „Zmiana D dowodzi zmiany A”, „Porównanie różnych lokalnych D zawsze ustala porządek A”, „Odchylenie i iloraz można zamieniać”, „Wartość dodatnia D dowodzi odpowiedniości warunków dla człowieka”. Odwołaj się do wyników poprzednich stacji. W ostatnim zdaniu nie wprowadzaj żadnej hipotetycznej oceny medycznej. Wyjaśnij, że w modelu nie ma danych indywidualnych ani kryterium zdrowotnego.

Następnie przygotuj trzy zdania przeznaczone do opisu papierowego wykresu: wartość A, wybrana podstawa i D; ograniczenie porównania, jeśli B nie jest wspólne; brak podstaw do wnioskowania o wpływie warunków na konkretną osobę. Porównaj z [osobnym kluczem](49_1_praktyka_punkt_odniesienia_klucz.md) i [12 pytaniami samosprawdzenia](49_1_praktyka_punkt_odniesienia_samosprawdzenie.gift). Nie jest to bank egzaminacyjny.

## 🎞️ Interakcja

[H5P: mapa wartości i odniesienia](../h5p/49_1_praktyka_punkt_odniesienia.h5p) – cztery hotspoty, cztery nieruchome etapy, jednorazowa czterosekundowa animacja, dwa pytania z feedbackiem. Dostępny odpowiednik tekstowy: A12, B1=9, D1=3; A12, B2=11, D2=1; zmiana D bez zmiany A. Bez dźwięku, bez treści klinicznej, bez potwierdzenia renderu Moodle.

## Źródła i materiały ilustracyjne

- WMO, [Climatological Normals](https://community.wmo.int/site/knowledge-hub/programmes-and-initiatives/climate-services/wmo-climatological-normals), EN, publikacja instytucjonalna.
- IMGW-PIB, [Zestaw norm klimatycznych dla Polski](https://imgw.pl/imgw-pib-zestaw-norm-klimatycznych-dla-polski/), PL, publiczna informacja źródłowa.
- NWS Columbia, [New Climate Normals 1991–2020](https://www.youtube.com/watch?v=FKZQWeAolo0), 22.05.2021, EN, opis porównania dwóch okresów.
- NASA Scientific Visualization Studio, [NASA Climate Spiral](https://www.youtube.com/watch?v=TtIrFvWoY8E), 7.06.2023, EN, publiczny opis animacji odchyleń względem zdefiniowanej podstawy; nie reprodukujemy.
- IMGW-PIB, Bartłomiej Sobczyk, [Paski klimatyczne](https://modele.imgw.pl/modelowanie-klimatu/paski-klimatyczne), PL, publicznie dostępna interaktywna ilustracja idei zmiany podstawy, nie korzystamy z danych w ramach zadania.

Zweryfikowano publiczne opisy i adresy; nie odtwarzano materiałów. Licencje poszczególnych filmów i obrazów niepotwierdzone dla reprodukcji, tylko linki. Nie kopiowano grafiki, audio ani filmu. Nie znaleziono potwierdzonych dopasowanych materiałów CZ/SK/RU/ZH; nie wymyślamy odsyłaczy. Materiał do recenzji dydaktycznej; nie jest poradą medyczną, informacją o pogodzie czy oceną warunków terapeutycznych.
