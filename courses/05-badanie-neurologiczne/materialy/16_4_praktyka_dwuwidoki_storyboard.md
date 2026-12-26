# 16.4 – NIEOPERACYJNA SPECYFIKACJA H5P: dwuwidoki

Status: projekt dydaktyczny nieoperacyjny. Brak zweryfikowanego zgodnego bogatego pakietu H5P w lokalnym kursie. Nie tworzymy manifestu, nie instalujemy bibliotek, nie generujemy paczki, nie importujemy do Moodle. Nazwy przyszłych działań są wymaganiami projektu, nie twierdzeniem o dostępności konkretnej biblioteki.

Oryginalne zasoby gotowe do wykorzystania po osobnej weryfikacji zgodności:
- [Infografika SVG](16_4_praktyka_dwuwidoki.svg), cztery tekstowe bloki A–D.
- [Animacja GIF](16_4_praktyka_dwuwidoki.gif), 300×160, cztery klatki po 1,8 sekundy, jednokrotne odtworzenie, bez dźwięku. Nie jest testem stereoskopowym; wyłącznie odsłania poszczególne bloki arytmetyczne. Statyczna walidacja kodowania i odczytu klatek wykonana, nie render Moodle.
- [Pełny tekst ćwiczeń](16_4_praktyka_dwuwidoki.md), [klucz](16_4_praktyka_dwuwidoki_klucz.md), [12 samosprawdzających pytań](16_4_praktyka_dwuwidoki_samosprawdzenie.gift), nieoceniane.

## Ekran 1 – Orientacja (działanie 1)

Przedstaw dwie tekstowe karty U: A=2 oraz V: A=5. Zaznacz, że identyfikator A jest ten sam. Użytkownik wybiera „V minus U”, „U minus V” albo „sumę”. Przy pierwszej odpowiedzi ujawnij d=3 i wyjaśnij kolejność odejmowania; przy drugiej pokaż −3, które jest poprawne tylko dla odwrotnej definicji, nie dla tej sceny; przy trzeciej pokaż 7 i wyjaśnij, że jest to suma zamiast różnicy. Przejście dalej dostępne po wyświetleniu feedbacku, bez formalnej oceny punktowej. Alternatywa: tekst z zadaniem i jawnie następującymi trzema wyjaśnieniami. 

## Ekran 2 – Przesuw i niezmiennik (działanie 2)

Plansze przed i po: d(A)=2, d(B)=1; po zmianie etykiet osi d(A)=5, d(B)=4. Użytkownik wybiera, czy względna różnica B−A zmieniła się. Poprawna odpowiedź „nie, −1” odsłania wspólny składnik plus 3, skracający się w odejmowaniu. „Tak, wzrosła o trzy” kieruje do feedbacku: oba składniki rosną, ale różnica się nie zmienia. „Tak, wynosi 9” objaśnia pomylenie sumy z różnicą. Przyciski „poprzedni” i „następny”, nie wymaga przeciągania. Dostępny tekst odpowiada klatce B.

## Ekran 3 – Dwa możliwe parowania (działania 3 i 4)

Wyświetl dwa wiersze z lokalnymi nazwami K-a, K-b oraz K-p, K-q. Użytkownik najpierw wybiera model a→p, b→q lub a→q, b→p. Oba dopuszczalne bez dodatkowej reguły. Odsłoń odpowiednio d 1,2 oraz d 5,−2, obie sumy równe 3. Następne działanie: przełącznik „w modelu zachowujemy kolejność” zmienia listę dopuszczalnych parowań na pierwsze. Feedback dla wybrania drugiego modelu przy tym założeniu: narusza umowną kolejność; przy wyłączonej regule jest dopuszczalny. Feedback nie sugeruje, że warunek obowiązuje fizycznie w rzeczywistej percepcji. Alternatywa statyczna: dwie pisane pary i dwie tablice wyników, z wyraźnie oznaczonym założeniem. Nie wymaga patrzenia na dwa obrazy jednocześnie.

## Ekran 4 – Zmiana w czasie (działanie 5)

Karty t1 U=2 V=4, t2 U=5 V=7. Użytkownik wybiera, czy d wzrasta o trzy, pozostaje równe dwa, czy zmniejsza się o trzy. Ujawnij tabelę: zmiana U=3, zmiana V=3, zmiana d=0. Feedback: d pozostaje 2 mimo zmiany obu indeksów, ponieważ odjęto dwie równe zmiany. Przy błędnych wyborach wskaż, że pozycja w czasie nie jest tym samym co różnica widoków. Dostępny tekst klatki D.

## Ekran 5 – Brak widoku (działanie 6)

U t1=3, V t1=?, U t2=6, V t2=8. Wybierz poprawny zestaw: d(t2)=2 i zmiana d nieustalona; d(t2)=2 i zmiana d=2; oba nieustalone. Poprawna odpowiedź wyjaśnia, że istnieją dane dla t2, lecz brakuje V t1. Drugi wybór podstawił zero za nieznane d(t1), trzeci ignoruje dane dostępne w t2. Podaj link do materiału tekstowego i możliwości samodzielnego powrotu.

## Dostępność i test przyszłej realizacji

Każdy ekran ma jedno krótkie polecenie, tekstowe wartości, kolejność czytania, widoczne etykiety, opis ilustracji i informację o wyniku w zwykłym tekście. Nie można opierać treści na kolorze, dźwięku, szybkości reakcji lub ruchu. Użytkownik powinien móc przejść ekran bez GIF przez przycisk „wersja statyczna”. Brak ani jednoznacznego testu klawiaturą, ani renderu Moodle w tym przebiegu, więc są to wymagania przyszłej realizacji. Zweryfikować zgodność bibliotek oraz formatów przed stworzeniem rzeczywistego H5P. Sprawdzić ręcznie wszystkie prawidłowe i błędne ścieżki, zachowanie dostępnego tekstu, odtwarzanie bez zapętlenia, kontrast, odczyt na małym ekranie i brak automatycznej oceny. Nie zastępować tej prezentacji prostym quizem i nie nazywać storyboardu pakietem.

Zakres: wyłącznie fikcyjne indeksy papierowe, bez eksperymentów wzrokowych, badań, parametrów klinicznych lub interpretacji zdrowia. Nie tworzyć bodźców stereoskopowych. Grafiki autorskie.
