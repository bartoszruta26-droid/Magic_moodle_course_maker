# 14.4. Zadanie oceniane: CGM – rozłączne i zagnieżdżone kategorie raportu

🧮 **Cel:** uczestnik potrafi odróżnić kategorię zagnieżdżoną (część kategorii łącznej) od odrębnej rozłącznej kategorii. Odtwarza tabelę rozkładu fikcyjnych odczytów, sprawdza sumę bez podwójnego liczenia, oblicza procenty z właściwego mianownika i opisuje brakujące dane. Rozróżnia „procent odczytów” od „procent pełnego okresu obserwacji”.

**Powiązanie:** [rozdział 14.4. Interaktywna analiza wyników laboratoryjnych](../../14_4_interaktywna_analiza_wynikow_laboratoryjnych.md), stacja glikemii. Czas 50–60 minut, kalkulator lub kartka. Oddaj arkusz obliczeń z uzasadnieniem i krótką notatkę przekazową. Oddzielny klucz zawiera rubrykę 12 punktów. Bank 12 pytań GIFT służy powtórzeniu teorii.

> Wszystkie karty i klasy są fikcyjne. Nie stosujemy rzeczywistych stężeń glukozy, progów zakresu docelowego, glukometrów ani urządzeń CGM. Nie analizujemy czyjejkolwiek rzeczywistej glikemii, nie manipulujemy lekami, insuliną, dietą ani ustawieniami systemów automatycznych. Zadanie bada strukturę danych i komunikację, nie zdolność do prowadzenia cukrzycy.

## 1. Teoria do wykorzystania

Raport ciągłego monitorowania glukozy (CGM) może zawierać różne charakterystyki: odsetek ważnych odczytów w zakresie, poniżej i powyżej określonego zakresu oraz dodatkowe rozróżnienia w obrębie odczytów poniżej lub powyżej. Znaczenie ma także informacja o długości i pokryciu rejestracji. Międzynarodowy konsensus dotyczący czasu w zakresie [1] oraz standardy ADA 2027 [2] przedstawiają standaryzowane wskaźniki i konieczność uwzględnienia kompletności danych oraz kontekstu klinicznego. W zadaniu nie definiujemy właściwych klinicznych zakresów glikemii; przyjmujemy zastępcze symbole R (w zakresie modelowym), L (poniżej modelowego zakresu) i H (powyżej modelowego zakresu), a w L i H wyróżniamy odpowiednio L2 i H2, będące podzbiorami. Pokazujemy różne sposoby prezentacji tych samych fikcyjnych danych.

Jeżeli L oznacza wszystkie ważne odczyty poniżej określonego zakresu, a L2 tylko część tych odczytów spełniającą dodatkowy warunek, to każdy odczyt L2 należy jednocześnie do L. W takim zapisie L + L2 prowadzi do podwójnego liczenia. Możemy wyróżnić część pozostałą L1, definiując ją jako L bez L2. Wtedy L1 i L2 są rozłączne, a ich suma daje L. Analogiczne rozróżnienie stosujemy do H1 i H2. Taki rozkład jest poprawny, jeśli podzbiory rzeczywiście wyznaczono według tej samej definicji, na tym samym zestawie ważnych odczytów, w tym samym okresie i dla tej samej karty.

W rzeczywistych raportach nazwy pól i ich zakres mogą się różnić. Część prezentacji podaje łączne odczyty poniżej czy powyżej granicy, a część przedziały niepokrywające się. Nie należy zakładać, że wszystkie wiersze raportu są rozłączne na podstawie tego, że zapisano je osobno lub pokazano różnymi kolorami. Ważna jest legenda, jednostka, odniesienie do okresu obserwacji i definicja mianownika. W standaryzowanych metrykach CGM wyróżnia się wartości dotyczące czasu poniżej, w zakresie i powyżej, a dodatkowe poziomy umożliwiają szczegółowszą charakterystykę odczytów [1]. Jedna wyróżniona szczególna podkategoria może już mieścić się w sumie nadrzędnej.

Aby ćwiczenie było jednoznaczne, przyjmujemy 100 planowanych pól obserwacyjnych o jednakowej długości; każde pole w modelu ma dokładnie jeden ważny odczyt albo status braku. Liczba ważnych odczytów to N. Rozłączne grupy L1, L2, R, H1, H2 sumują się do N. Odsetek odczytów w grupie to jej liczebność podzielona przez N, pomnożona przez 100. Pokrycie modelowego okresu to N/100 × 100%. Jeśli rzeczywiste odczyty nie są równomierne w czasie, same liczebności nie muszą odtwarzać czasu w danej kategorii; należałoby znać sposób obliczania przez system. W tej stacji nie modelujemy nieregularnej rejestracji ani uzupełniania braków.

Luka w danych nie jest odczytem w kategorii R, L albo H. Nie ma pewności, do której z tych kategorii należałyby nieuzyskane odczyty. Stwierdzenie „R to 60% ważnych odczytów” i stwierdzenie „60% całego zaplanowanego okresu jest udokumentowane jako R” mają różne mianowniki. W modelu jednokrokowym oba można podać, jeżeli właściwie opiszemy ich znaczenie, ale nie wolno utożsamiać ich z pełnym przebiegiem całego okresu. Sam wysoki udział jednej kategorii nie dowodzi kompletnego pokrycia obserwacji, a duże pokrycie nie gwarantuje prawidłowej interpretacji ani jakości poszczególnych odczytów.

## 2. Rozwiązany przykład

Karta W: 100 planowanych pól, z których 80 ma ważny odczyt. W 12 z nich modelowy odczyt należy do L; spośród tych 12 cztery należą do L2. R obejmuje 48 odczytów, a H obejmuje 20, w tym H2 = 8. Poniższe dwa zapisy tego samego zbioru są równoważne:

| Kategoria łączna | Liczba | Rozłączne podkategorie |
|---|---:|---|
| L | 12 | L1 = 8, L2 = 4 |
| R | 48 | R = 48 |
| H | 20 | H1 = 12, H2 = 8 |
| Brak | 20 | brak ważnego odczytu |

Suma rozłącznych kategorii ważnych odczytów: 8 + 4 + 48 + 12 + 8 = 80. Suma trzech kategorii łącznych L + R + H również wynosi 80. Natomiast dodanie do tej sumy L2 i H2 daje 92, co nie stanowi liczby ważnych odczytów. Właśnie tutaj nastąpiło podwójne liczenie. Względem N = 80 odsetki rozłącznych kategorii wynoszą 10%, 5%, 60%, 15%, 10%. Sumują się do 100% ważnych odczytów. Udział udokumentowanych pól R względem pełnego okresu to 48%, natomiast pokrycie wynosi 80%. Nie opisujemy pozostałych 20 pól jako odczytów R ani żadnej innej klasy. Nie wnioskujemy też o stanie zdrowia.

W tym przypadku gdyby ktoś podał „L 15%, L2 5%, R 60%, H 25%, H2 10%” i dodał wszystkie liczby, otrzymałby 115%. Zasady arytmetyczne są poprawne dla każdego odsetka oddzielnie, a błąd powstaje poprzez sumowanie kategorii zagnieżdżonych. Raport z sumą ponad 100% nie musi oznaczać, że wszystkie liczby źródłowe są błędne. Może oznaczać, że zestawiono pola obliczone dla części i całości tego samego zbioru. Trzeba zachować legendę i rozdzielić kategorie przed dalszym rachunkiem.

## 3. 🗺️ Diagram

```mermaid
flowchart TD
 A["Raport: liczba wszystkich ważnych odczytów"] --> B["Sprawdź, czy pola są rozłączne czy zagnieżdżone"]
 B --> C["Wspólna skala i ten sam okres?"]
 C -->|Nie| D["Zatrzymaj agregację; zapisz ograniczenie"]
 C -->|Tak| E["Odejmij część zagnieżdżoną od kategorii łącznej"]
 E --> F["Sprawdź sumę rozłącznych kategorii"]
 F --> G["Oblicz procenty z tego samego mianownika"]
 G --> H["Zapisz także brakujące obserwacje, bez diagnozy"]
```

Alternatywa tekstowa: sprawdź liczbę ważnych odczytów i legendę; rozpoznaj, czy pola są rozłączne czy zagnieżdżone. Jeżeli pochodzą z różnych okresów lub skal, przerwij agregację i zapisz ograniczenie. Przy zgodnych danych odejmij część zagnieżdżoną od kategorii łącznej, sprawdź sumę rozłącznych grup, oblicz procenty z jednego mianownika i odnotuj braki. Nie jest to ścieżka rozpoznawania ani leczenia.

## 4. ✍️ Zadanie samodzielne

Każda karta obejmuje 100 planowanych pól. W kartach A i B L2 i H2 są potwierdzonymi podzbiorami L i H. Karta C zawiera raport niespójny. Karta D zawiera pole od innej sesji.

| Karta | N ważnych | L łącznie | w tym L2 | R | H łącznie | w tym H2 | Kontekst |
|---|---:|---:|---:|---:|---:|---:|---|
| A | 100 | 10 | 3 | 70 | 20 | 5 | kompletna |
| B | 60 | 6 | 2 | 42 | 12 | 3 | 40 braków |
| C | 80 | 12 | 15 | 48 | 20 | 8 | wszystkie liczby z tej samej karty |
| D | 80 | 12 | 4 | 48 | 20 | 8 | liczba H2 pochodzi z innej sesji |

A. Dla A i B odtwórz pięć rozłącznych kategorii. Zapisz sumę, procent każdej kategorii względem N, pokrycie i liczbę brakujących pól. Porównaj R w A oraz B: czy jednakowy odsetek ważnych odczytów oznacza jednakową liczbę odczytów lub pełne pokrycie?

B. W C suma trzech kategorii łącznych jest poprawna, ale jedna podkategoria nie spełnia warunku zagnieżdżenia. Wskaż niespójność i wyjaśnij, dlaczego proste odejmowanie dawałoby niemożliwą liczebność. Czy można zatwierdzić pełny pięciokategoryjny rozkład? 

C. W D arytmetyka wydaje się możliwa. Wskaż, której pary nie wolno traktować jako zgodnej w tej sesji. Czy można obliczyć prawidłową sumę trzech kategorii łącznych? Czy można odtworzyć pełny pięciokategoryjny podział na podstawie tych danych?

D. Przygotuj krótką notatkę przekazową dla wszystkich czterech kart. Uwzględnij pokrycie, podstawę procentów i źródło rozbieżności. Nie przypisuj kategorii nieuzyskanym odczytom. Napisz, dlaczego sam udział R nie stanowi podstawy decyzji o leczeniu.

E. Z materiałów [1] i [2] wskaż, jakie dwa odrębne aspekty informacji raportowej uzasadniają podawanie rozkładu oraz pokrycia. Wyjaśnij, dlaczego publiczny webinar [3] jest pomocą komunikacyjną, ale nie zastępuje źródeł i indywidualnej oceny.

## 📚 Źródła

1. Battelino i współautorzy, [Clinical Targets for Continuous Glucose Monitoring Data Interpretation: International Consensus on Time in Range](https://pmc.ncbi.nlm.nih.gov/articles/PMC6973648/) (międzynarodowe, 2019, angielski, konsensus). Tabela 2 opisuje rozdzielne metryki pokrycia i kategorii czasowych; nie używamy klinicznych celów w kartach.
2. ADA, [Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises: Standards of Care 2027](https://diabetesjournals.org/care/article/50/Supplement_1/S144/173032/6-Glycemic-Goals-Hypoglycemia-and-Hyperglycemic) (USA, wydanie 2027 opublikowane w grudniu 2026, angielski, wytyczne). Znaczenie metryk CGM w kontekście indywidualnej oceny, nie źródło zaleceń terapii w stacji.
3. 📺 American Diabetes Association, [Time In Range in the clinic: Use in clinical care and Diabetes Self-Management Education](https://www.youtube.com/watch?v=w8H7xVIIji8) (USA, ok. 2021, angielski, webinar). Metadane potwierdzają temat TIR i edukacji; pełnego odtworzenia ani praw do ponownego użycia nie potwierdzono. Tylko link, nie kopiujemy materiału. Film nie zastępuje konsensusu ani oceny klinicznej. 
4. Polskie Towarzystwo Diabetologiczne, [Zalecenia PTD](https://ptdiab.pl/zalecenia-ptd) (Polska, wykaz stanowisk, polski/angielski), źródło lokalnego kontekstu; przed wykorzystaniem poza zajęciami sprawdzić aktualną wersję. Nie dodano niepotwierdzonych źródeł z pozostałych regionów.

Źródła i metadane sprawdzono 25.12.2026. Zadanie wymaga niezależnej recenzji i próby importu Moodle; nie wykonano importu.
