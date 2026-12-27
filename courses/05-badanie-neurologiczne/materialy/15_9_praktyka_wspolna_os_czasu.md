# 15.9 — Praktyka formująca: wspólna oś czasu w edukacji zdalnej

> 🌐 Materiał do samodzielnej pracy, nieoceniany. W obrębie tematu 15.9 (telemedycyna i edukacja globalna) ćwiczymy wyłącznie koordynację fikcyjnych warsztatów edukacyjnych z kartami papierowymi. Nie jest to instrukcja telekonsultacji, badania, oceny stanu zdrowia ani interwencji. Nie używamy danych osobowych, medycznych, nagrań lub prawdziwych placówek. Wymyślone ośrodki A, B i C służą tylko rachunkom. 

## 🎯 Cel

Uczestnik potrafi odróżnić lokalne wskazanie zegara od chwili zdarzenia, sprowadzić pełne znaczniki czasu do wspólnego odniesienia UTC, obliczyć rzeczywisty odstęp z uwzględnieniem zmiany daty oraz wykazać różnicę między wysłaniem materiału a jego udostępnieniem odbiorcy. Umie też określić granicę pewnego wnioskowania, kiedy brakuje przesunięcia czasu, i zaproponować asynchroniczną alternatywę dla zajęć na żywo.

Współpraca edukacyjna na odległość wymaga jasnego oznaczania terminów. Gdy uczestnicy czytają materiały w różnych miejscach, każdy może patrzeć na własny zegar i mimo to rozumieć inną datę. W zadaniach nie korzystamy z przelicznika internetowego ani rzeczywistych stref państw. Wszystkie przesunięcia są ustalone w treści. Nie zakładamy przestawiania zegarów podczas poszczególnych przypadków. Jedna sekunda czy minuta fikcyjnego czasu nie oznacza czasu reakcji człowieka i nie służy wyznaczeniu żadnej oceny zdrowotnej.

## 📐 Trzy pytania o każdy wpis

Pełny znacznik ma datę, wskazanie zegara i przesunięcie względem UTC. W zapisie 2027-01-05T14:00:00+02:00 przesunięcie +02:00 oznacza, że lokalne wskazanie jest o dwie godziny późniejsze od wspólnego odniesienia. Żeby otrzymać UTC, odejmujemy przesunięcie od lokalnego czasu razem z datą. W tej konwencji znak Z przy pełnym znaczniku oznacza wartość podaną w UTC. Zgodnie z aktualizacją RFC 9557 nie wyciągamy z Z wniosku, że lokalna strefa jest znana. Oznaczenie lokalnej strefy i przesunięcia konkretnego zdarzenia nie są tym samym. Reguły czasu prawnego w rzeczywistych miejscach mogą się zmieniać; dla przyszłego terminu wymagają aktualnego sprawdzenia.

Jeżeli przesunięcie jest ujemne, odejmujemy liczbę ujemną, a więc dodajemy jej wartość bezwzględną. Dla dowolnego fikcyjnego wpisu lokalnego przy oznaczeniu L, przesunięciu O oraz chwili w UTC oznaczonej U obowiązuje U=L−O i odwrotnie L=U+O. Operujemy na dacie i godzinie łącznie. Na przykład 01:00+03:00 oznacza poprzedni dzień o 22:00 UTC, natomiast 23:00−03:00 oznacza następny dzień o 02:00 UTC. Rachunek obowiązuje jedynie, gdy komplet daty i wartości przesunięcia uznajemy za wiarygodny.

W kartach materiałów edukacyjnych oznaczmy dodatkowo:
- **W** — autor po raz pierwszy wysłał kartę.
- **D** — karta stała się dostępna w miejscu odbiorcy, zgodnie z wpisem.
- **P** — odbiorca potwierdził przyjęcie. To nie jest automatycznie potwierdzenie przeczytania, zrozumienia ani akceptacji treści.
- **Z** — wspólny termin zajęć. W tabelach obok litery Z zawsze dopisz „plan”, aby nie mylić go z sufiksem UTC.

Wszystkie cztery określenia dotyczą znaczenia zdarzenia. To, że znaczniki wskazują różne chwile, nie mówi jeszcze, co zdarzyło się pomiędzy nimi. Możemy policzyć różnicę D−W, ale nie możemy z niej odtworzyć podziału czasu między ewentualne pośrednie zdarzenia, okres aktywnego czytania, przerwy czy jakość połączenia. Nie używamy takich różnic jako wskaźników ludzkiej sprawności.

| Rodzaj informacji | Jak ją zachować? | Co pozostaje nierozstrzygnięte? |
|---|---|---|
| Wskazanie zegara | data, godzina i przesunięcie | wiarygodność źródła zegara |
| Chwila UTC | pełna data i godzina Z | lokalne preferencje odbiorcy |
| Wysłanie W | chwila i identyfikator karty | odbiór i zrozumienie |
| Dostęp D | chwila i wersja materiału | rozpoczęcie własnej pracy |
| Potwierdzenie P | chwila i treść potwierdzenia | pełnia dostępu i jakość nauki |

## 🗺️ Infografika i schemat

![Cztery karty: A 14:15+02 = 12:15Z, B 07:15−05 = 12:15Z, D 12:35Z, P 13:00Z; wspólna oś pokazuje 20 i 25 minut.](15_9_praktyka_wspolna_os_czasu.svg)

```mermaid
flowchart TD
 A["📄 Zapis lokalny + przesunięcie"] --> B["Przeliczenie pełnej daty do UTC"]
 B --> C["Wspólna oś: W, D, P, Z-plan"]
 C --> D["Różnica czasu i kolejność"]
 C --> E["Znaczenie poszczególnych zdarzeń"]
 D --> F["Opis pewny i ograniczenie"]
 E --> F
```

Alternatywa: najpierw zachowujemy zapis źródłowy, potem obliczamy datę i godzinę w UTC. Porównujemy czas na jednej osi, ale oddzielnie zapisujemy rodzaj zdarzenia. Wnioskujemy wyłącznie o tym, co rzeczywiście wynika z przekazanych kart.

## ✍️ Przykład rozwiązany krok po kroku

Fikcyjna pracownia A wysłała kartę „Model 3” 05.01.2027 o 14:15+02:00. Pracownia B odnotowała tę samą chwilę na kopii potwierdzenia nadania jako 05.01.2027 07:15−05:00. Następnie materiał stał się dostępny u odbiorcy o 12:35Z, a odbiorca przesłał potwierdzenie o 13:00Z, tego samego dnia.

| Zdarzenie | Wskazanie | Przeliczenie UTC |
|---|---|---|
| W u autora | 05.01 14:15 +02 | 05.01 12:15Z |
| kopia W u B | 05.01 07:15 −05 | 05.01 12:15Z |
| D | 05.01 12:35Z | 05.01 12:35Z |
| P | 05.01 13:00Z | 05.01 13:00Z |

1. Dla A odejmujemy 2 godziny. Dla B dodajemy 5. Wynik ten sam: oba wskazania odpowiadają tej samej chwili, a opis źródłowy określa je jako zapis jednego zdarzenia. Bez identyfikatora zdarzenia równość czasu nie dowodziłaby tożsamości dwóch wpisów.
2. D od W dzieli 20 minut, P od D 25, P od W 45. Każda liczba odpowiada innemu zakresowi i nie wolno zamieniać ich opisów.
3. Nie wiemy, czy karta została przeczytana natychmiast po D. Potwierdzenie jest dowodem jego zarejestrowania według modelu, nie zrozumienia treści.
4. Zdanie do protokołu: „Źródła zgodnie lokują W o 12:15Z. D odnotowano o 12:35Z, P o 13:00Z. Odstępy wynoszą odpowiednio 20 i 25 minut. Czas rzeczywistej pracy z kartą nie został zarejestrowany”.

## 🛠️ Stacja 1. Jeden termin, trzy lokalne zegary

Warsztat modelowania kształtów ma rozpocząć się 12.02.2027 o 15:00Z. Ośrodek A ma stałe przesunięcie +01:00, B ma +05:30, C ma −04:00. W zaproszeniu uczestnika B pominięto pół godziny i wpisano 20:00. Uczestnik C twierdzi, że termin dotyczy 15:00 lokalnie w każdym ośrodku.

1. Oblicz i zapisz trzy właściwe lokalne znaczniki z pełną datą i przesunięciem. Następnie odwróć każde przeliczenie, by potwierdzić powrót do 15:00Z.
2. Przelicz wadliwy czas 20:00+05:30 na UTC i podaj różnicę od planowanego terminu. Wyjaśnij, dlaczego przesunięcia nie muszą wynosić całych godzin.
3. Wykaż na przykładzie C, że plan „15:00 lokalnie w każdym miejscu” oznacza różne chwile. Podaj obie wartości, nie tylko różnicę zegarów.
4. Zredaguj krótkie zaproszenie dla grup A, B, C. Umieść wspólny punkt odniesienia i czytelną lokalną datę; nie podawaj godzin słownie bez oznaczeń. Napisz, na jakich fikcyjnych założeniach opiera się karta.

## 🧮 Stacja 2. Przejście przez północ

Cztery karty wiadomości otrzymały poniższe zapisy; chodzi o cztery odrębne zdarzenia w jednym fikcyjnym archiwum.

| ID | Rodzaj | Lokalny zapis |
|---|---|---|
| M1 | W | 2027-03-08 23:45 −02:00 |
| M2 | D | 2027-03-09 04:10 +02:00 |
| M3 | P | 2027-03-09 00:25 −02:00 |
| M4 | kontrola listy | 2027-03-09 01:50 +01:00 |

1. Przelicz wszystkie znaczniki do UTC, zapisując pełną datę po przeliczeniu.
2. Ułóż je chronologicznie. Wskaż, dlaczego M1 z lokalną datą 8 marca nie musi być pierwszą kartą na wspólnej osi. 
3. Wyznacz odstępy W→D i D→P dla tej samej karty materiału oraz ich sumę. Wyjaśnij znaczenie każdego odstępu.
4. W osobnym wariancie M4 zostało błędnie wpisane z datą 10 marca, choć godzina i przesunięcie pozostały bez zmian. Pokaż, jakie następstwo wynikłoby z nowego wpisu. Nie rozwiązuj sprzeczności przez skryte poprawienie daty.

## 🔄 Stacja 3. Materiały dostępne przed zajęciami

Autor planuje otworzyć zadanie o 09:00Z 18.04.2027. W chwili 08:15Z wysłał kartę K. Ośrodek X (+03) odnotował D o 11:35 lokalnie i P o 12:10 lokalnie. Ośrodek Y (−04) odnotował D o 05:20 lokalnie, brak P. Wszystkie daty lokalne 18 kwietnia. Nie ma informacji, ile czasu kto studiował kartę.

1. Ustal oba D i dostępne P jako pełne znaczniki UTC. Potem zaznacz położenie otwarcia zadania względem dostępności każdej kopii.
2. Oblicz długość okresu od dostępności D do planowanego otwarcia dla X oraz Y z zachowaniem znaku: dodatni, jeżeli D jest wcześniejsze. Wyjaśnij, co oznacza wynik ujemny.
3. Oblicz odstęp W→D dla obu ośrodków. Porównaj z odpowiedzią na punkt 2. Wskaż, dlaczego różnią się interpretacje obu obliczeń.
4. Zaproponuj odpowiedni organizacyjny komunikat do uczestników: ćwiczenie papierowe może być oddane niezależnie od spotkania po odebraniu właściwej wersji karty. Nie obiecuj konkretnej godziny w imieniu nieznanego odbiorcy; sama obserwacja D nie potwierdza jego dostępności osobistej.

## 🔍 Stacja 4. Brak przesunięcia i dwa warianty

Archiwum ma kartę W 2027-05-04 10:00Z. Drugi zapis D mówi jedynie „4 maja 12:00”, bez przesunięcia. Znane są dwa możliwe fikcyjne ośrodki: A (+03:00) i B (+01:00). Na papierze nie ma jednak ich identyfikatora. Nie rozstrzygamy, kto jest autorem wpisu.

1. Oblicz możliwe wartości D w UTC dla obu ośrodków.
2. Dla obu wariantów oblicz D−W. Który wariant jest późniejszy od W, a który wcześniejszy? W tym modelu W oznacza moment pierwszego wysłania tej samej karty; jeśli wynik jest sprzeczny z takim założeniem, trzeba to wskazać, a nie zmieniać danych.
3. Czy z tej sprzeczności wynika, że drugi wariant musi być rzeczywisty? Uzasadnij odpowiedź. Uwzględnij możliwość błędnego wpisu daty, rodzaju zdarzenia lub zegara.
4. Przygotuj wiadomość do archiwisty: czego potrzebujesz, aby odtworzyć wiarygodną kolejność? Wskaż co już wiadomo z wpisów i czego brak; nie używaj prawdziwych danych kontaktowych.

## 🤝 Stacja 5. Plan dwóch rund i alternatywy asynchronicznej

A ma przesunięcie +02, B +08, C −05. W fikcyjnym modelu każdy ośrodek deklaruje dostępność lokalnie między 09:00 włącznie i 17:00 wyłącznie, tego samego dnia 15 czerwca 2027. Warsztat trwa jedną godzinę, jego zakończenie dokładnie o 17:00 jest dopuszczalne. Nie są to dane rzeczywistych osób.

1. Przelicz trzy okna dostępności na UTC, uwzględniając datę. Ustal, czy istnieje wspólny godzinny przedział dla wszystkich.
2. Wybierz godzinę, która mieści się w oknach A i B, oraz osobną godzinę dla A i C. Podaj daty, przedziały UTC i lokalne dla uczestniczących ośrodków. Nie wpisuj B do drugiej ani C do pierwszej tylko ze względu na dostępność A.
3. Zaproponuj sposób przekazania identycznego zadania asynchronicznie, zachowując wersję karty i oddzielnie wpisując W, D, P. Wyjaśnij, w czym taki wybór różni się od wymuszenia wspólnej godziny.
4. Sporządź końcową notatkę: które elementy planu wynikają z arytmetyki, które z deklarowanych fikcyjnych okien, a które wymagają jeszcze potwierdzenia przez uczestników. Nie uznawaj braku udziału za brak zainteresowania.

## 🎬 Materiały do pracy

[Autorska animacja bez dźwięku](15_9_praktyka_wspolna_os_czasu_etapy.gif) pokazuje cztery fazy odkrywania wpisów W, kopii W, D i P. [Storyboard](15_9_praktyka_wspolna_os_czasu_storyboard.md) jest **nieoperacyjną specyfikacją H5P**, ponieważ w sprawdzonym kursie nie ma zweryfikowanego zgodnego pakietu. Równoważny opis statyczny: oba W 12:15Z, D 12:35Z i P 13:00Z. Nie trzeba oglądać animacji.

## 📚 Źródła

- [RFC 3339, Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339.html) — EN, 2002, sekcja 4.2, matematyczna definicja przesunięcia.
- [RFC 9557, Timestamps with Additional Information](https://www.rfc-editor.org/rfc/rfc9557.html) — EN, 2024, aktualizacja znaczenia informacji o strefie, odróżnienie reguł strefy od lokalnego przesunięcia.
- [IANA, Time Zone and Daylight Saving Time Data](https://www.iana.org/time-zones/tz-link) — EN, zmienne reguły czasu, publiczny opis bazy. Nie używamy rzeczywistych stref w zadaniach.
- [Pi-stacja Geografia — Czas na Ziemi #3](https://www.youtube.com/watch?v=N05zLdqpbBk) — PL, około 2024, film wprowadzający w strefy czasowe, opis licencji CC BY-NC-SA 4.0 z ograniczeniami wykorzystania elementów składowych; link.
- [Miroslav Čapek, Zeměpis — Časová pásma, datová linie](https://www.youtube.com/watch?v=mTioRTlXKzE) — CZ, 17.10.2020, lekcja geografii, licencja niepotwierdzona.
- [BIPM, Patrizia Tavella — Progressing towards a continuous UTC](https://www.youtube.com/watch?v=3TvWLwv5NCs) — EN, 07.09.2026, wykład specjalistyczny o międzynarodowej koordynacji czasu; kontekst instytucjonalny, nie instrukcja obliczeń. Publiczna publikacja nie oznacza zezwolenia na kopię.

Metadane sprawdzono 27.12.2026, nie odtwarzano wideo, nie kopiowano treści. Pozostałe źródła językowe pominięto, jeśli brakowało trafności lub potwierdzonego pochodzenia. 

[Klucz](15_9_praktyka_wspolna_os_czasu_klucz.md) · [Samosprawdzenie](15_9_praktyka_wspolna_os_czasu_samosprawdzenie.md)
