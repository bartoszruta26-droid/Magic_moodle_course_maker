# 🧩 10.12 — Warsztat: dwa czynniki, cztery komórki i kontrast interakcji

**Ćwiczenie formujące, bez oceniania**, samodzielny materiał do tematu 10.12 Badania naukowe nad psychologią hormonalną. Cel pakietu: 3500 słów. Umiejętność: odróżnić kontrast prosty w jednej komórce od średniego kontrastu głównego i interakcji dwóch czynników, rozpoznać, kiedy skala zmienia interpretację.

Pracujemy wyłącznie na wymyślonych tabelach punktów fikcyjnej gry planszowej i abstrakcyjnych kartach wydawniczych. Czynniki A i B oznaczają warianty graficzne znaku, nie hormony, cechy osób, zaburzenia, interwencje ani leczenie. Wynik jest liczbą z przyjętej przez autora reguły gry, nie pomiarem zachowania ludzi. Nie prowadzimy badań na osobach, nie przygotowujemy badania klinicznego i nie wnioskujemy o skuteczności czegokolwiek w opiece zdrowotnej. Kompetencja dotyczy rozumienia struktury tabeli w badaniach, nie realizacji badania.

## 🎯 Cztery komórki i różnica różnic

Wyobraź sobie fikcyjną wystawę kart z dwoma niezależnymi atrybutami wydruku. A jest oznaczeniem ramki: A0 oznacza ramkę cienką, A1 grubą. B oznacza podpis: B0 krótki, B1 długi. Każda kombinacja otrzymuje podaną umowną liczbę punktów y. Nie ma związku między liczbami a rzeczywistą preferencją odbiorców. Zmienna A jest czynnikiem o dwóch poziomach, podobnie B. Cztery wartości y00, y10, y01, y11 tworzą pełne zestawienie 2×2. Pierwszy indeks oznacza A, drugi B.

| | B0 | B1 |
|---|---:|---:|
| A0 | y00 | y01 |
| A1 | y10 | y11 |

Kontrast oznacza jawnie zdefiniowaną różnicę. W tym warsztacie:
- kontrast A przy B0: a0=y10−y00;
- kontrast A przy B1: a1=y11−y01;
- kontrast B przy A0: b0=y01−y00;
- kontrast B przy A1: b1=y11−y10;
- kontrast interakcji I=a1−a0=b1−b0=y11−y01−y10+y00;
- kontrast średni A=(a0+a1)/2 i analogicznie dla B, przy równych wagach poziomów drugiego czynnika.

Sformułowanie „kontrast główny” oznacza tutaj różnicę średnich o równych wagach, nie konkretny współczynnik regresji z dowolnie wybranego kodowania. Inne oprogramowanie może użyć innej skali współczynnika, dlatego przy podaniu wyniku trzeba zapisać wzór. Interakcja w skali addytywnej mówi, że jedna różnica zależy od poziomu drugiego czynnika. Może być dodatnia albo ujemna. I=0 oznacza zgodne kontrasty proste w tej tabeli, a nie udowodniony brak interakcji w populacji. Cztery deterministyczne liczby nie pozwalają wyznaczyć niepewności empirycznej ani istotności statystycznej.

Model addytywny odtwarza brakującą czwartą komórkę z trzech innych, jeśli **wcześniej przyjęto** brak interakcji: y11*=y10+y01−y00. Odchylenie rzeczywistej wartości y11 od tej przewidywanej liczby jest tu właśnie I. Jeśli komórka y11 pozostaje nieznana, bez założenia addytywności nie możemy jej wyliczyć, a nawet przy założeniu jest tylko modelową wartością, nie zaobserwowanym wynikiem.

Inny wybór skali bywa istotny. Dla samych dodatnich wartości możemy porównać, czy iloraz y10/y00 jest równy y11/y01. Jeśli jest równy, proporcjonalna zmiana A pozostaje taka sama przy obu B. Nie musi to oznaczać równości różnic a0 i a1. W tym warsztacie nie porównujemy ilości w różnych jednostkach ani nie przypisujemy wynikom praktycznej użyteczności poza kartą.

![Cztery komórki, kontrasty proste, średnie i różnica różnic](10_12_praktyka_kontrast_czynnikowy.svg)

~~~mermaid
flowchart TD
 A["Cztery komórki y00 y10 y01 y11"] --> B["Kontrast A przy B0"]
 A --> C["Kontrast A przy B1"]
 B --> D["Średnia dwóch kontrastów"]
 C --> D
 B --> E["Różnica różnic"]
 C --> E
 E --> F["Nazwij skalę i ograniczenie"]
~~~

Alternatywa: najpierw zestaw wszystkie cztery liczby z podpisanymi indeksami. Wyznacz kontrast A oddzielnie przy B0 i B1. Uśrednienie odpowiada innemu pytaniu niż odjęcie kontrastów. Na końcu podaj, czy mówisz o różnicy punktów czy o ilorazie, oraz czy wszystkie wartości są znane.

## 📝 Przykład rozwiązany

Fikcyjna karta W ma y00=4, y10=7, y01=6, y11=13. Przy B0 zmiana A wiąże się z kontrastem 7−4=3 punkty. Przy B1 kontrast wynosi 13−6=7 punktów. Średni kontrast A z równymi wagami = (3+7)/2=5. Interakcja w różnicach =7−3=4 punkty. Przy A0 kontrast B wynosi 6−4=2; przy A1 wynosi 13−7=6; różnica kontrastów B daje również 6−2=4. Kontrola od drugiej strony chroni przed zamianą indeksów.

Model addytywny bez interakcji przewidywałby y11*=7+6−4=9. Zaobserwowana w fikcyjnej tabeli wartość 13 jest o cztery większa niż przewidywanie. Wynik nie dowodzi mechanizmu ani przyczynowości poza zadaną regułą. W drugim modelu z y11=9 kontrasty A wynosiłyby 3 i 3, interakcja addytywna dokładnie zero; kontrast główny A wynosiłby 3. Porównanie dwóch modeli pokazuje różnicę między kontrastem warunkowym a średnią: same trzy wcześniejsze komórki nie wystarczą do rozstrzygnięcia.

## 🧩 Pięć stacji praktycznych

W każdej stacji przygotuj osobną tabelę, podpisz indeksy i jednostkę umownych punktów. Następnie zapisz najpierw kontrasty proste, później średnią i różnicę różnic. Za każdym razem wyjaśnij ograniczenie słownie. Klucz otwórz dopiero po rozwiązaniu; samodzielna praktyka nie wymaga wyniku zaliczeniowego.

### Stacja A — równoległe różnice

W fikcyjnym modelu A wszystkie cztery komórki są znane: y00=2, y10=5, y01=6, y11=9. Ramka i podpis są wyłącznie nazwami symboli.

1. W tabeli 2×2 umieść wartości we właściwych miejscach, z A jako wierszami i B jako kolumnami. Policz cztery kontrasty proste. Zapisz, którą liczbę odejmujesz od której, tak aby drugi czytelnik mógł wykryć odwrócenie kierunku.
2. Oblicz kontrasty główne A i B przy równych wagach oraz I. Zestaw wynik I obliczony raz z kontrastów A, drugi raz z kontrastów B. Jeśli wyniki się różnią, wróć do indeksów, nie zmieniaj jednej komórki, aby rachunek się zgadzał.
3. Na papierze narysuj wykres dwóch par punktów: oś pozioma A0, A1, dwie podpisane linie B0 i B1. Jeśli nie rysujesz, opisz zmiany liczbowo. Czy obie linie mają ten sam przyrost? Czym różni się przesunięcie między liniami od zmiany ich nachylenia?
4. Opracuj zwięzły opis wyniku dla redaktora tablicy: „kontrast A wynosi ... w obu poziomach B, kontrast B ..., I ... w skali różnic”. Dodaj zastrzeżenie, że nie obliczano istotności ani nie badano ludzi. Nie nazywaj braku różnicy różnic „dowodem braku interakcji w świecie”.

### Stacja B — zmiana znaku i średnia zero

Model B: y00=3, y10=9, y01=11, y11=5. Wszystkie cztery są wymyślonymi punktami według alternatywnej reguły gry.

1. Oblicz kontrasty A przy obu B oraz ich średnią przy równych wagach. Czy średnia zero musi oznaczać, że A nie różnicuje żadnej komórki? Uzasadnij z użyciem kierunku dodatniego i ujemnego.
2. Oblicz I oraz kontrasty B przy A0 i A1. Dokonaj kontroli różnicy różnic, używając obu sposobów. Zwróć uwagę, że ujemne I odnosi się do kolejności a1−a0, nie jest oceną jakości wydruku.
3. Obok tabeli sporządź dwa krótkie opisy: pierwszy ma jedynie kontrast średni A, drugi dodaje oba warunkowe kontrasty. Który pozwala odbiorcy zauważyć przeciwne kierunki? Dlaczego średnia nie jest błędna jako liczba, ale jest niepełnym podsumowaniem?
4. Narysuj lub opisz dwie linie B0 i B1. Czy mogą się przeciąć między poziomami A? Podaj, co oznacza takie przecięcie w umownym wykresie, a czego nie rozstrzyga o pośredniej wartości A, której w tabeli nie ma. Nie dopisuj punktów A0,5 jako zaobserwowanych.

### Stacja C — pusta komórka

Model C: y00=4, y10=8, y01=10, y11 nieznane. Karta uszkodziła się; nikt nie potwierdził czwartej liczby. Nie stosujemy żadnych dodatkowych założeń do odczytu.

1. Wypisz kontrasty możliwe do obliczenia bez czwartej komórki. Które pozostają nieokreślone? Zapisz formułę I z symbolem z oznaczającym brakującą wartość. Nie utożsamiaj jej z zerem, nawet jeśli w fikcyjnej grze zero byłoby dopuszczalne.
2. Oblicz wartość przewidywaną przy założeniu addytywności. Następnie przygotuj trzy odrębne możliwe uzupełnienia: jeden zgodny z modelem addytywnym, jeden o I dodatnim i jeden o I ujemnym. Porównaj ich konsekwencje dla średniego kontrastu A.
3. Redaktor zgłasza wartość y11=15, ale nie wiadomo, czy pochodzi z odczytu karty czy obliczenia. Podaj I warunkowo. Zaproponuj dwa podpisy rozróżniające źródło: „wartość odczytana z potwierdzonego oryginału” i „wartość przykładowa przyjęta do symulacji”.
4. Napisz wniosek w dwóch warstwach: część pewna z trzech znanych komórek oraz część zależna od przyjętej czwartej. Wskaż, jak zmieniłoby się wnioskowanie po potwierdzeniu oryginalnego zapisu. Brak danych nie jest tu zachętą do tworzenia sztucznego pomiaru.

### Stacja D — skala różnic a skala ilorazów

Model D: y00=2, y10=4, y01=6, y11=12. Model E: y00=2, y10=5, y01=6, y11=9. Liczby są dodatnie i wyłącznie umowne.

1. Dla obu modeli oblicz a0, a1, średni kontrast A i I w skali różnic. Wypisz wyniki w dwóch wierszach, nie porównuj wyłącznie y11.
2. Dla obu modeli policz R0=y10/y00 i R1=y11/y01, a następnie R1/R0. Rozstrzygnij, w której tabeli iloraz pozostaje identyczny w obu poziomach B. Czy w tej samej tabeli także różnice pozostają identyczne?
3. Zapisz po jednym zdaniu dla skali różnic i ilorazów w D oraz E. Nie używaj ogólnego stwierdzenia „występuje interakcja” bez nazwania skali. Jeśli w jednej skali nie ma kontrastu, nie oznacza to automatycznie braku w drugiej.
4. Wyobraź sobie, że do każdej liczby dodano 10 umownych punktów w nowej wersji legendy. Przelicz R0, R1 dla D po zmianie. Sprawdź, co stało się z I addytywnym. Wyjaśnij, dlaczego przesunięcie zera może zmienić znaczenie porównania proporcjonalnego, a różnice pozostają identyczne.

### Stacja E — zaprojektuj i skontroluj własną kartę

Wynik wyłącznie deterministycznej gry: y00=5, y10=7, y01=9. Jest miejsce na czwartą wartość. Celem jest skonstruowanie tabeli z umownie określonym kontrastem, nie symulacja empirycznego badania.

1. Najpierw ustaw y11 tak, aby I=0 w skali różnic. Oblicz wszystkie kontrasty proste, kontrasty główne i I. Sprawdź, czy czwarta liczba rzeczywiście spełnia założenie, korzystając z dwóch sposobów kontroli.
2. W odrębnej tabeli ustaw y11 tak, aby I=−4 w skali różnic. Zapisz obie wartości y11 obok siebie z oznaczeniem dwóch hipotetycznych reguł. Sprawdź, co stało się z kierunkiem kontrastu A przy B1 w drugiej tabeli.
3. Następnie wybierz wariant poziomów A nazwany odwrotnie: stare A0 nazywamy A1, stare A1 nazywamy A0. Dla drugiej tabeli przelicz a0,a1,I i średni kontrast A. Która wielkość zmieniła znak? Czy samo zamienienie etykiet zmieniło fizyczny wydruk albo przypisane mu punkty?
4. Przygotuj krótkie końcowe zestawienie czterech wartości, obu prostych różnic, średniej i interakcji wraz z pełną definicją skali, legendą A/B i statusem „skonstruowana karta”. Dodaj jeden przykład pytania, którego ten rachunek nie rozstrzyga, np. zmienność między egzemplarzami albo jakikolwiek efekt poza regułą gry.

## 📚 Źródła i otwarte zasoby

- [Penn State STAT 503, Introduction to Factorial Designs](https://online.stat.psu.edu/stat503/Lesson05), EN, kurs akademicki; definicje kontrastów i interakcji.
- [Penn State STAT 502, Multi-Factor ANOVA](https://online.stat.psu.edu/stat502/Lesson05), EN, podręcznik akademicki; odrębność efektów prostych i interakcji.
- [Politechnika Łódzka, Analiza Wariancji (ANOVA)](https://qmazda.p.lodz.pl/pms/rfl/Wyk5.pdf#page=16), PL, wykład, kontekst dwuczynnikowy.
- [Hatala Experimental Psychology, Factorial Designs – Main Effects and Interactions](https://www.youtube.com/watch?v=MLhqYWEFs7A), EN, publiczne wideo, ok. 2020; różnica interakcji i efektu głównego.
- [NPTEL, Lecture 19: Two Way ANOVA](https://www.nptel.ac.in/courses/109104182/lesson/55442), Indie, EN, wykład multimedialny, data nieustalona; nazwy pojęć.
- [Morita Hiroshi, 交互作用の考え方](https://marketing.ipros.jp/contents/basics/basic-design-of-experiments4/), JA, autor wskazany jako profesor Osaka University, publiczny materiał edukacyjny, ok. 2024; interpretacja graficzna interakcji.
- [Pogotowie Statystyczne, ANOVA 2×2 – odczytywanie efektów z wykresu](https://pogotowiestatystyczne.pl/anova-2x2-odczytywanie-efektow-z-wykresu/), PL, wpis z filmem ok. 2018; pomocniczy, nie źródło kliniczne.

Strony i metadane zweryfikowane 27.12.2026, odtwarzanie filmów i pełne licencje niepotwierdzone, linki bez kopiowania. Infografika i animacja własne. Brak importu do Moodle i brak twierdzenia o renderowaniu w docelowej instalacji. Wykorzystanie w rzeczywistym kursie wymaga odpowiedniej recenzji.
