# 5.1 — Zadanie oceniane: rozkład modelowy a zaobserwowany w genetyce

## 🎯 Cel i organizacja

W tej pracy uczestnik analizuje cztery fikcyjne zestawy kart z symbolami alleli. Nie są to dane ludzi, zwierząt ani rzeczywistych organizmów; litery nie oznaczają chorób, cech osobistych ani znanych genów. Nie wykonuje się żadnego doświadczenia biologicznego, pobierania materiału ani modyfikowania organizmów. Wszystkie liczby stanowią element symulacji na arkuszu. Celem jest umiejętność oddzielenia matematycznego oczekiwania od konkretnego spisu obserwacji, a także opis warunków potrzebnych do stosowania modelu. Zadanie nie służy obliczaniu indywidualnego ryzyka genetycznego. Interpretacja badań rzeczywistych wymaga odrębnych kompetencji, sprawdzenia źródeł i właściwego kontekstu.

Przewidywany czas pracy dydaktycznej: około jednej godziny, z możliwością wydłużenia. Potrzebne są kartka, cztery kolorowe lub opisane słownie karty, ołówek i kalkulator zwykły. Kolor nie jest konieczny; wszystkie informacje mają etykiety literowe. Można wykonać zadanie w edytorze tekstu, podyktować odpowiedzi lub posługiwać się tabelami. Oceniane jest rozumowanie, nie wygląd pisma, tempo liczenia i zgodność z jednym formatem graficznym. W każdej stacji przygotuj krótkie zdanie końcowe, które zawiera podstawę wniosku i jego granicę. Każda stacja daje trzy punkty. Łącznie można zdobyć dwanaście punktów.

## 📖 Podstawy

Genotyp opisuje warianty informacji w określonym miejscu, fenotyp natomiast dotyczy obserwowalnych cech. W modelu jednego locus z dwiema wersjami symboli można użyć trzech zapisów AA, Aa i aa. Nie należy jednak utożsamiać wszystkich zapisów genetycznych z tym prostym przykładem. W biologii występują różne układy chromosomalne, interakcje, zależności między loci oraz wpływy środowiska. Właśnie dlatego w naszym ćwiczeniu najpierw sprawdza się, co autor arkusza założył. Pojęcia modelowe powinny być traktowane jako narzędzie do uporządkowania myślenia, a nie automatyczna klasyfikacja jednostki.

Dla dwóch źródeł symboli A lub a założenie równych szans i niezależnej kombinacji daje cztery równoważne pola. AA pojawia się raz, Aa dwa razy, aa raz. Zapis aA w tej uproszczonej notacji traktujemy tak samo jak Aa, lecz zachowujemy pochodzenie kart w osobnych kolumnach. Rozkład 1:2:1 dotyczy symboli łączonych w pary, a nie liczby obserwowalnych kategorii. Jeśli reguła oznaczenia fenotypu wyróżnia jedynie obecność A, to AA i Aa należą do jednej kategorii. Jeśli reguła oznaczenia rozróżnia każdy zapis, wyjdą trzy kategorie. Samo zestawienie par nie mówi, która z tych reguł będzie właściwa. Reguła musi zostać ujawniona osobno.

Oczekiwana częstość to własność modelu, a nie nakaz, by mała grupa kart zawsze zawierała proporcjonalną reprezentację każdej możliwości. Obserwacja to zliczanie faktycznie zapisanych kart. Brak danych, karta nieodczytana i karta odczytana jako określona kategoria są odrębne. Właściwa interpretacja podaje mianownik, kryterium włączenia oraz zakres twierdzenia. Zasada niezależnej kombinacji ma określone warunki; dwa zbiory symboli mogą mieć takie same rozkłady brzegowe, ale różne rozkłady wspólne.

```mermaid
flowchart LR
 A["Dwa symbole: A/a"] --> B["Pary możliwych zapisów"]
 B --> C["Model: warunek równej szansy"]
 C --> D["Rozkład: 1:2:1"]
 D --> E["Obserwacje: liczebności osobno"]
 E --> F["Wniosek ograniczony do modelu"]
```

**Opis alternatywny:** Od dwóch symboli przechodzi się do listy par, następnie przypisuje warunek równych szans, oblicza rozkład modelowy i oddzielnie zestawia obserwacje. Ostatni krok to wniosek ograniczony do podanych założeń. Schemat własny, nie przedstawia danych biologicznych.

## 🧩 Praktyka — cztery stacje

### A. Cztery pola, trzy zapisy i dwie kategorie

Arkusz A0 zawiera dwa źródła, każde z równą możliwością pojawienia się A albo a. Autor modelu informuje dodatkowo, że symbole obu źródeł są kombinowane niezależnie. Narysuj tabelę, w której pierwszy symbol zajmuje wiersz, a drugi kolumnę. Zapisz identyfikatory źródeł, aby nie pomylić par uporządkowanych i kategorii zbiorczych. Użyj poniższych nagłówków i wpisz w pola symbole par oraz przypisaną każdej kombinacji część całości.

| Źródło P / źródło Q | A | a |
|---|---|---|
| A | … | … |
| a | … | … |

W oddzielnym wierszu zestaw liczbę pól przypadających na AA, Aa oraz aa. Wskaż, skąd bierze się liczba dwa w kategorii mieszanej i dlaczego nie oznacza ona większej szansy pojedynczego pola. Nie zmieniaj znaczenia liter w trakcie zadania. Następnie zastosuj dwie różne konwencje etykiet: reguła R1 nadaje etykietę „okrąg” parom zawierającym co najmniej jedno A, a pozostałej parze etykietę „kwadrat”; reguła R2 nadaje niezależne nazwy „dwie A”, „mieszana”, „dwie a”. Wykaż, że model kombinacji nie zmienia się po zmianie reguły etykietowania. Zapisz dwie tabele częstości, nie mieszając etykiet z symbolami.

Kolega przedstawia tylko wynik „trzy okręgi, jeden kwadrat” i mówi, że wszystkie trzy okręgi mają identyczny zapis pary. Oceń jego twierdzenie. Przygotuj zdanie, które będzie poprawne zarówno dla osoby czytającej samą tabelę, jak i dla osoby, która zobaczyła wyłącznie rysunek. Wyjaśnij również, dlaczego w tym zadaniu podobna zewnętrzna etykieta nie świadczy automatycznie o identyczności wewnętrznego zapisu. Nie przenoś samodzielnie tej konwencji na jakąkolwiek cechę człowieka.

### B. Oczekiwanie modelowe i arkusz obserwacji

Arkusz B0 został opisany jako osiem zapisanych i odczytanych kart. Wyłącznie dla tego scenariusza autor deklaruje, że używa tego samego modelu co w stacji A. Odczyty są następujące: AA, Aa, AA, aA, aa, AA, Aa, AA. Przepisz każdą kartę z numerem od pierwszej do ósmej. Najpierw przygotuj trzy liczebności obserwowane z zachowaniem reguły grupowania Aa i aA. Następnie oblicz liczebności modelowo oczekiwane dla ośmiu kart, zakładając cztery równoważne pola. Nie wpisuj rozkładu obserwowanego do kolumny oczekiwanej.

| Kategoria | Modelowa część | Oczekiwane dla 8 | Obserwowane dla 8 |
|---|---|---|---|
| AA | … | … | … |
| Aa/aA | … | … | … |
| aa | … | … | … |

Zwróć uwagę, że suma każdej kolumny powinna być zgodna z jej własnym mianownikiem. Wybierz kategorię z największą rozbieżnością liczbową. Wyjaśnij, dlaczego przy pomocy samego arkusza nie można stwierdzić, czy model został zastosowany nieprawidłowo, czy rozbieżność jest skutkiem zmienności zestawu. Uczestnik nie ma obowiązku przeprowadzać formalnego testu statystycznego. Nie wymyślaj dodatkowych danych o sposobie generowania kart.

Wersja B1 zawiera jeszcze dwie pozycje, z których pierwszej nie odczytano, a druga istnieje jedynie jako zapowiedź na liście. Osoba sporządzająca raport dopisała obie pozycje jako aa. Zidentyfikuj istotę błędu: zapowiedź, obecność rekordu i przypisanie kategorii to trzy różne stany. Zapisz dwa zdania: jedno o ośmiu odczytanych kartach i drugie o pokryciu dziesięciu zaplanowanych pozycji. Czy możesz podać odsetek aa dla wszystkich dziesięciu bez dodatkowych założeń? Zamiast domyślać się symbolu, wskaż rodzaj brakującej informacji. Rozdziel liczebność czytelnych kart od liczebności miejsc w planie.

### C. Dwie cechy opisowe: margines nie wystarcza

Arkusz C1 zawiera osiem kart o dwóch polach X oraz Y. Pole X przyjmuje symbol P albo p, pole Y przyjmuje Q albo q. Kartom przydzielono kombinacje PQ, Pq, pQ, pq po dwie każdej. Wersja C2 jest również zestawem ośmiu kart, ale posiada tylko cztery PQ i cztery pq. Oba arkusze są kompletne w zakresie opisanych symboli. Uczestnik nie potrzebuje modelu dziedziczenia biologicznego do wykonania tego ćwiczenia, ponieważ porównuje gotowe abstrakcyjne tablice.

Narysuj oddzielną tabelę dla każdego arkusza. Zlicz symbole P i p bez patrzenia na pole Y, potem zlicz Q i q bez patrzenia na pole X. Następnie zapisz cztery liczebności wspólne. Porównaj tablice, a nie tylko sumy wierszy i kolumn. Kolega widząc takie same rozkłady obu pojedynczych pól mówi, że układ par w obu arkuszach jest identyczny. Zapisz kontrprzykład, wskazując jedno konkretne pole wspólne, którego liczba jest różna. Wskaż także kombinację, która znajduje się w pierwszym arkuszu, lecz nie pojawia się w drugim.

Zaproponuj minimalny zestaw danych potrzebnych do odróżnienia tych dwóch układów, jeżeli otrzymujesz jedynie podsumowania marginesowe. Możesz użyć tablicy dwuwymiarowej albo listy numerów kart zawierających oba pola. Uzasadnij, dlaczego niezależne zestawienie marginalne nie jest równoznaczne z dowodem niezależności wspólnego układu. Nie przypisuj arkuszom mechanizmu biologicznego. Liczebności C1 oraz C2 są wyłącznie wymyśloną ilustracją różnicy pomiędzy wspólną a brzegową strukturą informacji; nie są rzeczywistą analizą sprzężenia genów.

### D. Recenzja komunikatu i kontrola granic

Otrzymujesz cztery kartki informacyjne do fikcyjnej tablicy dydaktycznej. Pierwsza głosi: „Rozkład oczekiwany 1:2:1 oznacza, że w każdych czterech kartach na pewno będzie dokładnie jedna AA”. Druga głosi: „Dwie karty mają etykietę okrąg, więc muszą zawierać te same symbole”. Trzecia głosi: „Brzegowe częstości dwóch pól są równe, więc układ kombinacji jest z pewnością niezależny”. Czwarta głosi: „Nie ma odczytu jednej karty, dlatego przypiszmy ją do najrzadszej kategorii”.

Przygotuj dla każdej kartki krótką recenzję. Zapisz najpierw, czy problem polega na pomieszaniu oczekiwania z obserwacją, etykiety z zapisem, rozkładu brzegowego ze wspólnym czy braku informacji z wynikiem. Następnie powiąż kartkę ze stacją A, B lub C oraz wskaż przykład, który pozwala zobaczyć błąd bez potrzeby powoływania się na niesprawdzone informacje. Na koniec sporządź jeden spójny komunikat dla czytelników o następującej strukturze: założenie modelu; liczebności obserwowane; kryterium etykietowania; elementy, których nie wiemy.

Wyobraź sobie, że komunikat zostanie przeniesiony do innego podręcznika bez wcześniejszego rozdziału. Uzupełnij go tak, aby pozostało jasne, co oznacza litera A, jaka jednostka jest zliczana oraz które informacje dotyczą jedynie skonstruowanego modelu. Nie przedstawiaj abstrakcyjnych kategorii jako etykiet ludzi. W realnej pracy edukacyjnej łatwo jest utracić kontekst podczas kopiowania pojedynczego obrazka. Opis powinien sam wskazywać, że materiał nie jest testem medycznym, schematem leczenia ani przewidywaniem cech konkretnej osoby.

## 🎬 Materiały do krytycznego porównania

- [OpenStax, Biology 2e, 12.3 Laws of Inheritance](https://openstax.org/books/biology-2e/pages/12-3-laws-of-inheritance) — podręcznik akademicki, EN, opis segregacji i warunków niezależnej kombinacji. Wykorzystaj do kontroli zakresu modelu.
- NHGRI, hasła [Genotype](https://www.genome.gov/genetics-glossary/genotype), [Allele](https://www.genome.gov/genetics-glossary/Allele), [Phenotype](https://www.genome.gov/genetics-glossary/Phenotype) — słownik instytucjonalny, EN, rozróżnienie terminów.
- [Mendelian inheritance: two genes | 6/17 | UPV](https://www.youtube.com/watch?v=AJNDMJAEKPQ) — Universitat Politècnica de València, Hiszpania, 2017 (według indeksu), tytuł EN; język ścieżki niepotwierdzony. Obserwuj rozróżnienie kombinacji i wyniku.
- [1a Lei de Mendel | Prof. Paulo Jubilut](https://www.youtube.com/watch?v=4c3bEWWvA9c) — Brazylia, PT, 8.03.2020; materiał edukacyjny, sprawdź sposób przedstawienia tabeli Punnetta i nie traktuj uproszczeń jako uniwersalnych zasad genetyki.
- [Mendelian genetics and Punnett squares](https://www.youtube.com/watch?v=UeyYGeg-jDI) — Osmosis/Elsevier, EN, 2025 według indeksu, pomocnicze wprowadzenie wizualne. Materiał nie jest wykorzystywany jako porada dla indywidualnych przypadków.

Sprawdzono publicznie dostępne metadane 26.12.2026; odtworzenie i napisy nie zostały potwierdzone. Licencje filmów niepotwierdzone, wyłącznie linki, bez kopiowania nagrań. Podstawą oceny są wyżej wskazane źródła akademickie i instytucjonalne, a nie popularność materiału w mediach społecznościowych.

## 📱 Interaktywny materiał

[Mapa modelu i obserwacji — H5P](../../h5p/5_1_ocena_model_obserwacja.h5p): cztery pola odkrywania, cztery fazy ręczne, autorska animacja pomocnicza bez zapętlenia, trzy pytania z feedbackiem. Dostępny odpowiednik tekstowy to stacje A–D oraz objaśnienia. Pakiet treści wymaga bibliotek zgodnych z manifestem; walidacja statyczna nie oznacza sprawdzenia renderu Moodle.
