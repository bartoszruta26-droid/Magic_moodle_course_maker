# 88.1 – Zadanie oceniane: pierwszy wpis, ponowne wpisy i czas obserwacji

📚 **Czteroletni kurs naturopaty, semestr VII, moduł 88.1: medycyna społeczna, zdrowie publiczne i epidemiologia.** Zadanie teoretyczno-praktyczne: 145 minut, w tym 105 minut pracy na jawnych papierowych tabelach. Wszystkie dane są wymyślonymi danymi katalogu papierowych kart wystawowych. Nie odnoszą się do ludzi, rzeczywistych zdarzeń zdrowotnych, parametrów biologicznych, procedur, leczenia ani progów. Nie wolno ich interpretować klinicznie lub przenosić ich wartości liczbowych do praktyki medycznej. Ocenie podlega wyłącznie rozumienie konstrukcji wskaźników, poprawność obliczeń i umiejętność opisania ograniczeń.

## Cele i oczekiwany rezultat

Po zaliczeniu pracy uczestnik odróżnia licznik pierwszych zdarzeń, licznik powtarzających się zdarzeń i liczbę obiektów w określonym stanie. Wyjaśnia, dlaczego mianownik oparty na sumie czasów obserwacji odpowiada na inne pytanie niż początkowa liczba obiektów. Uwzględnia wejście i zakończenie obserwacji w różnych chwilach, odróżnia znane zakończenie od braku informacji, interpretuje wynik w odpowiednich jednostkach i odnosi korektę do wersji danych. Potrafi też zbudować kontrprzykład dla twierdzenia, że jednakowe tempo oznacza jednakowy udział obiektów, których dotyczył wpis.

Wynikiem jest pięć opracowanych arkuszy oraz nota końcowa. Wykonanie wymaga prostych operacji na liczbach i jawnego uzasadnienia przyjętych reguł. Nie potrzebujesz żadnych danych zewnętrznych. Kalkulator jest opcjonalny. Nie zbieraj danych od ludzi, nie organizuj obserwacji w środowisku rzeczywistym i nie przekształcaj ćwiczenia w pomiar stanu zdrowia.

## 1. Słownik i teoria

W epidemiologii odróżnia się występowanie zdarzeń nowych w danym okresie od występowania określonego stanu w danej chwili. Wśród miar nowych zdarzeń rozróżnia się proporcję początkowej populacji, której dotyczyło nowe zdarzenie podczas określonej obserwacji, oraz tempo zdarzeń względem odpowiedniego czasu obserwacji. Źródła dydaktyczne CDC i WHO wyjaśniają, dlaczego w mianowniku drugiego rodzaju miary występuje czas, a nie po prostu liczba osób. W naszej pracowni wykorzystujemy wyłącznie strukturę matematyczną tych rozróżnień, zastępując wszystkie elementy rzeczywistości zdrowotnej nieożywionymi kartami archiwum.

W fikcyjnym katalogu pierwsze oznaczenie X może pojawić się tylko raz dla danej karty. Późniejsze oznaczenia X tej samej karty są kolejnymi zdarzeniami wpisu. Karta może też w danej chwili pozostawać w stanie X albo nie. Pierwsze zdarzenie, każde zdarzenie i stan mają odrębne liczniki. Jeżeli w zadaniu obserwujemy pierwsze oznaczenie, czas po pierwszym oznaczeniu nie należy już do mianownika odpowiadającego temu szczególnemu zdarzeniu. Jeżeli obserwujemy wszystkie powtarzające się wpisy, karta nadal może wnosić czas po pierwszym wpisie, zgodnie z regułą zadania i tylko przy rzeczywiście zachowanej obserwacji.

| Symbol | Definicja w modelu papierowym |
|---|---|
| N | Liczba kart na początku ustalonego zamkniętego zestawu, bez wcześniejszego X. |
| F | Liczba kart, które otrzymały pierwszy wpis X w rozpatrywanym okresie. |
| E | Liczba wszystkich wpisów X, również powtórnych, zgodnie z określonym zakresem. |
| T1 | Suma czasów obserwacji do pierwszego X lub udokumentowanego zakończenia, jeśli X nie wystąpiło. |
| T2 | Suma czasów obserwacji wszystkich wpisów, jeśli karta pozostaje w zakresie po pierwszym X. |
| S(t) | Liczba kart posiadających stan X w oznaczonej chwili t. |

Dla pełnej obserwacji zamkniętego zestawu przez wspólny okres proporcja kart z pierwszym X wynosi F/N. Nie ma jednostki czasu w mianowniku. Tempo pierwszych oznaczeń wynosi F/T1 i można zapisać je w jednostce „pierwsze wpisy na kartoturę”, gdzie kartotura oznacza jedną fikcyjną kartę obserwowaną przez jedną turę. Tempo wszystkich wpisów wynosi E/T2. Nie jest ono proporcją kart: jedna karta może dostarczyć kilka wpisów w tym samym okresie. W stanie na chwilę t w mianowniku znajduje się liczba kart, których stan w tej chwili można opisać zgodnie z przyjętym zakresem. Nie zastępuj nieznanych wartości przez brak stanu.

![Cztery odrębne warstwy: pierwsze zdarzenie, powtórzenia, czas, stan](../../assets/88_1_pierwszy_wpis_czas_stan.svg)

*Oryginalna statyczna infografika. Alternatywa: najpierw ustal rodzaj zdarzenia F lub E, potem odpowiedni czas T1 lub T2, na końcu odróżnij stan S(t) i jego zakres.*

```mermaid
flowchart TD
 A[Okres i zbior kart] --> B{Jaki licznik}
 B -->|Pierwsze X| C[F i czas T1]
 B -->|Wszystkie wpisy X| D[E i czas T2]
 B -->|Stan w chwili t| E[S i zbior w tej chwili]
 C --> F[Proporcja F przez N tylko dla wspolnego pelnego okresu]
 C --> G[Tempo F przez T1]
 D --> H[Tempo E przez T2]
 E --> I[Opis stanu i zakresu]
```

Alternatywa: dla każdego pytania wybieramy oddzielny licznik i właściwy mianownik. Tempo uwzględnia jednostkę czasu; proporcja wspólnego zamkniętego zestawu nie. Stan dotyczy określonego momentu. Karty nie są modelami pacjentów.

## 2. Rozwiązany przykład

Cztery karty A–D obserwuje się od początku tury 0 do końca tury 5. Pierwszy X karty A przypada na chwilę 2, a B na chwilę 4. C oraz D nie otrzymują wpisu. Przyjmujemy, że zapis całej obserwacji jest kompletny i znamy zdarzenia przed końcem tury 5. W tej samej obserwacji A dostała jeszcze jeden wpis X w chwili 3. B ma jeden wpis. Stan po wpisie może później się zmienić, lecz nie mamy informacji o stanie końcowym.

| Karta | Pierwsze X | Wszystkie wpisy | T1 | T2 |
|---|---|---:|---:|---:|
| A | 2 | 2 | 2 | 5 |
| B | 4 | 1 | 4 | 5 |
| C | brak | 0 | 5 | 5 |
| D | brak | 0 | 5 | 5 |

F wynosi 2, E wynosi 3, T1 wynosi 16 kartotur, T2 wynosi 20 kartotur. Udział kart z pierwszym oznaczeniem wynosi 2/4, czyli 50% w okresie 0–5. Tempo pierwszych wpisów wynosi 2/16, czyli 0,125 na kartoturę, a tempo wszystkich wpisów 3/20, czyli 0,15 na kartoturę. Nie są to trzy sposoby zapisania jednej liczby. Każda miara odpowiada na odrębne pytanie.

Ktoś twierdzi, że skoro X otrzymały dwie karty, na końcu również dwie karty pozostają w stanie X. Wniosek nie jest uzasadniony. Wiemy, że dwie karty przeszły przez zdarzenie, ale nie znamy reguły utrzymania stanu ani zapisów jego ewentualnego zakończenia. To przykład, w którym seria zdarzeń nie wyznacza automatycznie stanu w określonej chwili. W zadaniach samodzielnych zwróć uwagę właśnie na takie różnice, a nie tylko na arytmetykę.

## 3. 📝 Zadanie A. Zamknięty zestaw i powtórzenia (20 min)

Sześć nowych kart P1–P6, bez wcześniejszego X, jest obserwowanych od chwili 0 do końca chwili 6. W tabeli podano pełne listy zdarzeń. Zdarzenie w chwili 6 należy do końcowego momentu obserwacji, a czas do tego momentu wynosi 6 tur. 

| Karta | Chwile wpisów X |
|---|---|
| P1 | 2, 4 |
| P2 | 4 |
| P3 | 6 |
| P4 | brak |
| P5 | brak |
| P6 | brak |

1. Uzupełnij kolumny F dla obiektu (0/1), E, T1 i T2. Podaj sumy z jednostkami. Wyjaśnij, dlaczego wpis P1 w chwili 4 nie powiększa licznika pierwszych wpisów, ale powiększa licznik wszystkich.
2. Oblicz F/N, F/T1 i E/T2. Nie zapisuj wyniku tempa jako procentu kart. Zachowaj pełny zapis jednostki i okres.
3. Porównaj tempo pierwszych wpisów z innym wskaźnikiem, który błędnie używa mianownika T2. Wskaż wartość liczbową oraz sens błędu: uwzględniono czas, gdy karta nie była już uprawniona do pierwszego X.
4. Redaktor U proponuje notę „w chwili 6 połowa kart ma stan X”. Wskaż, czy można ją wywnioskować z tabeli, i podaj jedną brakującą informację, która zmieniłaby odpowiedź. Sporządź poprawioną dwuzdaniową notę, która zawiera ustaloną proporcję i odrębnie tempo, bez ukrywania różnicy.

Przy oddaniu arkusza dołącz dwie kolumny jednostek oraz jeden przykład obiektu, dla którego T1 i T2 są różne. Wytłumacz, co odróżnia obiekt P3 od P4: oba dostarczają ten sam czas T1, ale do innej części licznika.

## 4. 📝 Zadanie B. Otwarte archiwum i czas rzeczywisty (20 min)

Zestaw R składa się z kart wchodzących do archiwum w różnych chwilach. Wszystkie wchodzą bez wcześniejszego X. Kolumna „koniec zapisu” oznacza ostatni moment kompletnej obserwacji, a wiersz nie dostarcza żadnej informacji poza tym okresem.

| Karta | Wejście | Koniec zapisu | Chwile wszystkich wpisów X w okresie |
|---|---:|---:|---|
| R1 | 0 | 5 | 2, 4 |
| R2 | 1 | 5 | brak |
| R3 | 2 | 6 | 3, 5 |
| R4 | 4 | 6 | brak |
| R5 | 0 | 3 | brak |

Oblicz odrębnie T1 i T2 każdego wiersza, F, E oraz oba łączne tempa. Nie odejmuj czasu przed wejściem ani nie dodawaj czasu po zakończeniu rejestru. W osobnej kolumnie odnotuj, czy pierwsze X zostało zarejestrowane. Dla R5 koniec zapisu w chwili 3 nie potwierdza braku wpisu do chwili 6.

Zastanów się, jak redaktor mógłby utworzyć błędny mianownik, mnożąc pięć kart przez sześć tur. Oblicz tak uzyskany czas i porównaj go z T2. Wyjaśnij, dlaczego oba czasy nie opisują tego samego zestawu obserwacji. Zadanie nie wymaga szacowania niezaobserwowanych zdarzeń. Możesz określić udział kart z udokumentowanym pierwszym wpisem wśród wszystkich pięciu kart, lecz nie nazywaj go proporcją dla wspólnego kompletnego okresu 0–6. Wskaż, które karty nie spełniają warunku obserwacji całego takiego okresu.

Na końcu przeformułuj nieprawidłowy nagłówek „2 z 5 na sześć tur”. Napisz odrębnie informację o kartach i czasach tak, aby czytelnik widział, do których wpisów odnosi się każda miara. Nie zamieniaj brakujących wartości na zera.

## 5. 📝 Zadanie C. Stan a historia zdarzeń (20 min)

W kolejnym fikcyjnym katalogu W wszystkie cztery karty obserwowano od chwili 0 do chwili 6. Nie posiadały początkowo stanu X. Symbol „+” oznacza rozpoczęcie stanu X i jest zdarzeniem wpisu X; symbol „−” oznacza zakończenie stanu. Po zdarzeniu stan obowiązuje od wskazanej chwili do następnego zdarzenia zmieniającego stan. 

| Karta | Historia |
|---|---|
| W1 | +1, −3, +5 |
| W2 | +2, −4 |
| W3 | +4 |
| W4 | brak |

Sporządź tabelę stanu kart po chwilach 2, 4 i 6. Oblicz liczbę S(t) i proporcję kart w tym stanie w każdej z tych chwil. W osobnej tabeli wyznacz F i E do końca chwili 6, T1 i T2. Przyjmujemy, że powtarzający się start stanu po jego zakończeniu jest kolejnym wpisem X, podczas gdy zakończenie stanu nie jest wpisem X. Dla pytania o tempo wszystkich wpisów w tym modelu stosujemy pełny czas obserwacji, bez wyłączania odcinków stanu X. Jest to umowna reguła zadania o kartach, nie ogólna definicja ekspozycji czy ryzyka.

Wyjaśnij, dlaczego w chwili 2 i 6 można otrzymać identyczną liczbę kart w stanie X, a mimo to skład tego zestawu może się różnić. Wskaż nazwy kart w obu chwilach. Następnie zaprojektuj krótką wersję tabeli, w której obserwowano tylko chwilę 6, a historia nie była zachowana. Określ, które z wcześniej obliczonych wartości można by wtedy podać, a których nie. Nie rekonstruuj przebiegu wyłącznie na podstawie stanu końcowego.

## 6. 📝 Zadanie D. Ważenie czasem i zmiana struktury (20 min)

W dwóch wydaniach katalogu Z opisano pierwsze wpisy X dla dwóch typów papierowych kart K i L. Wszystkie dane zostały obliczone zgodnie z regułą T1. Nie znamy liczby początkowej kart ani jednostkowych czasów.

| Wydanie | Typ | Pierwsze wpisy | Kartotury T1 |
|---|---|---:|---:|
| Z1 | K | 3 | 30 |
| Z1 | L | 8 | 20 |
| Z2 | K | 2 | 20 |
| Z2 | L | 12 | 30 |

Oblicz tempo dla każdego typu w obu wydaniach oraz łączne tempo każdego wydania. Następnie oblicz hipotetyczny wspólny wskaźnik z równą wagą obu typów (po połowie). Porównaj wynik z rzeczywiście obserwowanym łącznym tempem. Uzasadnij, dlaczego proporcje pochodzące z liczby kart nie mogą zostać obliczone z tych agregatów. Wskaż, że identyczne tempa w każdej podgrupie mogą współistnieć ze zmianą łącznego tempa, gdy zmienia się udział czasu podgrup.

Zaproponuj również inny zestaw kartotur dla K i L, który daje po połowie całkowitego czasu w obu wydaniach, zachowując wskazane tempa podgrup. Dobierz całkowite liczby zdarzeń, aby hipotetyczne dane były wewnętrznie spójne. Nie przedstawiaj takiego modelu jako kolejnego odczytanego raportu. Wyraźnie oznacz go jako kontrprzykład rachunkowy.

## 7. 📝 Zadanie E. Korekta źródła i nota końcowa (25 min)

Archiwum Q zawiera trzy karty, obserwowane od chwili 0 do chwili 4. Wydanie Q1 opisuje pierwsze X na S1 w chwili 1, S2 bez X i S3 w chwili 3. Pozostałe informacje: wszystkie obserwacje kończą się w chwili 4. W wydaniu Q2 skorygowano wiersz S3: wpis w chwili 3 był kopią wpisu S1, a S3 nie miała własnego pierwszego X. Cały okres obserwacji S3 pozostaje kompletny.

Oblicz F, N, T1, udział F/N i tempo F/T1 w Q1 i Q2. Podaj różnicę w liczniku i mianowniku oraz wyjaśnij, dlaczego korekta dotyczy obu wielkości. W Q2 nie wolno po prostu odjąć jednego wpisu, pozostawiając dawny czas T1, ponieważ karta S3 nie ma zdarzenia kończącego zakres pierwszych wpisów. Zachowaj dwie wersje i zaznacz zmianę. Dla tej analizy nie ma potrzeby ustalania liczby wszystkich powtórnych wpisów.

W końcowej nocie (140–200 słów) wyjaśnij fikcyjnemu czytelnikowi, na czym polega różnica między proporcją kart, tempem pierwszych wpisów, tempem wszystkich wpisów i stanem w określonej chwili. Użyj co najmniej dwóch konkretnych wyników z wcześniejszych arkuszy. Zapisz informację, że Q2 jest korektą dokumentu, a nie nowym zdarzeniem w katalogu. Zaznacz, że wszystkie wnioski ograniczają się do tych papierowych tabel i nie określają parametrów zdrowotnych.

## 8. Źródła i multimedia

- [CDC, Principles of Epidemiology, Lesson 3, Section 2](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section2.html), EN, archiwalna jednostka dydaktyczna o konstrukcji wskaźników.
- [WHO, Basic epidemiology, 2nd edition](https://iris.who.int/bitstream/handle/10665/43541/9241547073_eng.pdf?sequence=1#page=31), EN, ogólne definicje i czas obserwacji. Materiały służą wyłącznie terminologii statystycznej, nie przykładom klinicznym.

| Materiał publiczny | Autor/data/język | Cel |
|---|---|---|
| [Prevalence and Incidence in Epidemiology and Public Health](https://www.youtube.com/watch?v=IwJAKydre6M) | Global Health with Greg Martin, 29.05.2025, EN, region niepotwierdzony | Słownik pojęć. |
| [Person-time Incidence Rate and Incidence Density](https://www.youtube.com/watch?v=DVCGYuICqLQ) | HPH, 16.04.2023, EN, region niepotwierdzony | Konstrukcja mianownika; obliczenia w opisach należy samodzielnie sprawdzać z CDC. |
| [Incidência e Prevalência](https://www.youtube.com/watch?v=GF6Sm_aAMBE) | brunorocha _newlife, 27.04.2021, PT, region niepotwierdzony | Porównanie terminologii portugalskiej; nie samodzielna podstawa źródłowa. |

Metadane sprawdzono 27.12.2026 bez odtwarzania i bez potwierdzenia licencji do powielania. Nie pobierano nagrań ani grafiki. Wszystkie zadania można rozwiązać bez filmów; nie wykorzystuj ich jako instrukcji klinicznych. Rysunki i animacja są autorskie.

[H5P cztery warstwy czasu i stanu](../../h5p/88_1_cztery_warstwy_czasu.h5p) – rzeczywisty pakiet treści ze statycznym sprawdzeniem formatu, cztery hotspoty, cztery etapy, opcjonalny jednokrotny GIF, trzy pytania i feedback. Tekstowy odpowiednik znajduje się w przykładzie i kluczu. Nie trzeba oglądać animacji. Nie potwierdzono renderu ani importu Moodle. [Bank 12 pytań](../../question-bank/88_1.gift), [osobny klucz prowadzącego](klucz-prowadzacego.md).
