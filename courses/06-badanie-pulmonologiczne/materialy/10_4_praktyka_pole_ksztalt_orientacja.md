# 10.4 — Ćwiczenie formujące: powierzchnia, kształt i ograniczenia papierowego pola zadania

**Moduł 10, temat 10.4: trening siłowy i funkcjonalny — analiza warunków czynności codziennych.** Samodzielna praktyka logiczno-przestrzenna, nieoceniana, 60–80 min. Wszystkie przykłady to fikcyjne geometryczne plansze katalogowania papierowych kart. Nie przedstawiają ludzi, wymiarów ciała, zakresów ruchu, wyposażenia medycznego, urządzeń wspomagających, parametrów wysiłku, technik ruchowych, planów treningowych ani wytycznych dostępności architektonicznej. Nie wykonujemy żadnej czynności ruchowej. Nie jest to ćwiczenie rehabilitacyjne ani wskazanie do terapii; wymaga recenzji dydaktycznej przed wykorzystaniem w kursie.

## 🎯 Odróżnij wymaganie zadania od właściwości obiektu i otoczenia

Rozumienie funkcjonalnego charakteru zadania wymaga uwzględnienia środowiska, w którym jest ono podejmowane. WHO w Międzynarodowej Klasyfikacji Funkcjonowania, Niepełnosprawności i Zdrowia (ICF) wskazuje rolę czynników środowiskowych. Przywołujemy tę ideę wyłącznie jako kontekst edukacyjny, nie wykonujemy kodowania ICF ani nie badamy zdolności konkretnej osoby. Tutaj pytamy o abstrakcyjne warunki geometryczne: pole całkowite prostokątnego obszaru, dostępne pole po uwzględnieniu zakrytych kratek, orientację papierowej figury i możliwość dopasowania kształtu do jawnie opisanego obszaru. To cel odrębny od liczenia tempa, ciągłości i czasu działania.

Pole prostokąta to iloczyn jego dwóch wymiarów, a obwód to suma długości boków. OpenStax omawia te wielkości w podstawowym podręczniku matematyki. Nasza plansza ma umowne kratki, nie rzeczywiste jednostki długości lub parametry stanowiska pracy. Prostokąt 2×6 zajmuje tyle samo kratek co prostokąt 3×4: dwanaście. Różnią się jednak wymiarami i mogą inaczej pasować do tej samej koperty o danym kształcie. Aby ocenić dopasowanie, trzeba znać nie tylko powierzchnię, ale także układ wolnych kratek i dozwolone orientacje.

| Pole | Pytanie | Jednostka/model |
|---|---|---|
| P — powierzchnia | Ile kratek ma pole całkowite, zajęte i wolne? | kwadraty umowne |
| K — kształt | Czy wolne kratki tworzą prostokąt wymaganej wielkości? | liczba kolumn i wierszy |
| O — orientacja | Czy dopuszczono zamianę kierunku boków o 90° na papierze? | orientacja figury |
| Z — zakres zadania | Jakie reguły i obszary pozostają obowiązkowe? | oznaczony wariant modelu |

Wszystkie kratki są jednakowe. Figury w zadaniach są sztywne jako obiekty matematyczne; nie dzielimy ich, nie nakładamy na siebie i nie wychodzimy poza pola. Graniczne stykanie boków jest dozwolone w naszym modelu. Jeśli dopuszczono obrót, wolno zamienić szerokość z wysokością przez matematyczny obrót o 90°. Nie jest to instrukcja fizycznego obracania przedmiotu lub wykonywania ruchu. Nie dopuszczamy obrotów po przekątnej ani w przestrzeni trójwymiarowej. Zajęte kratki w modelu są niedostępne dla karty. Nie mają nic wspólnego z rzeczywistymi barierami architektonicznymi lub biologicznymi ograniczeniami.

Warto podkreślić jeszcze jedną granicę: dopasowanie prostokąta do wolnego obszaru jest wnioskiem o fikcyjnym modelu, nie o umiejętności osoby. Dwie różne plansze mogą dawać różne rezultaty dla identycznej figury. Wtedy różnica wynika z warunków określonych w zadaniu, nie z dowodu zmiany zdolności człowieka. Gdy brakuje informacji o rozmiarze albo zajętości kratek, należy pozostawić wynik warunkowy i opisać braki.

![P/K/O/Z: powierzchnia, kształt, orientacja i zakres planszy](../assets/10_4_praktyka_mapa_pola.svg)

[H5P: cztery pola dopasowania](../h5p/10_4_praktyka_mapa_pola.h5p) — cztery hotspoty, cztery fazy nawigacji z autorską animacją jednokrotną oraz trzy pytania z feedbackiem. Dostępny bez animacji odpowiednik: tabela, przykład i klucz. Pakiet utworzono oraz sprawdzono statycznie, nie potwierdzono renderu ani importu do Moodle.

## ✍️ Przykład rozwiązany: wolne pole nie gwarantuje dopasowania

Fikcyjna plansza A obejmuje 6 kolumn i 4 wiersze. Zajęte są w całości kolumny 3 i 4. Każda kratka ma jednostkowe pole. Używamy karty prostokątnej 3×2; dopuszczamy zmianę orientacji 90°.

| wiersz | k1 | k2 | k3 | k4 | k5 | k6 |
|---|---|---|---|---|---|---|
| 1 | . | . | X | X | . | . |
| 2 | . | . | X | X | . | . |
| 3 | . | . | X | X | . | . |
| 4 | . | . | X | X | . | . |

Kropka oznacza wolną kratkę, X — zajętą. Pole całkowite to 6×4=24, zajęte 2×4=8, wolne 16. Karta ma pole 6, więc wolnych kratek jest więcej, niż karta wymaga powierzchni. Jednak każda z dwóch wolnych części ma szerokość dwóch kolumn. Przy wymaganej orientacji 3 kolumny i 2 wiersze karta nigdzie nie mieści się: nie ma trzech sąsiadujących kolumn w żadnej wolnej części. Po zamianie orientacji karta ma szerokość 2 i wysokość 3. Mieści się np. w kolumnach 1–2, wierszach 1–3. Ta zmiana jest tylko wyborem innej geometrycznej reprezentacji, nie zmianą karty ani jej pola. Wynik jest zależny od umowy dotyczącej orientacji.

Jeżeli w innym modelu tej samej planszy nie wolno zamieniać orientacji, prawidłowy wynik brzmi „brak dopasowania w dozwolonej orientacji”, mimo że sześć wolnych kratek można znaleźć w wielu nieprostokątnych konfiguracjach. Nie należy go zastępować zdaniem o niewystarczającej powierzchni: powierzchni jest 16, przeszkodą jest układ i ograniczenie orientacji. Właściwy opis rozróżnia przyczynę geometryczną od wyniku.

```mermaid
flowchart TD
 A[P: oblicz pole całkowite i wolne] --> B[K: sprawdź układ sąsiadujących kratek]
 B --> C[O: sprawdź dozwolone orientacje]
 C --> D[Z: potwierdź zgodność z wariantem planszy]
 D --> E[Podaj miejsce lub przyczynę braku]
 C --> F[Brak danych: pozostaw warunkowy wynik]
```

Alternatywa: najpierw sprawdź pole, ale nie kończ na jego liczbie; przeanalizuj układ wolnych kratek, sprawdź regułę orientacji i podaj jawne miejsce dopasowania. Jeżeli nie znasz reguły lub zajętości, zaznacz brak danych. Nic z tego schematu nie jest poradą rehabilitacyjną.

## 🧩 Pięć stanowisk papierowych

### 1. Ta sama powierzchnia, różne kształty

Plansza B to prostokąt 5 kolumn × 3 wiersze bez zajętych kratek. Mamy trzy karty:

| karta | szerokość × wysokość | orientacja |
|---|---|---|
| B1 | 6×2 | tylko podana |
| B2 | 4×3 | tylko podana |
| B3 | 3×4 | tylko podana |

Oblicz pole, obwód i stan dopasowania każdej karty. Pole planszy również oblicz. Czy wszystkie karty mają identyczne pole? Które mieszczą się w podanej orientacji? Zapisz przykładowy zakres kolumn i wierszy dla każdego udanego dopasowania. Następnie dla każdej rozważ osobno możliwość zamiany szerokości z wysokością. Czy B1 zacznie się mieścić? Czy B3? Nie dziel kart ani nie układaj ich jednocześnie, ponieważ pytanie dotyczy osobnego dopasowania każdej z nich.

Napisz zdanie wyjaśniające różnicę między warunkiem koniecznym dotyczącym powierzchni i warunkami dotyczącymi kształtu. Czy wartość obwodu sama rozstrzyga wynik? Wymyśl jeszcze jeden prostokąt o polu 12, który nie pasuje do planszy 5×3 nawet po obrocie. Zapisz jego wymiary, a nie rzeczywistą kartę w centymetrach.

### 2. Układ przeszkód: dwa identyczne pola wolne

Plansze C1 i C2 mają po 5×4 kratki. C1 ma zajętą kolumnę 3 w całości. C2 ma zajętą kolumnę 1 w całości. W obu przypadkach karta C0 ma szerokość 3 i wysokość 3, bez obrotu (jest kwadratowa).

| plansza | liczba zajętych kratek | wolne części |
|---|---:|---|
| C1 | 4 | kolumny 1–2 oraz 4–5 |
| C2 | 4 | kolumny 2–5 |

Narysuj oba warianty na kratkach, zaznacz pole całkowite i pole wolne. Sprawdź, czy C0 mieści się w C1 i C2, mimo iż liczba wolnych kratek jest identyczna. Jeśli tak, wskaż zakres kolumn i wierszy. Jeśli nie, wyjaśnij dlaczego nie wystarczy przesunąć karty wewnątrz żadnej części. Zapisz dwie alternatywy opisowe dla osoby niewidzącej diagramu. Zamiast „obszar po lewej” podaj jednoznaczne zakresy numerowanych kolumn i wierszy.

Dodatkowo rozważ pojedynczą kartę 2×4 dla C1 i C2. Oblicz jej pole i wskaż, czy można ją zmieścić w każdym wariancie. Nie przypisuj braku dopasowania kwadratu do ogólnej niedostępności całej planszy. Wynik zależy również od kształtu konkretnego zadania.

### 3. Pole wspólne i zakaz nakładania

Plansza D ma 5 kolumn i 4 wiersze, żadnych zajętych kratek. Chcemy sprawdzić, czy zadany układ dwóch kart jest zgodny z regułą braku nakładania. D1 zajmuje kolumny 1–3, wiersze 1–2. D2 zajmuje kolumny 3–5, wiersze 2–3.

Oblicz pole każdej karty, pole przecięcia, sumę pól i pole unii. Czy suma 12 oznacza, że w aktualnym układzie zostało zajętych 12 różnych kratek? Podaj konkretną kratkę wspólną oraz powód, dla którego układ jest niedopuszczalny. Nie zmieniaj wymiarów kart. W osobnym wariancie zaproponuj poprawne rozmieszczenie obu na tej samej planszy, zachowując szerokość i wysokość. Oblicz wtedy liczbę zajętych i wolnych kratek.

Wersja D3 zachowuje kartę D1, natomiast D2 ma zostać umieszczona w kolumnach 3–5, wierszach 3–4. Czy samo stykanie boków w naszym modelu narusza regułę? Pokaż to na przedziałach kolumn i wierszy. Jeśli wprowadziłbyś inną umowę wymagającą dodatkowej wolnej kratki pomiędzy kartami, byłoby to odrębne zadanie; nie zmieniaj warunków potajemnie.

### 4. Dodatkowe wymaganie oznaczonego pola

Plansza E ma 6 kolumn × 4 wiersze. Nic nie jest zajęte, ale na wierszu 1, kolumnach 1–6, znajduje się jawnie oznaczony pas informacji, który musi pozostać widoczny. Karta K ma wymiary 4×3. Karta L ma 3×4. W modelu E1 zabroniono zasłaniania pasa informacji, lecz nie zakazano obrotu o 90°. W modelu E2 nie ma warunku widoczności tego pasa (inne zadanie, ta sama powierzchnia).

Policz pole całkowite, fizycznie puste i dostępne według reguły E1. Sprawdź, czy K i L mieszczą się osobno w E1 bez obrotu, a potem z obrotem. W E2 sprawdź obie karty w pierwotnej orientacji. Zapisz wszystkie wyniki w tabeli z wybranymi zakresami kolumn i wierszy. Czy E1 oznacza, że wiersz 1 jest fizycznie zajęty? Nie: w naszej umowie jest zastrzeżony ze względu na wymaganie informacyjne. Czy pominięcie warunku widoczności w E2 zmienia samą powierzchnię planszy?

Przygotuj podpis dla czytelnika, który widzi jedynie liczbę 24. Odróżnij całkowite pole, puste pole oraz pole dopuszczalne w zadaniu. Wyjaśnij, dlaczego to nie są informacje o człowieku lub rzeczywistej przestrzeni. Dodatkowo rozważ kartę M 5×4: występujące pole 20 nie wystarcza do E1 z uwagi na 18 dostępnych kratek. W E2 sprawdź jej dopasowanie.

### 5. Niepełny obraz planszy i rozstrzygnięcie warunkowe

Fikcyjna plansza F ma 5×4 kratki. W kolumnie 3 wiersze 1–2 są potwierdzone zajęte, wiersze 3–4 w tej kolumnie są nieczytelne. Wszystkie inne kratki potwierdzono jako wolne. Rozważ kartę F0 3×2 z niedopuszczonym obrotem.

Wypisz dwie możliwości: F1, gdy oba nieczytelne pola są wolne; F2, gdy oba są zajęte. Dla każdej możliwości oblicz pole wolne i wskaż, czy istnieje dopasowanie karty. Jeśli tak, podaj przykładowy obszar. Jeśli nie, podaj przyczynę. Czy liczba potwierdzonych wolnych kratek jest już wystarczająca do potwierdzenia dopasowania? Odróżnij warunek pola od warunku kształtu. Jeśli tylko jedna z dwóch nieczytelnych kratek jest wolna, sprawdź, czy wystarczy ona do wypełnienia pełnego prostokąta F0. Nie zastępuj nieznanych kratek domysłem tylko dlatego, że na zdjęciu wyglądają podobnie.

Napisz tekst odczytu z jawnym statusem: co jest pewne, co jest warunkowe i jaka informacja rozstrzygnie wynik. Pytanie do autora powinno dotyczyć konkretnie kolumny 3 i wierszy 3–4, bez sugerowania odpowiedzi. Następnie zaprojektuj własny prostokątny model dwóch plansz o identycznym polu, ale innym rozmieszczeniu dwóch zajętych kratek. Dla jednej wybranej karty sprawdź dopasowanie. Jeśli uzyskasz ten sam wynik dla obydwu, poszukaj innego kształtu lub zaakceptuj wynik, podając logiczne uzasadnienie. Nie przenoś układu do rzeczywistego otoczenia, ćwiczeń lub oceny człowieka.

## 🔗 Źródła i materiały multimedialne

- [WHO — International Classification of Functioning, Disability and Health (ICF)](https://www.who.int/standards/classifications/international-classification-of-functioning-disability-and-health/), EN, ogólny kontekst czynników środowiskowych; nie stosujemy kodów ani kwalifikatorów do osób.
- [OpenStax — Prealgebra 2e, 9.4 Use Properties of Rectangles, Triangles, and Trapezoids](https://openstax.org/books/prealgebra-2e/pages/9-4-use-properties-of-rectangles-triangles-and-trapezoids), EN, matematyczna definicja pola i obwodu.
- [Khan Academy — Creating rectangles with a given area 2](https://www.youtube.com/watch?v=cYyfwJSvT-k), 2016, EN, geometryczne przykłady tego samego pola i różnych boków.
- [KhanAcademyRussian — Площадь и периметр](https://www.youtube.com/watch?v=wEgFOtqwCHo), 20.06.2011, RU (dubbing projektów Edukit i Study Planner), podstawy pola i obwodu.
- [Khan Academy — Area of a square, a rectangle with the same perimeter, TG Grade 6](https://www.youtube.com/watch?v=7D8m5D7L-lo), 2025, materiał związany z programem szkolnym Telangana; szczegółowy język audio niepotwierdzony, opis EN.

Publiczne metadane odnośników sprawdzono 26.12.2026. Nie potwierdzono odtworzenia, kompletności napisów ani licencji do ponownego użycia nagrań. Trzy filmy jednego dostawcy nie stanowią trzech niezależnych źródeł. Podano tylko linki; ilustracja i animacja w pakiecie są oryginalne. Nie kopiujemy zasobów z filmów. Matematyka jest prostym kontekstem pomocniczym, nie regułą planowania rehabilitacji czy rzeczywistego stanowiska pracy.

Po samodzielnym wykonaniu przejdź do [klucza](10_4_praktyka_pole_ksztalt_orientacja_klucz.md) i [samotestu](10_4_praktyka_pole_ksztalt_orientacja_samotest.md). Brak ocen, punktów i progu zaliczenia.
