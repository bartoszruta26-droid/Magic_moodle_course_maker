# 5.7. Praktyka samodzielna: okres układu, kontrast i średni poziom

**Nieoceniane ćwiczenie uzupełniające temat 5.7 „Rezonans magnetyczny i medycyna nuklearna”.** Wyłącznie autorska papierowa pracownia grafiki z liczbami bez jednostek fizycznych. Nie jest to opis pozyskiwania, rekonstrukcji ani odczytywania obrazów medycznych. Nie używamy obrazów ludzi, narządów, aparatury, danych biologicznych, procedur ani kryteriów diagnostycznych. Celem jest odróżnienie właściwości układu graficznego od właściwości skali opisu: częstości przestrzennego powtarzania, kontrastu oraz średniego poziomu. W ten sposób uczymy się ostrożnie odróżniać różne cechy reprezentacji, nie interpretować wyników klinicznych.

## 📘 Teoria

W prostym powtarzalnym wzorze można wyróżnić co najmniej trzy niezależne cechy. Pierwszą jest odległość, po której identyczna sekwencja znów się powtarza. Drugą jest różnica między jasnym i ciemnym polem, trzecią średni poziom liczbowy. W ramach umownej planszy dwie sekwencje mogą różnić się odległością powtórzeń, lecz zachowywać ten sam kontrast i średni poziom. Mogą też mieć identyczny układ pól, ale inną różnicę między ich wartościami. Wreszcie dodanie tej samej liczby do każdej etykiety zmienia średni poziom i pozostawia różnicę między skrajnymi wartościami. Nie wszystkie cechy muszą zmieniać się równocześnie. 

Pojęcie częstości przestrzennej dotyczy powtarzania wzoru względem położenia. Należy odróżnić je od częstości powtórzeń względem czasu. W tej pracowni nie mierzymy czasu ani odległości fizycznej. Zliczamy jedynie pełne cykle na pasku o dwunastu umownych polach. Jeżeli w każdym takim samym pasku układ powtarza się sześć razy, opisujemy gęstszy rytm przestrzenny niż wtedy, gdy powtarza się dwa razy. Nie oznacza to większego kontrastu, ponieważ kontrast definiujemy tu jako prostą różnicę dwóch etykiet. Jest to autorski model dydaktyczny, nie pełna definicja kontrastu optycznego wykorzystywana w każdej dziedzinie.

Umowne znaki a oraz b oznaczają dwa rodzaje pól, natomiast za pomocą liczb opisujemy ich poziomy. P oznacza długość najmniejszego pełnego bloku, N liczbę jego powtórzeń w całym pasku, D różnicę wartości b minus a, M średnią wszystkich dwunastu pól. W pierwszych przykładach dokładnie połowa pól ma jedną wartość, druga połowa drugą. W późniejszej stacji zmienimy proporcje, więc średniej nie będzie można obliczyć poprzez proste podzielenie sumy dwóch reprezentatywnych etykiet przez dwa. Jeżeli liczba pól nie mieści całkowitej liczby bloków albo wzór nie jest okresowy, nie przypisujemy mu na siłę N obliczonego z założenia regularności.

| Karta | Układ symboli | a | b | P | N | D | M |
|---|---|---:|---:|---:|---:|---:|---:|
| A | ab × 6 | 2 | 8 | 2 | 6 | 6 | 5 |
| B | aaabbb × 2 | 2 | 8 | 6 | 2 | 6 | 5 |
| C | ab × 6 | 4 | 6 | 2 | 6 | 2 | 5 |
| D | ab × 6 | 5 | 11 | 2 | 6 | 6 | 8 |

A i B mają ten sam kontrast D, ale inny okres i N. A i C mają tę samą kolejność symboli i średnią, lecz różny kontrast. A i D mają tę samą strukturę symboliczną i kontrast, a różnią się średnią. Widzimy, dlaczego samo jedno podsumowanie liczbowe nie wystarcza. Nawet przy dwóch wartościach opis potrzebuje informacji o kolejności oraz skali. 

```mermaid
flowchart TD
 A["📄 Pasek dwunastu pól"] --> B["P: najmniejszy blok"]
 B --> C["N: liczba pełnych powtórzeń"]
 A --> D["D: różnica etykiet"]
 A --> E["M: średni poziom wszystkich pól"]
 C --> F["Porównanie kilku cech"]
 D --> F
 E --> F
```

Alternatywa: najpierw ustal najmniejszy blok i liczbę jego pełnych powtórzeń, osobno policz różnicę dwóch etykiet i średnią wszystkich pól. Porównuj wielkości osobno. Diagram nie przedstawia obrazu rzeczywistego i nie jest schematem działania żadnego urządzenia.

[Infografika SVG — cztery pola opisu](5_7_praktyka_okres_kontrast_poziom.svg) · [Pakiet interaktywnej mapy H5P](../h5p/5_7_praktyka_okres_kontrast_poziom.h5p) · [Klucz do ćwiczeń](5_7_praktyka_okres_kontrast_poziom_klucz.md) · [Nieoceniany samosprawdzian GIFT](5_7_praktyka_okres_kontrast_poziom_samosprawdzenie.gift).

## 🧩 Przykład rozwiązany

Fikcyjny kurator wystawy ma dwie papierowe taśmy X i Y. X zawiera sześć powtórzeń pary ab z wartościami a=3, b=9. Y zawiera dwa powtórzenia bloku aaabbb z tymi samymi wartościami. Oba paski mają dwanaście pól, a ich średnia wynosi sześć. Różnica między skrajnymi wartościami wynosi sześć. Jednak X ma najmniejszy blok długości dwa, a Y długości sześć. Nie można z równości średniej i różnicy wywnioskować, że układ przestrzenny jest ten sam.

Przygotujmy trzeci pasek Z zawierający sześć powtórzeń ab z wartościami a=5, b=7. Ma średnią sześć i najmniejszy blok długości dwa. Jego różnica wartości wynosi dwa. Z oraz X mają tę samą symboliczną reprezentację kolejności, ale ich etykiety nie są takie same. Tę sytuację można odróżnić tylko wtedy, gdy zachowamy zarówno legendę liczbową, jak i zapis kolejności. Jeżeli z kart usuniemy legendę, X i Z przestaną być rozróżnialne na podstawie samych symboli. Jeżeli pozostawimy jedynie średnią, wszystkie trzy karty staną się nierozróżnialne pod tym względem. Nie znaczy to, że stały się identyczne.

## Sześć stacji papierowych

### 1. Ta sama paleta, inny okres

Wydrukowano trzy fikcyjne paski o długości dwanaście pól: A = abababababab, B = aaabbbaaabbb, C = aaaaaabbbbbb. Wszystkie używają etykiet a=2, b=8. Zaznacz granice najmniejszego pełnego bloku w każdej karcie. Zacznij od najkrótszego kandydata i sprawdź, czy jego dokładne powtarzanie odtwarza wszystkie symbole. Nie wybieraj po prostu liczby kolejnych znaków a, ponieważ ona jest tylko fragmentem bloku, który musi uwzględniać również b.

Oblicz P, N, D i M. Zapisz kontrprzykład dla twierdzenia „im więcej powtórzeń, tym większy kontrast”. Wybierz dwie karty różniące się N, lecz mające identyczne D, i wyjaśnij dlaczego oba stwierdzenia nie są sprzeczne. W kolejnej kolumnie tabeli opisz, czy z samej średniej da się wskazać kolejność symboli. Nie używaj pojęcia jakości ani widoczności rzeczywistego obrazu. Zadanie dotyczy wyłącznie określonej abstrakcyjnej planszy.

### 2. Ta sama kolejność, inny kontrast i poziom

Każda karta ma blok ab powtórzony sześć razy. Karta E używa a=1, b=7; F używa a=3, b=5; G używa a=4, b=10. Oblicz D i M. Ustal, która para zachowuje tę samą średnią, która ten sam kontrast, oraz które wszystkie karty mają wspólne P i N. Przygotuj krótkie zdanie opisujące każdą taką parę, używając dokładnych wartości.

Załóż teraz, że osoba oglądająca tabelę otrzymała tylko wartości D i N. Których kart nie odróżni na podstawie tych dwóch informacji? Zapisz, jakiej dodatkowej wielkości potrzebuje, aby odróżnić właśnie tę parę. Nie próbuj utożsamiać większej etykiety b z większym kontrastem: porównaj również etykietę a. Ta stacja ćwiczy odróżnienie zmiany poziomu całego zapisu od zmiany odległości między dwiema wartościami.

### 3. Zmiana legendy i utrata informacji o poziomie

Kurator przygotowuje pasek H o bloku aabb, powtórzonym trzy razy. W pierwszej legendzie a=2, b=6. W drugiej legendzie a=12, b=16. W zadaniu wyraźnie zapisano, że zmieniły się tylko numery przypisane symbolom, a nie sam rysunek. Oblicz P, N, D i M dla obu opisów. Które cechy zachowano, która zmieniła się liczbowo? 

Napisz zdanie wyjaśniające różnicę między stwierdzeniem „średnia etykieta jest większa” a stwierdzeniem „zmienił się eksponat”. Jeśli usuniemy informację o zmianie legendy, drugie stwierdzenie nie wynika samo z liczb. W niezależnej karcie J ten sam blok aabb ma a=1, b=3. Czy także D jest różnicą taką samą jak w H? Zapisz kontrprzykład dla wniosku, że ta sama kolejność musi zachowywać różnicę liczbową. Nie próbuj rekonstruować fizycznych cech eksponatu, których model nie uwzględnia.

### 4. Inny udział pól i średnia ważona

Pasek K ma blok aaab powtórzony trzy razy, natomiast L ma blok abbb powtórzony trzy razy. W obu a=2, b=8. Oblicz liczbę pól a i b w całych paskach. Następnie oblicz rzeczywiste M przez dodanie wszystkich etykiet i podzielenie przez dwanaście. Sprawdź, co otrzymałby ktoś, kto automatycznie podzielił sumę etykiet a i b przez dwa. 

Porównaj P, N i D obu kart. Zapisz zdanie, dlaczego zmiana udziału pól wpływa na średni poziom, chociaż nie zmienia najmniejszego pełnego okresu ani skrajnych wartości. Przygotuj trzeci pasek M o bloku aabb, powtórzonym trzy razy, z tą samą legendą. Porównaj jego średnią z dwiema pierwszymi. Ucz się wskazywać, kiedy średnia dwóch wartości reprezentuje średnią wszystkich pól. To warunek dotyczący sposobu liczenia w modelu, a nie reguła interpretacji jakichkolwiek pomiarów medycznych.

### 5. Wzór okresowy, ale inna faza

Trzy karty mają dwunastopolowe układy: Q = aabbaabbaabb, R = abbaabbaabba, S = bbaabbaabbaa. Wszystkie używają a=2, b=8. Opisz najmniejszy blok rozpoczynający się na pierwszym polu każdej karty i ustal P, N, D, M. W tym modelu początek paska jest umowną granicą pełnego okresu. Możesz więc odczytać inny blok jako przesunięcie cykliczne tego samego wzoru, jeśli zachowuje regularność i te same proporcje. 

W pięciu zdaniach porównaj wszystkie karty. Pokaż, że zgodność czterech wielkości podsumowujących nie oznacza identyczności etykiety pod każdym indeksem. Wskaż jawnie pole pierwsze oraz pole drugie na co najmniej dwóch kartach. Następnie zapisz, jaka dodatkowa informacja pozwala odróżnić te warianty: np. pełna sekwencja od określonego początku zamiast samych czterech liczb. Nie traktuj przesunięcia etykiet jako obserwacji ruchu rzeczywistego obiektu; są to celowo ułożone kartki.

### 6. Niepełny zapis i ograniczenie wnioskowania

Karta V ma zapis „aabb aa?b aabb”, gdzie znak zapytania oznacza brak jednej etykiety. Przyjmij a=2, b=8 i załóż na potrzeby modelu, że brakujące pole może mieć wyłącznie jedną z tych dwóch wartości. Zapisz oddzielnie dwa możliwe uzupełnienia: a oraz b. Sprawdź, które dałoby regularny blok aabb, powtórzony trzy razy. Dla obu wariantów oblicz średnią i różnicę skrajnych wartości. 

Czy D można ustalić nawet przy braku jednej etykiety? Uzasadnij wskazując pozostałe a oraz b. Czy można tak samo ustalić najmniejszy pełny okres? Zapisz obie możliwości i nie dopisuj brakującej etykiety w pierwotnej karcie. W wariancie regularnym rozważ warunkowy opis „jeżeli pole było b”. W drugim podaj, czego nie można potwierdzić. Nie utożsamiaj zakresu możliwych wartości z uzyskaniem pełnej informacji. To ćwiczenie analizy braków na papierze, bez zastosowania do rzeczywistych danych obrazowych.

## Dostępność i źródła

Mapa interaktywna odsłania P, N, D, M; po każdym kroku porównaj odpowiednie wartości w przykładzie A–D. Cztery nieruchome slajdy i tekstowa alternatywa pozwalają pominąć ruch; GIF jednokrotnie ujawnia cztery pola, bez dźwięku. Dwa pytania z feedbackiem utrwalają niezależność okresu i kontrastu. Pakiet sprawdzony statycznie, bez importu do Moodle i bez testu jego renderowania.

- [MIT OpenCourseWare, Human Factors Engineering, Lecture 2, slajd 29](https://ocw.mit.edu/courses/16-400-human-factors-engineering-fall-2011/42da58abdc5b314b5d4faf0feee7dc29_MIT16_400F11_lec02.pdf), 2011, EN. Konceptualne rozdzielenie częstości przestrzennej i kontrastu. Nie kopiujemy slajdu.
- [OpenStax, University Physics, Traveling Waves](https://openstax.org/books/university-physics-volume-1/pages/16-1-traveling-waves), EN, podręcznik otwarty, wyłącznie tło pojęciowe regularnych wzorów, bez stosowania fizycznych parametrów.
- [Hany Farid, Image filtering: space and frequency: Fourier, 1-D](https://www.youtube.com/watch?v=NNXq6u8E4Vk), 18.06.2023, EN, USA, kurs analizy reprezentacji.
- [Hany Farid, Image filtering: space and frequency: Fourier, 2-D](https://www.youtube.com/watch?v=ARsxTLRw2iI), 18.06.2023, EN, USA, dalszy kontekst matematyczny.
- [Juan Campos Payá, PREPROCESSES IN THE SPATIAL DOMAIN AND IN TRANSFORMED FREQUENCY DOMAINS](https://www.youtube.com/watch?v=5QhsfJ5m4lU), UPV, 12.01.2024, Hiszpania, tytuł EN, opis automatyczny ES/EN, język mowy niepotwierdzony. Kontekst tekstylny, nie medyczny.

Publiczne metadane sprawdzono 27.12.2026, nagrań nie odtwarzano ani nie kopiowano, nie potwierdzono licencji pozwalającej je ponownie wykorzystać. Brak zweryfikowanych równie trafnych źródeł RU/ZH/JA w tym przebiegu. Wszystkie grafiki pakietu są oryginalnymi schematami tekstowo-liczbowymi; nie stanowią rekonstrukcji źródłowych grafik lub obrazów medycznych.
