# 99.1. Ocenianie: komponenty programu i kolejność ich zastosowania w modelu papierowym

**Czteroletni kurs naturopaty, semestr VIII, moduł 99 – integracyjne programy leczniczo-wspomagające.** Odrębny pakiet do oceny rozumowania o kolejności oraz porównywalności wyników. Wszystkie dane to wynalezione liczby i identyfikatory papierowych plansz, nie wyniki zdrowotne. A i B oznaczają dwie umowne zasady sortowania geometrycznych żetonów, nie metody terapii, leki, zabiegi ani działania wykonywane na osobach. Nie planujemy badań klinicznych, nie stosujemy progów, dawek lub instrukcji medycznych. Rozdział nie nadaje uprawnień do leczenia. Cel polega na krytycznej ocenie tego, co można przypisać poszczególnym elementom programu, kiedy ich kolejność może wpływać na wynik.

🎯 **Efekty kształcenia:** uczestnik potrafi odróżnić efekt składnika od efektu okresu, przeanalizować dwie kolejności AB i BA, rozpoznać zachowany stan po pierwszym kroku, wskazać brak porównywalności w przypadku braków danych i zapisać ograniczenie wniosku. Zaliczenie dotyczy rozumowania na fikcyjnych danych, a nie kwalifikacji do realnej opieki. Wykonaj pięć zadań pisemnych, każde po 4 punkty. Czas orientacyjny 60–80 minut. Bank [GIFT](../../question-bank/99_1.gift) stanowi odrębne sprawdzenie pojęć. Klucz należy do prowadzącego; nie potrzebujesz żadnych aplikacji statystycznych ani danych zewnętrznych. Diagram i aktywność H5P służą zrozumieniu pojęć, nie automatycznemu ocenianiu zadania.

## 1. Cztery odrębne informacje

NIST w podręczniku statystycznym dotyczącym planowania eksperymentów opisuje rozróżnienie zmiennych, odpowiedzi i czynników zakłócających, a także rolę świadomej organizacji porównań. Podręczniki metodologii zwracają uwagę na kolejność oraz blokowanie jako sposób oddzielania niektórych źródeł zmienności. Tu odtwarzamy tylko logiczny problem w sztucznym modelu żetonów. W realnej opiece integracja wielu elementów nie oznacza, że każdy ma udowodniony efekt; sam wynik wspólnego programu nie pozwala go automatycznie przypisać pojedynczemu składnikowi. Nie przypisujemy żadnym metodom zdrowotnym wniosków z naszej gry.

Przyjmij cztery oznaczenia: **S** – składnik A albo B; **O** – okno pierwsze lub drugie; **K** – kolejność AB albo BA; **R** – stan resztkowy na planszy po uprzednim kroku. W tabeli osobne pola są konieczne, aby nie pomylić identyfikatora składnika z okresem. Obserwacja A w oknie pierwszym nie jest tym samym co A w oknie drugim, jeżeli plansza zachowała część układu, zmieniła się trudność zadania lub w drugim oknie obowiązuje inna zasada. W pełnym modelu trzeba wiedzieć, jakie elementy pozostały między krokami, zanim przypiszemy wynik drugiemu składnikowi.

Jeśli w każdej fikcyjnej karcie zawsze najpierw użyto A, a potem B, kolejność i składnik są nierozdzielone przez taki układ. Można policzyć sumy i różnicę średnich, lecz nie wolno wnioskować, że różnica powstała wyłącznie dzięki B. Zrównoważone kolejności AB i BA mogą w modelu uproszczonym pomóc analizować symetryczną zmianę okresową, ale same nie dowodzą braku wpływu poprzedniego kroku. Dodatkowo odróżnij brak wyniku od wyniku zero; nie dodawaj zera za brak karty. Nie przeprowadzamy rzeczywistych badań ani nie dobieramy klinicznych procedur kontrolnych.

![Autorska mapa S/O/K/R: składnik, dwa okna, równoległe kolejności AB i BA oraz zachowany stan papierowej planszy](mapa_kolejnosci.svg)

```mermaid
flowchart TD
 S["🧩 S: składnik A lub B"] --> O["O: okno 1 lub 2"]
 O --> K["K: AB lub BA"]
 K --> R["R: zachowana warstwa planszy"]
 R --> W["Wniosek ograniczony do gry"]
```

Alternatywa: najpierw oznacz składnik i okno; potem odczytaj kolejność dwóch kroków i sprawdź, czy plansza pozostawała w zmienionym stanie. Dopiero wtedy porównaj opisane wyniki. Mapa nie opisuje leczenia ani działań na osobach. [H5P](mapa_kolejnosci.h5p) przedstawia cztery pola odkrywane interaktywnie, cztery fazy, jednorazową animację i trzy pytania z feedbackiem. Dostępny odpowiednik tekstowy pozwala rozwiązać zadanie bez animacji; pakiet nie został uruchomiony w Moodle.

## 2. Rozwiązany przykład

Model zawiera jedną kartę AB i jedną BA. Na karcie AB A ma wynik 4 punktów gry w oknie 1, B ma 6 w oknie 2. Na karcie BA B ma 3 punkty w oknie 1, A ma 7 w oknie 2. Różnice drugie minus pierwsze wynoszą odpowiednio +2 i +4. Średnia różnica okna to +3. Porównanie według składnika daje A=(4+7)/2=5,5 i B=(6+3)/2=4,5. Różnica opisowa B–A=-1. Tak więc obie karty mają większy wynik w drugim oknie, a jednocześnie średnia po składnikach jest większa dla A. Nie ma sprzeczności: porównujemy inne osie.

Jeżeli jednak w AB po A zostały już uporządkowane dwa żetony, a w BA po B trzy żetony, to start drugiego kroku jest różny. Nie możemy uznać samej średniej B–A za izolowany efekt składnika bez dalszych założeń. W szkolnym modelu wynik przedstawiamy jako wartość opisową przy określonej kolejności, a stan resztkowy oddzielnie. W realnej ocenie programu zdrowotnego konieczne są właściwe dane, metodyka i kompetentna recenzja. Nie wyprowadzamy jej z liczby żetonów.

## 3. Zadania oceniane

### Zadanie 1. Jedna kolejność i pomylone osie (4 punkty)

Poniżej sześć fikcyjnych plansz, na każdej użyto A w oknie 1 i B w oknie 2. Liczby oznaczają punkty sortowania papieru, nie wyniki uczestników.

| Plansza | A, O1 | B, O2 |
|---|---:|---:|
| J1 | 2 | 5 |
| J2 | 4 | 6 |
| J3 | 3 | 7 |
| J4 | 5 | 7 |
| J5 | 4 | 5 |
| J6 | 6 | 9 |

Oblicz średnie dla O1 i O2 oraz wszystkich różnic w obrębie plansz. Następnie zapisz, które pola S/O/K są ze sobą nierozdzielone. Czy można wyjaśnić większy wynik drugiego okna wyłącznie składnikiem B? Podaj dwie konkurencyjne interpretacje czysto modelowe: zmiana trybu sortowania lub zmiana stanu przetworzenia planszy w drugim oknie. Nie próbuj rozstrzygać ich bez danych. Napisz raport w dwóch zdaniach, z liczbą kompletnych par oraz ograniczeniem wniosku. Wskaż, jak wyglądałaby odmienna kolejność BA jako hipotetyczna tabela bez przypisywania jej wyników.

### Zadanie 2. Zrównoważone kolejności, różne kontrasty (4 punkty)

| Plansza | K | O1 | O2 |
|---|---|---:|---:|
| P1 | AB | 4 | 7 |
| P2 | AB | 3 | 6 |
| P3 | AB | 5 | 8 |
| P4 | BA | 5 | 6 |
| P5 | BA | 4 | 5 |
| P6 | BA | 6 | 7 |

Dla każdej planszy dopisz w osobnych kolumnach składnik A i B. Oblicz średnie O1/O2 w całym zbiorze oraz średnie A/B. Policz średnią różnicę O2–O1 dla każdej kolejności. Oblicz opisowy kontrast B–A w obu kolejnościach, pamiętając, że w BA odjemniki są umieszczone inaczej względem okien. Wytłumacz, dlaczego na wszystkich planszach O2 jest wyższe od O1, ale nie każda plansza ma wyższy wynik B od A. Zapisz, jakie dodatkowe założenie o stanie planszy byłoby potrzebne do przypisywania różnicy konkretnemu składnikowi. Nie wyciągaj wniosków klinicznych.

### Zadanie 3. Stan zachowany po pierwszym kroku (4 punkty)

W dwóch fikcyjnych oknach gra polega na zliczaniu wszystkich uporządkowanych żetonów. Wynik O2 obejmuje także te żetony, które pozostały uporządkowane z O1. Tabela pokazuje cztery plansze, liczby nie przekraczają pojemności gry, a stan zachowany R zdefiniowano jako liczbę wspólnych żetonów O1 i O2.

| Plansza | K | O1 | O2 | R |
|---|---|---:|---:|---:|
| Q1 | AB | 5 | 8 | 4 |
| Q2 | AB | 4 | 7 | 4 |
| Q3 | BA | 6 | 8 | 5 |
| Q4 | BA | 3 | 6 | 1 |

Oblicz dla każdej planszy liczbę nowych żetonów w O2 (O2−R), a także liczbę uporządkowanych w O1, które nie pozostały w O2 (O1−R). Porównaj zmianę netto O2−O1 z liczbą nowych żetonów. Rozwiąż zadanie na podstawie zachowanego stanu, nie zakładaj, że wszystkie żetony O1 pozostały. Jeżeli w Q1 nie zapisano R, czy możliwe jest jednoznaczne obliczenie nowych żetonów? Przyjmij fikcyjnie, że pojemność planszy nie ogranicza wariantów. Wyjaśnij różnicę między wynikiem liczbowym drugiego kroku a liczbą nowych elementów. Nie wiąż żadnej z nich ze skutecznością terapii.

### Zadanie 4. Brak planowanej pary (4 punkty)

| Plansza | K | O1 | O2 |
|---|---|---:|---:|
| R1 | AB | 2 | 6 |
| R2 | AB | 4 | ? |
| R3 | AB | 3 | 6 |
| R4 | BA | 5 | 6 |
| R5 | BA | 4 | ? |
| R6 | BA | 6 | ? |

Oblicz średnią O1 wśród wszystkich dostępnych kart oraz średnią O2 wśród dostępnych kart. Potem ponownie oblicz obie średnie wyłącznie wśród pełnych par i wskaż ich identyfikatory. W każdej z dwóch kolejności podaj liczbę dostępnych par względem planowanych. Wypisz średnie dla A i B w zbiorze pełnych par. Czy pierwotny plan trzech kart na każdą kolejność został zachowany po ograniczeniu do par? Wskaż, dlaczego zmiana różnicy między średnimi nie dowodzi poprawy jakiegokolwiek programu. Nie zastępuj braków zerami i nie usuwaj informacji o liczbie niekompletnych kart. Uzasadnij, jakie ograniczenie musi znaleźć się w raporcie.

### Zadanie 5. Projekt neutralnego raportu (4 punkty)

Fikcyjna wystawa zawiera dwa rodzaje papierowych tabel. Tabela X pokazuje składnik A albo B jako kolumnę, lecz pomija okno i kolejność; tabela Y pokazuje oba okna, ale nie zapisuje stanu R. Autor chce ogłosić: „B zawsze działa lepiej, bo występowało po A, a suma drugich wyników była większa”. Przedstaw cztery brakujące informacje S/O/K/R, wskaż, w której tabeli której brakuje, i zaproponuj strukturę wspólnej karty z oznaczeniem jednego identyfikatora planszy. Zachowaj pierwotne dane i oznacz pozycje nieustalone zamiast odtwarzać je z końcowego wyniku. Napisz alternatywny podpis pod raportem: oddziel liczbę opisaną w tabeli od hipotetycznego wyjaśnienia. Zaproponuj tekstową wersję schematu AB–BA i jedną zasadę kontroli przed publikacją. Wskaż co najmniej dwa ograniczenia, które uniemożliwiają wniosek o skuteczności klinicznej w tym modelu. Nie projektuj realnego badania osób.

## 4. Źródła i materiały multimedialne

- [NIST, What is experimental design?](https://itl.nist.gov/div898/handbook/pri/section1/pri11.htm), EN, podręcznik e-Handbook, bez daty widocznej na stronie; pojęcia zmiennych, odpowiedzi i czynników.
- [NIST, A Glossary of DOE Terminology](https://www.itl.nist.gov/div898/handbook/pri/section7/pri7.htm), EN, definicje blokowania i nierozdzielności czynników; stosowane tu wyłącznie do gry.
- [Dr. Swan, What is counterbalancing? | Research Methods](https://www.youtube.com/watch?v=Cgn-IK5QhJE), 2020, EN, film szkoleniowy, omówienie wpływu kolejności; weryfikacja metadanych.
- [An Easy Way To Statistics by Dr. Tariq, Experimental Design: Randomised Complete Block Design](https://www.youtube.com/watch?v=LMMkiqajPxc), 18.08.2020, EN, rozróżnienie układu blokowego i wariantów.
- [Akshat Arora, Experimental Design Statistics | Randomized Block Design](https://www.youtube.com/watch?v=95ZMKW75zvg), 27.04.2018, EN, wykład statystyczny, kontekst ogólny; nie stanowi podstawy klinicznej.

Metadane i opisy sprawdzono 26.12.2026; nie potwierdzono odtworzenia nagrań, napisów ani licencji do kopiowania. Nie kopiowano filmów, muzyki, zdjęć lub cudzych grafik. Autorskie grafiki i H5P ilustrują jedynie model papierowy. Przed zastosowaniem w kursie wymagany przegląd dydaktyczny i techniczny, bez importu do żywego Moodle.
