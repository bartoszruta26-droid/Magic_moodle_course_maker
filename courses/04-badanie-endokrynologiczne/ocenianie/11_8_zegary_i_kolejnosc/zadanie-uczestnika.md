# 11.8. Zegary i kolejność zdarzeń — zadanie oceniane z inteligentnych urządzeń

🎓 Rozdział powiązany: [11.8. Inteligentne urządzenia diagnostyczne](../../11_8_inteligentne_urzadzenia_diagnostyczne.md). Projekt ćwiczeń służy wyłącznie badaniu jakości metadanych na papierowych planszach. Wszystkie rekordy, symbole, jednostki czasu i identyfikatory wymyślono na potrzeby zajęć. Nie są to dane medyczne, nie opisują urządzenia używanego u osoby, nie wykonujemy pomiarów, nie konfigurujemy aparatury i nie wyciągamy wniosków o stanie zdrowia. Materiał nie jest instrukcją kliniczną.

**Cel zaliczenia:** odróżnić czas zdarzenia od czasu odczytu, doręczenia i udostępnienia wersji; rozumieć różnicę między przesunięciem zegara a zmianą jego tempa; porządkować zapisy przy niepewnej chronologii; wskazywać kiedy kompletność przesyłki, kompletność katalogu i kompletność obserwacji są różnymi własnościami.

**Organizacja:** 90 minut, cztery stacje papierowe po sześć punktów. Pracuj bez klucza, z kalkulatorem lub bez. Zapisuj obok odpowiedzi użyte założenie, notuj luki jawnie. Po sprawdzeniu pracy popraw przynajmniej jeden niepełny wniosek. Prowadzący dysponuje osobnym kluczem i kryteriami. Pytania GIFT i H5P służą osobnej powtórce po pierwszym samodzielnym wykonaniu stacji.

## Teoria — niezależne znaczenia czasu

Przenoszenie danych pomiędzy urządzeniami i katalogami powoduje, że jeden rekord ma potencjalnie kilka oznaczeń czasowych. Znacznik zdarzenia opisuje moment, do którego odnosi się informacja. Znacznik przyjęcia mówi, kiedy kopia dotarła do następnego miejsca. Znacznik udostępnienia opisuje dostępność określonej wersji rekordu. Każdy może należeć do innego zegara i mieć inną rozdzielczość. Nie są wymienne. W definicjach HL7 FHIR R5 wyróżniono między innymi effective i issued; pierwszy odnosi się do czasu lub przedziału, do którego odniesiono obserwację, drugi do udostępnienia konkretnej wersji. Nie każdy znacznik administracyjny jest którymkolwiek z tych pól. W naszych planszach oznaczenia E, R i I są wyłącznie dydaktycznymi odpowiednikami idei, nie pełnymi rekordami standardu.

Sama obecność dwóch znaczników zapisanych w identycznym formacie nie gwarantuje ich porównywalności. Zegar A może być przesunięty względem zegara referencyjnego o stałą liczbę jednostek. Może również poruszać się w nieco innym tempie, tak że różnica wskazań zmienia się z czasem. Na papierze wykorzystamy prosty model liniowy t=a+b·s, gdzie s to wartość lokalna, t to wspólna oś, a oraz b są współczynnikami formalnymi wynikającymi z dwóch punktów powiązania. Model jest świadomie uproszczony: nie jest metodą konfiguracji prawdziwego urządzenia. Jeśli są dwa zgodne punkty odniesienia, można obliczyć współczynniki; nie dowodzi to jednak poprawności wszystkich wartości poza zakresem punktów. Trzeci punkt może ujawnić, że zależność zmieniła się w czasie.

Nawet po przeliczeniu zegara nie zawsze da się określić pełny porządek zdarzeń. Gdy A ma czas należący do przedziału od 10 do 12, a B od 11 do 13, ich zakresy nakładają się. Możliwe jest, że A poprzedziło B, że B poprzedziło A lub że wystąpiły równocześnie. Katalog posortowany według jednego punktu środkowego ukrywa tę niepewność. Inna informacja, na przykład udokumentowany związek „kopia powstała po oryginale”, może dostarczyć częściowego porządku, niezależnego od dokładnej lokalizacji na osi. Taki związek nie łączy automatycznie pozostałych zdarzeń, których katalog nie identyfikuje.

Kompletność również wymaga zdefiniowania zakresu. Możemy dostać pięć przesyłek i mieć tylko trzy odrębne wydarzenia, jeśli pewne rekordy przesłano ponownie lub poprawiono. Możemy dostać wszystkie przewidywane identyfikatory, choć nie znamy czasu zdarzenia w każdej pozycji. Możemy ponadto mieć wszystkie wybrane znaczniki, ale nie mieć pełnej historii obiektu spoza tego katalogu. Zatem należy wyraźnie zapisać osobno liczbę przesyłek, liczbę niepowtarzających się identyfikatorów, liczbę dostępnych wersji i liczbę rekordów spełniających określony warunek.

![Cztery osie: A trzy rodzaje znacznika, B przesunięcie i tempo, C pokrywające się przedziały, D kopie i wersje.](../../materialy/11_8_zegary_i_kolejnosc.svg)

[Interaktywny H5P — Zegary i kolejność](../../h5p/11_8_zegary_i_kolejnosc.h5p): cztery pola wyboru z wyjaśnieniami, cztery przełączane plansze, oryginalna czteroklatkowa animacja GIF oraz trzy pytania z informacją zwrotną. Alternatywa tekstowa jest w pakiecie oraz w niniejszym materiale. Sprawdzenie struktury ZIP i zasobów jest statyczne, bez importu do Moodle i bez gwarantowania działania w konkretnej instalacji.

```mermaid
flowchart TD
 A["🕒 Nazwij znacznik E, R lub I"] --> B["📐 Czy znana jest wspólna oś?"]
 B -->|Tak| C["🧭 Porównaj przedziały i role"]
 B -->|Nie| D["❔ Zapisz nieporównywalność"]
 C --> E["📁 Rozdziel zdarzenia, kopie i wersje"]
 D --> E
 E --> F["📝 Wniosek z granicą danych"]
```

Alternatywa: najpierw identyfikujemy rolę znacznika; następnie ustalamy, czy istnieje uzasadnione powiązanie ze wspólną osią. Jeżeli nie, nie porównujemy ich wartości liczbowych wprost. Przy znanej osi analizujemy przedziały i zachowujemy niepewność. Niezależnie liczymy zdarzenia, kopie i wersje, a na końcu formułujemy ograniczony wniosek.

## Przykład rozwiązany (niepunktowany)

Papierowy rekord K ma lokalne E=12. Wiemy, że jego zegar lokalny wskazuje dwa więcej od zegara referencyjnego w sprawdzonym zakresie, dlatego czas zdarzenia na wspólnej osi wynosi 10. Kopia dotarła do katalogu R=15, a została udostępniona jako wersja I=18. Jeżeli R i I już należą do osi referencyjnej, różnice wynoszą pięć jednostek pomiędzy E i R oraz trzy pomiędzy R i I. Sam fakt, że w katalogu widnieje znacznik 18, nie dowodzi zdarzenia w czasie 18. Jeżeli oryginalne E było opisane jako zakres 11–13 lokalnie, wspólny przedział wynosiłby 9–11. Użycie punktu środkowego 10 jest wtedy dodatkową konwencją, a nie odczytem chwili zdarzenia. W drugim rekordzie L wiadomo tylko R=14 oraz I=17. L dotarł wcześniej niż kopia K, ale wcześniejsze przyjęcie nie pozwala ustalić kolejności zdarzeń K i L. To właśnie różnica między chronologią obiektów a chronologią obiegu dokumentacji.

---

## Stacja A — Trzy osie czasu na jednym papierze (6 pkt)

Otrzymujesz tabelę katalogową. Wszystkie wartości, poza wskazanymi brakami, już należą do wspólnej osi t w umownych jednostkach. E jest znacznikiem zdarzenia, R oznacza pierwsze przyjęcie tej kopii, I jej udostępnienie. Wiersze są zapisane w porządku udostępnienia, niekoniecznie zdarzeń.

| ID i wersja | E | R | I | Uwagi |
|---|---:|---:|---:|---|
| A1-v1 | 10 | 17 | 18 | komplet |
| B1-v1 | 12 | 13 | 20 | komplet |
| C1-v1 | brak | 14 | 21 | E niepodany |
| D1-v1 | 11 | 19 | 22 | komplet |
| B1-v2 | 12 | 23 | 24 | korekta opisu |
| A1-v1 kopia | 10 | 25 | 26 | ponowne doręczenie |

1. Ułóż odrębne kolejności pierwszych czterech rekordów według E, R oraz I. Wskaż jawnie miejsce, którego nie można ustalić w jednej z kolejności. Zaproponuj zapis, który nie wymusi wpisania nieznanego E jako zera.
2. Oblicz dla pierwszych czterech rekordów różnice R−E i I−R, jeśli możliwe. Dla każdej luki podaj, czego brakuje. W tabeli nie ma czasu wysłania, dlatego nie nazywaj R−E automatycznie czasem samego transportu.
3. Porównaj A1-v1 i B1-v1: który obiekt według E zaczyna się wcześniej, który wcześniej dotarł i który wcześniej został udostępniony? Wyjaśnij różne odpowiedzi bez zakładania błędu któregokolwiek zegara.
4. Dla B1-v2 porównaj E, R i I z wersją v1. Jakie zdarzenie reprezentuje E, co zostało zmienione i których wartości nie wolno przenieść ze starej wersji do nowej bez wskazania źródła? Sporządź krótką etykietę „obiekt/wersja/przyjęcie/udostępnienie”.
5. Wiersz ponownego doręczenia A1 ma takie samo E oraz identyczną etykietę wersji, ale inne R i I. Wyjaśnij, dlaczego jego obecność nie tworzy nowego zdarzenia A2. Jak zachowałbyś ślad obu doręczeń bez podwójnego liczenia wydarzenia?
6. Redaktor chce podpisać tabelę „chronologia zdarzeń — najnowszym jest A1, ponieważ I=26”. Przeredaguj podpis dla rzeczywiście udokumentowanej kolejności, a ponadto podaj, które inne pytanie wymaga odrębnej tabeli.

## Stacja B — Zmiana podstawy zegara (6 pkt)

Dwa modelowe zegary L i M mają następujące papiery powiązania ze wspólną osią. Nie są to odczyty techniczne; liczby wybrano, by dało się ręcznie sprawdzić różnicę przesunięcia i tempa.

| Źródło | lokalny s | referencyjny t | rola |
|---|---:|---:|---|
| L | 0 | 10 | punkt 1 |
| L | 20 | 30 | punkt 2 |
| L | 40 | 50 | punkt kontrolny |
| M | 0 | 10 | punkt 1 |
| M | 20 | 34 | punkt 2 |
| M | 40 | 58 | punkt kontrolny |
| N | 0 | 10 | punkt 1 |
| N | 20 | 30 | punkt 2 |
| N | 40 | 54 | punkt kontrolny |

1. Wyprowadź a i b w formule t=a+b·s dla L oraz M na podstawie dwóch pierwszych punktów. Sprawdź każdy model na trzecim, niezależnie od tego, czy wynik jest zgodny.
2. Oblicz t przy lokalnym s=15 dla L i M. Następnie dla L przy s=25, a dla M przy s=20. Zapisz czy zdarzenia o różnych wartościach s mogą mieć identyczne lub bliskie t. Nie równaj automatycznie obu wskazań lokalnych.
3. Ten sam obiekt X ma E zapisane jako L=15 i kopia Y ma E zapisane jako M=15. Ktoś uznaje je za jednoczesne, bo liczby lokalne są równe. Porównaj obliczone t, ale nie utożsamiaj samych etykiet X i Y. Co jeszcze byłoby potrzebne do ustalenia tożsamości obiektów?
4. Dla N oblicz model na podstawie pierwszych dwóch punktów oraz jego przewidywanie trzeciego. Czy rozbieżność wskazuje, że jedna konkretna liczba była błędna? Przedstaw dwie hipotezy dotyczące modelu lub dokumentacji; żadnej nie zatwierdzaj.
5. Przy N=100 podaj, co wynika z liniowego przedłużenia modelu, i wyraźnie zaznacz, że jest to wyłącznie przewidywanie warunkowe spoza poznanego zakresu, nie odczyt. Wskaż, czemu nie należy traktować tego jako zweryfikowanej chronologii.
6. Napisz notatkę o jakości zapisu t: identyfikator osi, para punktów odniesienia, sprawdzenie modelu, zakres obserwacji i status wartości wyprowadzonych. Zasadą jest zachowanie zarówno s, jak i t z opisem przeliczenia, nie zamiana bez śladu.

## Stacja C — Częściowy porządek zamiast fałszywej precyzji (6 pkt)

Wszystkie przedziały odnoszą się do jednej osi t i zawierają końce. Dla P i R mamy także zależność wynikającą z dokumentacji: kopia R utworzona została po P. Q nie ma powiązań przyczynowych z pozostałymi, jest odrębnym obiektem.

| Zdarzenie | Dozwolony przedział |
|---|---|
| P | 10–14 |
| Q | 12–16 |
| R | 13–17 |
| S | 18–20 |
| T | brak wspólnej osi |

1. Dla każdej pary P–Q, P–R, Q–R, P–S oraz R–S ustal, czy porządek wynika jednoznacznie z samych przedziałów. Podaj powód jako nierówność końców albo ich wspólne części, nie tylko „nakładają się”.
2. Uwzględnij dodatkową informację P przed R. Który wynik z poprzedniego podpunktu ulega zawężeniu? Czy zmienia to możliwość, że Q poprzedza oba, leży pomiędzy nimi albo następuje po obu? Zaproponuj po jednym przykładzie liczb dla każdej możliwej relacji.
3. Przedstaw dwa odmienne pełne porządki P, Q, R, S, które są zgodne z dokumentacją, używając konkretnych czasów z przedziałów. Zapisz, dlaczego jedna jedyna kolejność nie jest dowiedziona.
4. Czy S można uznać za późniejsze niż wszystkie wymienione zdarzenia? Odnieś odpowiedź do T i do trzech wcześniejszych przedziałów. Zbuduj zdanie ograniczające zakres, zamiast wstawiać T z domyślną wartością.
5. Dodatkowy zapis U ma przedział 14–16, a V 16–18. Czy ich porządek jest ściśle ustalony, gdy końce są włączone? Podaj konkretną parę czasów ukazującą możliwość równości i wyjaśnij różnicę między wcześniejszym a niepóźniejszym.
6. Narysuj graf częściowej kolejności dla P,Q,R,S,T. Strzałki oznaczają tylko relacje udowodnione, nie przypuszczenia. Do grafu dołącz prostą wersję tekstową dla czytnika ekranowego.

## Stacja D — Kompletność katalogu i liczenie wersji (6 pkt)

W spisie oczekiwano dokładnie pięciu identyfikatorów zdarzeń J1–J5. Otrzymano siedem przesyłek, każda ma oddzielny identyfikator transportowy. Brak czasu zdarzenia nie oznacza braku kopii, a poprawiona wersja nie oznacza nowego zdarzenia.

| Przesyłka | Obiekt | Wersja | E na wspólnej osi | R |
|---|---|---|---|---:|
| p01 | J1 | v1 | 10 | 12 |
| p02 | J2 | v1 | 11–13 | 14 |
| p03 | J1 | v1 | 10 | 15 |
| p04 | J3 | v1 | lokalne 8 bez powiązania | 16 |
| p05 | J2 | v2 | 11–13 | 17 |
| p06 | J4 | v1 | brak | 18 |
| p07 | J4 | v1 | brak | 19 |

1. Oblicz liczbę przesyłek, liczbę obecnych identyfikatorów zdarzeń oraz liczbę różnych par obiekt-wersja. Dlaczego wyników nie można nazwać wymiennie liczbą obserwacji?
2. Ocena obecności względem pierwotnego wykazu: oblicz ułamek obiektów obecnych i wskaż nieobecny. Wśród obecnych oceń, ile ma porównywalny czas E. Przedział J2 zalicz jako znany zakres, nie jako znany punkt.
3. Oblicz oddzielnie dwa odsetki: udział obiektów o porównywalnym E wśród obecnych i wśród oczekiwanych. Wyjaśnij, czemu w obydwu musi być jawnie zapisany mianownik.
4. Opisz różnicę między J3 i J4. Jedno ma odczyt lokalny bez mapowania, drugie brak odczytu. Jakiego rodzaju brak dotyczy J5? Zapisz trzy różne statusy, nie jedną zbiorczą etykietę „brak danych”.
5. Jeżeli pojawi się p08 z J2-v3 i E=12, jakie liczniki zmienią się przy zachowaniu tego samego zestawu obiektów? W którym miejscu zmieni się rozdzielczość udokumentowanego E? Nie usuwaj wersji v2, ale nie licz drugiego zdarzenia.
6. Zredaguj raport podsumowujący w czterech zdaniach, przedstawiający liczbę, kompletność obecności, porównywalność czasu i ograniczenie dotyczące wersjonowania. Raport nie może sugerować, że dane są reprezentatywne poza pierwotnym wykazem.

### Źródła i materiały multimedialne

- [HL7 FHIR R5 Observation – definitions](https://www.hl7.org/fhir/R5/observation-definitions.html), HL7 International, wersja 5.0.0, EN, pierwotna dokumentacja znaczeń pól effective i issued. 
- [RFC 5905: Network Time Protocol Version 4](https://www.rfc-editor.org/info/rfc5905/), IETF/RFC Editor, 2010, EN; źródło formalnych pojęć zegara, przesunięcia i częstotliwości, nie instrukcja konfiguracji w tym zadaniu.
- 📺 [Clock Synchronization in Distributed Real-Time Systems](https://www.youtube.com/watch?v=bnrD2n55dfk), Rajib Mall, IIT Kharagpur/NPTEL, Indie, 15.09.2011, EN.
- 📺 [UMass CS677 – Lecture 12: Clock Synchronization and Logical Clocks](https://www.youtube.com/watch?v=u0yYjN0OBmA), University of Massachusetts Amherst, USA, semestr wiosenny 2024, EN.
- 📺 [Time and Clock Synchronization in Cloud Data Centers](https://www.nptel.ac.in/courses/106104182/lesson/30933?semester=jan2027), NPTEL, Indie, EN, publiczny katalog zajęć na semestr 2027; dokładna data nagrania nieustalona. 

Publiczne strony i ich informacje opisowe sprawdzono podczas opracowania. Nie odtwarzano materiałów, nie kopiowano grafik, nagrań ani muzyki, nie potwierdzono indywidualnych licencji i dostępności napisów. Zadanie nie wymaga dostępu do filmów: należy wyjaśnić różne role znacznika i odczytywać dane wyłącznie z plansz.
