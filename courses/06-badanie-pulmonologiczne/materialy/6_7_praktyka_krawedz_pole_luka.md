# 6.7 — Praktyka formująca: krawędź zewnętrzna, pole i zamknięta luka na papierowej planszy

**Powiązanie z tematem 6.7: ograniczenia informacji geometrycznej w opisach przedstawień.** W tym materiale rozpatrujemy wyłącznie wymyślone geometryczne kafelki w szkolnym katalogu. Nie przedstawiają narządów, chorób, ludzi ani wyników badań. Celem jest odróżnienie powierzchni pola, długości jego granicy i informacji o położeniu wolnych pól; nauczenie starannego raportowania tego, którą granicę policzono. Nie analizujemy obrazów medycznych, nie rozpoznajemy odmy ani innych chorób, nie stosujemy progów, urządzeń, procedur czy zaleceń. Wszystkie liczby odnoszą się do fikcyjnej kratki.

## 🎯 Przygotowanie

Do wykonania wystarczy kartka w kratkę lub przepisanie zamieszczonych tabel. Nie ma potrzeby używania narzędzi, fotografowania rzeczywistych obiektów ani prowadzenia badań. Przeznacz 60–80 minut. Rozwiąż przykład i sześć stacji, posługując się cyframi i krawędziami, nie kolorem. [Osobny klucz](6_7_praktyka_krawedz_pole_luka_klucz.md) i [samosprawdzenie](6_7_praktyka_krawedz_pole_luka_samosprawdzenie.md) pozwalają skorygować odpowiedzi. Materiał formujący nie jest sprawdzianem umiejętności klinicznej ani zadaniem zaliczeniowym.

## 🧠 Wprowadzenie

Pole i obwód to odrębne wielkości. W [OpenStax Contemporary Mathematics, 10.4 i 10.6](https://openstax.org/books/contemporary-mathematics/pages/10-4-polygons-perimeter-and-circumference) opisano długość granicy figury, a w [rozdziale o polu](https://openstax.org/books/contemporary-mathematics/pages/10-6-area) — odpowiednią miarę powierzchni. W geometrycznej grze przyjmujemy kwadratowe kafelki o umownym boku 1. Pole zajętej powierzchni wynosi liczbę zajętych kafelków w jednostkach kwadratowych. Obwód to liczba krawędzi o długości jednostkowej, które oddzielają zajęty kafelek od pustego pola lub od brzegu poza tablicą. Krawędzi między dwoma zajętymi kafelkami nie liczymy do granicy. Jeśli mamy N zajętych kafelków oraz E par tych kafelków ze wspólną krawędzią, łączna długość wszystkich granic wynosi 4N − 2E.

Dwie sąsiadujące płytki mają nie osiem, lecz sześć odcinków brzegu, bo wspólna krawędź była liczona dwukrotnie w sumie osobnych obwodów. Współczynnik dwa odnosi się wyłącznie do tak zdefiniowanej prostokątnej kratki. Gdy kafelki stykają się tylko narożnikiem, nie mają wspólnej krawędzi; nie odejmujemy dwóch. Jeżeli wypełnienie tworzy zamknięty pierścień z pustką pośrodku, granica zajętych pól obejmuje odcinki zwrócone ku pustce. Dlatego jawnie rozróżniamy **granice zewnętrzne** i **granice wewnętrznych luk** w naszej grze.

Zdefiniujmy, że dwa puste pola są połączone, jeśli można przejść między nimi przez wspólną krawędź. Pusta część jest wewnętrzną luką, jeżeli nie ma takiej drogi do brzegu planszy ani poza nią. To przyjęta tutaj konwencja geometryczna, nie opis właściwości biologicznych. Łączna powierzchnia pustych pól sama nie ustala, czy wszystkie tworzą jedną lukę, czy łączą się z brzegiem. Podobnie zachowany obwód nie wyznacza automatycznie rozmiaru powierzchni. Prowadząc raport, trzeba powiedzieć, czy zlicza się wszystkie odcinki granicy, tylko brzeg zewnętrzny czy brzeg rysowanego prostokąta.

![Cztery pola: kafelki, wspólne krawędzie, brzeg zewnętrzny i luka, raport](6_7_praktyka_krawedz_pole_luka.svg)

[H5P — krawędź, pole i luka](../h5p/6_7_praktyka_krawedz_pole_luka.h5p) zawiera oryginalną interaktywną infografikę, cztery fazy, własny niemy GIF i trzy pytania z feedbackiem. Pełny odpowiednik tekstowy to zadania i klucz. Pakiet sprawdzono statycznie, nie importowano do Moodle.

~~~mermaid
flowchart LR
 A["Kafelki o ustalonej skali"] --> B["Pole zajętych kafelków"]
 A --> C["Wspólne krawędzie"]
 C --> D["Granica zewnętrzna i wewnętrzna"]
 B --> E["Raport: rodzaj, wartość, jednostka"]
 D --> E
~~~

Alternatywa tekstowa: liczymy zajęte pola oraz wspólne krawędzie, rozdzielamy granicę zewnętrzną i wewnętrzną, a następnie opisujemy każdą wielkość z jej jednostką i zakresem.

## 📐 Przykład rozwiązany

W zapisie X oznacza zajęty kafelek, kropka puste miejsce. Porównujemy dwa wzory o sześciu kafelkach.

```text
P:      Q:
XXX     XXXXXX
XXX
```

Dla P pole wynosi 6 jednostek kwadratowych. Jest to prostokąt 3 na 2, obwód 2 razy (3 + 2) = 10 jednostek długości. Możemy sprawdzić wynik zliczając wspólne krawędzie: w każdym z dwóch wierszy są po dwie poziome pary, czyli 4, a między wierszami trzy pionowe, czyli łącznie E = 7. Wzór daje 4 razy 6 − 2 razy 7 = 10. Dla Q pole również wynosi 6, lecz wspólnych krawędzi jest pięć. Obwód 24 − 10 = 14. Żadna figura nie zawiera zamkniętej luki. Zgodność powierzchni nie wystarcza do ustalenia długości jej granicy. Znajomość tych dwóch wymiarów nie daje także informacji o kształcie rzeczywistych obiektów; wnioski ograniczamy do rysunku.

## 📝 Stacje praktyczne

### A. Równa powierzchnia, odmienna granica

```text
R:      S:
XXXX    XXX.
XXXX    .XXX
        .XX.
```

Wypisz liczbę zajętych pól w R i S. W każdym wzorze policz osobno pary poziome i pionowe złożone z dwóch X mających wspólną krawędź. Oblicz całkowity obwód na podstawie E i N. Powtórz zliczenie metodą odcinków przy pustych polach. Porównaj obie odpowiedzi i wyjaśnij, dlaczego samo pole nie przesądza o obwodzie.

Dodatkowo rozważ przemianowanie wierszy z cyfr na litery: czy wynik obwodu ulega zmianie? Wskaż, która informacja jest geometryczna, a która należy do opisu współrzędnych. Nie wliczaj kropek do powierzchni zajętej.

### B. Równy obwód, inna powierzchnia

```text
T:      U:
XXXX    XXXXXX
XXXX
XXXX
```

T jest prostokątem 4 na 3, U paskiem 6 na 1. Oblicz pole oraz obwód obu figur. Wskaż, czy równy obwód przesądza o jednakowej powierzchni. Zaproponuj trzeci prostokąt o bokach całkowitych, którego obwód jest również taki sam, a powierzchnia odmienna. Uzasadnij wybór dwoma obliczeniami.

Wzorcowa tabela odpowiedzi ma osobne kolumny „pole w jednostkach kwadratowych” oraz „obwód w jednostkach długości”. Nie porównuj tych liczb bez nazwy wielkości. Przemyśl, dlaczego ta sama liczba 14 może pojawić się w opisie całkiem innych cech rysunku.

### C. Zamknięta luka i granica wewnętrzna

```text
V:
XXX
X.X
XXX
```

Policz zajęte pola i długość granicy zewnętrznej. Zaznacz cztery krawędzie sąsiadujące ze środkową kropką. Podaj długość granicy wewnętrznej oraz wszystkich odcinków brzegu. Czy można podać „obwód 12” bez dodatkowego wyjaśnienia, jeżeli odbiorca chce znać całkowitą długość granicy zajętych kafelków? Zapisz oba wyniki z właściwymi określeniami.

Narysuj strzałkę od środkowej kropki do krawędzi kartki, poruszając się tylko po pustych polach. Czy da się wykonać taką drogę według reguły wspólnej krawędzi? Jest to wyłącznie pytanie o połączenie w siatce. Nie tworzymy analogii do rzeczywistych struktur lub chorób.

### D. Otwarcie luki bez dodania kafelka

```text
W:      Z:
XXX     X.X
X.X     X.X
XXX     XXX
```

W i Z różnią się jednym kafelkiem. Oblicz pole i łączną granicę obu wzorów. Rozdziel kreski zwrócone ku wewnętrznej luce od brzegu zewnętrznego według przyjętej konwencji. Sprawdź, czy centralna kropka w Z nadal jest zamkniętą luką. Wskaż, co się stało z drogą do brzegu kartki po usunięciu jednego X.

Wyprowadź z równania zmiany N i E, czy całkowita długość granicy musiała spaść wraz ze zmniejszeniem powierzchni. Wyjaśnij, dlaczego usunięcie kafelka mającego dwóch sąsiadów daje inną zmianę granicy niż usunięcie kafelka bez sąsiadów. Nie uogólniaj tego na dowolną geometrię poza siatką.

### E. To samo pole, inne luki oraz skala

```text
A:
XXXX
X..X
XXXX

B:
XXX.
X.XX
XXXX
```

Obie plansze zawierają 10 zajętych kafelków. Ustal oddzielnie liczność wewnętrznych pustych pól i to, czy tworzą jedną zamkniętą lukę. Policz granicę wewnętrzną oraz zewnętrzną. Następnie przyjmij umowny bok każdego kafelka równy 2 zamiast 1, nie zmieniając układu. Co dzieje się z licznością kafelków, polem wyrażonym w jednostkach kwadratowych oraz długością granicy? Napisz tabelę z wynikami dla obu skal.

Nie porównuj wartości skali 1 i skali 2, jak gdyby opisywały ten sam wymiar. Podaj, które właściwości (np. liczba zajętych kafelków, liczba luk) pozostają identyczne przy zmianie umownej jednostki boku, a które wielkości zmieniają się liczbowo.

### F. Raport niepełnego wycinka

Trzy karty katalogowe odnoszą się do fikcyjnych wzorów:

| Karta | Zachowane informacje |
|---|---|
| J | pełna siatka V, bok 1 |
| K | liczba zajętych kafelków 8, bok 1, brak rozmieszczenia |
| L | łączna długość granicy 16, brak jednostki, brak rysunku |

Dla każdej zapisz, czy można ustalić pole, granicę zewnętrzną, granicę wewnętrzną i liczbę zamkniętych luk. Ustal, czy z liczby 8 we wpisie K wynika obecność centralnej kropki. Wymyśl inny układ o ośmiu X bez zamkniętej luki, aby wykazać niejednoznaczność. Czy z liczby 16 we wpisie L wolno wnioskować skalę boku? Przygotuj krótką notatkę, która zachowuje wszystkie potwierdzone informacje oraz jawnie wskazuje brakujące pola. Rozróżnij zero luk od niewiadomej liczby luk.

## 🌍 Materiały

- OpenStax, [Contemporary Mathematics 10.4](https://openstax.org/books/contemporary-mathematics/pages/10-4-polygons-perimeter-and-circumference), [10.6](https://openstax.org/books/contemporary-mathematics/pages/10-6-area), USA, EN, pojęcia geometryczne.
- University of Cambridge NRICH, [Changing Areas, Changing Perimeters](https://nrich.maths.org/problems/changing-areas-changing-perimeters), UK, EN; inspiracja rozróżniania wymiarów, nie kopiujemy zadań.
- [Same Areas, Different Perimeters](https://www.youtube.com/watch?v=5UXH9d0JIi0), Joann's School według kontekstu kanału, EN, około sierpnia 2019 według daty względnej (dokładnej daty nie potwierdzono); szkolna geometria prostokątów.
- [Relación perímetro-área](https://www.youtube.com/watch?v=BrO1tzpkpjE), @prende_mx, Meksyk, ES, 12.05.2021, szkolna lekcja geometrii.
- [Área e perímetro — resolução de problemas](https://www.youtube.com/watch?v=dArATPsuLjM), Gis com Giz Mathematics, Brazylia, PT, 5.07.2023, zadania geometryczne.

Sprawdzono publiczne metadane odsyłaczy 27.12.2026. Pełne odtworzenie i otwarte licencje niepotwierdzone, tylko linki bez kopiowania. Rysunki, tabele i animacja w tym materiale są autorskie, nie pokazują osób ani danych medycznych.
