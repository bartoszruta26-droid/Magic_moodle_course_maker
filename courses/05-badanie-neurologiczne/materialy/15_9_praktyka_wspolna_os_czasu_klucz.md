# 15.9 — Klucz i informacja zwrotna: wspólna oś czasu

📝 Rozwiązania dotyczą wyłącznie papierowego planowania fikcyjnych warsztatów edukacyjnych. Żaden z przedziałów nie jest progiem klinicznym, wskaźnikiem sprawności człowieka ani terminem rzeczywistej usługi. Jeśli rozwiązałeś zadanie w innym formacie zapisu, zachowując datę, przesunięcie i wspólne odniesienie, odpowiedź jest równoważna. 

## Stacja 1. Jeden termin

| Ośrodek | UTC | Przesunięcie | Lokalny zapis |
|---|---|---|---|
| A | 12.02.2027 15:00Z | +01:00 | 12.02.2027 16:00+01:00 |
| B | 12.02.2027 15:00Z | +05:30 | 12.02.2027 20:30+05:30 |
| C | 12.02.2027 15:00Z | −04:00 | 12.02.2027 11:00−04:00 |

1. Sprawdzenie odwrotne: 16:00−1:00=15:00; 20:30−5:30=15:00; 11:00−(−4:00)=15:00. Wszystkie trzy wpisy opisują ten sam moment przy podanych założeniach. Data nie zmienia się w tym przypadku. Nie należy jednak omijać daty w zaproszeniu, ponieważ inny zestaw przesunięć może dać poprzedni lub kolejny dzień.
2. Wadliwy termin 20:00+05:30 odpowiada 14:30Z. Jest wcześniejszy o trzydzieści minut względem 15:00Z. Problem nie jest różnicą interpretacji tego, co znaczy „po południu”, lecz konkretną pomyłką w przesunięciu. Przyjmując ułamek godziny w zapisie godzinowo-minutowym, trzeba przenosić minuty z zachowaniem systemu sześćdziesiątkowego. 5:30 to pięć i pół godziny, a nie pięć i trzy dziesiąte godziny.
3. 15:00 lokalnie u C odpowiada 19:00Z, podczas gdy plan ma 15:00Z i 11:00 lokalnie u C. Czterogodzinne przesunięcie w tym wariancie wynika z konkretnego znaku O. Jeżeli A wpisałby lokalnie 15:00, otrzymałby 14:00Z, a B lokalnie 15:00 dałoby 09:30Z. Widzimy, że ta sama liczba godzin na zegarze nie wyznacza tej samej chwili na wspólnej osi.
4. Przykładowe zaproszenie: „Warsztat 12 lutego 2027, godzina 15:00 UTC. W modelu A: 16:00+01:00, B: 20:30+05:30, C: 11:00−04:00, wszystkie tego samego dnia. Przesunięcia są fikcyjnymi stałymi wartościami z zadania. W prawdziwych zaproszeniach należy sprawdzić aktualną informację o strefie i uzgodnić dostępność”. Własny zapis może być bardziej zwięzły, jednak powinien zachować wspólny punkt odniesienia.

## Stacja 2. Kolejność i data

| ID | Obliczenie | UTC |
|---|---|---|
| M1 | 08.03 23:45 + 2:00 | 09.03 01:45Z |
| M2 | 09.03 04:10 − 2:00 | 09.03 02:10Z |
| M3 | 09.03 00:25 + 2:00 | 09.03 02:25Z |
| M4 | 09.03 01:50 − 1:00 | 09.03 00:50Z |

1. Dla M1 dodanie dwóch godzin przekracza północ. Prawidłowy wynik ma następną datę. W M3 odjęcie ujemnego przesunięcia również jest dodawaniem, jednak nie wymaga zmiany daty. M2 i M4 mają dodatnie przesunięcia, więc odejmujemy odpowiednio dwie i jedną godzinę.
2. Kolejność: M4, M1, M2, M3. M4 ma lokalnie datę późniejszą od M1, lecz we wspólnym odniesieniu jest wcześniejsze. To jest praktyczny kontrprzykład dla sortowania wpisów według samych lokalnych dat lub według tekstowej kolejności godzin. W zadaniu wszystkie znaczniki po przeliczeniu są różne. Gdyby dwa były równe, należałoby zachować informację, że ich kolejność nie wynika z rozdzielczości zapisu czasu.
3. W→D: 25 minut; D→P: 15 minut; razem W→P: 40 minut. Pierwszy odstęp opisuje różnicę między zapisami wysłania i dostępności, drugi między dostępnością i potwierdzeniem. Nie znamy aktywnego czasu czytania. Sumowanie jest poprawne, ponieważ D jest wspólnym punktem pośrednim na jednej osi. 
4. Jeśli M4 otrzyma datę 10.03, UTC będzie 10.03 00:50Z. W konsekwencji M4 staje się ostatnią kartą. Sama zmiana daty o dzień zdecydowanie zmienia kolejność, mimo zachowania wszystkich pozostałych liczb. Katalog powinien zachować obie wersje jako różne deklaracje oraz zweryfikować źródło daty, a nie „wyrównać” wpis według pożądanego wyniku.

Jeżeli M1 został umieszczony na wcześniejszej dacie po przeliczeniu, porównaj krok dodawania dwóch godzin na osi przechodzącej przez północ. Jeżeli obliczono prawidłowe minuty, lecz nie datę, wynik nadal nie jest pełnym znacznikiem.

## Stacja 3. Czas pozostający przed zajęciami

| Zdarzenie | Wskazanie | UTC 18.04.2027 |
|---|---|---|
| W | 08:15Z | 08:15 |
| D X | 11:35+03 | 08:35 |
| P X | 12:10+03 | 09:10 |
| D Y | 05:20−04 | 09:20 |
| P Y | brak | nieznane |
| otwarcie | 09:00Z | 09:00 |

1. D X poprzedza otwarcie zajęć, P X następuje po nim. D Y następuje po otwarciu, a P Y nie można umieścić na osi. Nie jest ono ani zerowym odstępem, ani niepotwierdzoną obserwacją osobistą: po prostu nie mamy wpisu.
2. Otwarcie−D X = 25 minut. Otwarcie−D Y = −20 minut. Ujemna wartość oznacza, że w modelu dostęp do karty odnotowano później niż planowane otwarcie. Nie jest to opis aktywności czy winy odbiorcy. Należy nazwać różnicę i jej kierunek.
3. W→D X = 20 minut, W→D Y = 65 minut. Są to odstępy z innym punktem odniesienia niż okno przed otwarciem. Możemy sprawdzić: od W do planu upływa 45 minut; odjęcie odstępu W→D daje dla X 25 i Y −20. Gdy zmieniłby się moment wysłania, te dwie rodziny różnic mogłyby zmieniać się inaczej. Nie należy stosować ich zamiennie.
4. Przykładowy komunikat: „Wersja K będzie wspólna dla obu grup. Jeśli karta jest dostępna po otwarciu zajęć, możesz wykonać papierowe zadanie asynchronicznie po jej otrzymaniu. Proszę potwierdzić dostęp do właściwej wersji i osobno wskazać dogodny termin omówienia”. Słowo „otrzymanie” w tym komunikacie nie oznacza przymusu natychmiastowej pracy. Nie utożsamiamy momentu udostępnienia z możliwym terminem uczestnika.

## Stacja 4. Brak danych

1. W wariancie A D=09:00Z 04.05.2027, w wariancie B D=11:00Z tego samego dnia. Oba rachunki wykorzystują właściwe znaki dodatnich przesunięć.
2. W=10:00Z. Wariant A daje −60 minut, wariant B +60 minut. Jeżeli zgodnie z konwencją karta D jest dostępnością po tym samym pierwszym wysłaniu, ujemna różnica jest sprzeczna z tym założeniem. Można stwierdzić tylko sprzeczność warunkową. Jeżeli zdarzenia dotyczyłyby innych kopii lub innych znaczeń W, interpretacja też byłaby inna.
3. Wariant B jest zgodny z podaną kolejnością, ale nie jest tym samym co potwierdzenie prawidłowego wariantu. Nieznana strefa, data, poprawność zegara, identyfikator karty i rodzaj zapisanej czynności to oddzielne sprawy. Sam wybór wartości dodatniej mógłby ukryć błąd w źródle. Potrzeba informacji niezależnej od oczekiwanej kolejności.
4. Wpis: „Potwierdzony zapis W wskazuje 04.05 10:00Z. D ma jedynie lokalną datę 4 maja i 12:00. Proszę ustalić przesunięcie dla tego wpisu, źródło znacznika, identyfikator wersji i rodzaj zdarzenia. W założonych wariantach możliwe D to 09:00Z albo 11:00Z; nie wybieramy bez potwierdzenia”. Nie dołączamy do fikcyjnego komunikatu żadnych rzeczywistych danych kontaktowych.

## Stacja 5. Równoległe rundy i alternatywa

| Ośrodek | Lokalne okno | UTC 15 czerwca 2027 |
|---|---|---|
| A | 09–17 +02 | 07–15 |
| B | 09–17 +08 | 01–09 |
| C | 09–17 −05 | 14–22 |

1. Wspólne przecięcie wszystkich trzech okien jest puste: najpóźniejszy początek to 14:00Z, najwcześniejszy koniec 09:00Z. Nie zamieniaj ich miejscami i nie licz „pięciu godzin” jako dodatniej długości. W tym modelu każdy ośrodek ma do dyspozycji pełne osiem godzin, ale brak przedziału wspólnego dla wszystkich.
2. Przykład dwóch rund: A+B 08:00–09:00Z; lokalnie A 10:00–11:00 oraz B 16:00–17:00. A+C 14:00–15:00Z; lokalnie A 16:00–17:00 oraz C 09:00–10:00. Obie rundy kończą się najpóźniej o 17:00 lokalnie zgodnie z warunkiem, a rozpoczęcie i cały przedział mieszczą się w obu właściwych oknach. Inne rozwiązania są dopuszczalne, jeśli zachowują jednogodzinną długość i ustalone okna.
3. Każda runda korzysta z tego samego opisanego ćwiczenia, karty K w jawnie określonej wersji. Osoba, która nie bierze udziału w rundzie, otrzymuje równoważny opis i może wykonać pracę niezależnie od spotkania. W, D i P są odnotowane jako oddzielne zdarzenia. Potwierdzenie przyjęcia materiału nie jest sprawdzianem zrozumienia ani zgodą na dodatkowe obciążenie czasowe.
4. Z rachunku wynika, że trzy okna się nie przecinają i że wskazane dwie rundy mieszczą się w oknach odpowiednich par. Faktyczna możliwość uczestnictwa wymaga potwierdzenia. Dopisanie alternatywy asynchronicznej jest wyborem organizacyjnym, nie wynikiem automatycznego równania. Potencjalny brak odpowiedzi może mieć wiele przyczyn i nie stanowi podstawy oceniania osoby.

## ✅ Samoocena formująca

Dla każdej stacji zaznacz „umiem” albo „wracam” przy czterech czynnościach: poprawna data i znak przesunięcia, właściwy odstęp, znaczenie zdarzenia oraz granica interpretacji. Nie jest to próg oceny, egzamin lub uprawnienie. Gdy trudność dotyczy daty, narysuj przejście przez północ. Gdy dotyczy minuty, zapisz przesunięcie najpierw jako liczbę minut. Jeśli mylisz rodzaje zdarzeń, pod każdą różnicą podpisz oba punkty odniesienia. Gdy danych brakuje, wymień oba możliwe warianty i potrzebne potwierdzenie. Na koniec ułóż nową parę fikcyjnych znaczników z przesunięciem dodatnim i ujemnym tak, żeby wskazywały tę samą chwilę; sprawdź rachunek odwrotny. 

Źródło definicji: [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), uzupełnienie [RFC 9557](https://www.rfc-editor.org/rfc/rfc9557.html). Źródła i multimedia są opisane w [karcie uczestnika](15_9_praktyka_wspolna_os_czasu.md).
