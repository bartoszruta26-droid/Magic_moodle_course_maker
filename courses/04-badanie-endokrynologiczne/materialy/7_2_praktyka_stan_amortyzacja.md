# 7.2 — Stan, zdolność amortyzacji i zakres zmiany: pracownia papierowa 🧩

Materiał niezależny, formujący, bez oceniania. W programie modułu 7.2 występuje temat równowagi kwasowo-zasadowej. Z tego zakresu wybieramy wyłącznie ogólną umiejętność odróżniania stanu początkowego od zdolności ograniczania zmiany. Nie uczymy interpretacji wyników medycznych. Zapisane poniżej liczby dotyczą wymyślonych zakładek redakcyjnych, nie stężeń, pH, dawek, biologii ani norm klinicznych. Nie wykonuj żadnych eksperymentów chemicznych ani czynności medycznych. Wszystkie zadania rozwiązujesz ołówkiem na kopii tabeli, a w razie potrzeby ustnie opisujesz rozwiązanie.

## Cel i teoria

W ogólnym nauczaniu chemii pojęcie buforowania oznacza ograniczanie zmiany właściwości układu po określonym oddziaływaniu. Zdolność do ograniczenia zmiany nie jest nieograniczona. Ten sam początkowy stan dwóch układów nie daje informacji, że oba mają identyczną zdolność przeciwstawienia się zmianie. OpenStax, *Chemistry 2e*, rozdział 14.6, przedstawia tę różnicę w kontekście chemicznym. Tutaj celowo pomijamy mechanikę reakcji, receptury, wzory chemiczne i parametry. Papierowa analogia nie odwzorowuje żadnego rzeczywistego płynu ani organizmu.

Wyobraź sobie redakcję dziecięcej wystawy ilustracji. Każda strona indeksu ma dwa rodzaje zakładek o różnych zadaniach: litera L oznacza zakładkę, która wskazuje pierwszą część katalogu, a litera P drugą. W przypadku każdej zakładki istnieje osobna informacja, czy można na niej dokonać redakcyjnej zmiany litery. Wartość pokazana na tablicy opisuje część L spośród wszystkich zakładek; nie pokazuje liczby możliwych zmian. Redakcja chce rozumieć trzy odrębne rzeczy: proporcję początkową, możliwość odwrócenia przypisania oraz skutki redakcyjnej prośby. Aby czytelnik nie mylił tych informacji, prowadzimy cztery pola.

| Pole | Co zawiera | Czego nie rozstrzyga |
|---|---|---|
| S — stan | ile L oraz ile P i jaki jest udział L | które pozycje można zmienić |
| Z — zasób zmiany | liczba odwracalnych kart w każdej kategorii | czy zgłoszono zmianę |
| K — kierunek | L na P albo P na L | faktyczny wynik, gdy brak informacji o zasobie |
| G — granica wniosku | co potwierdzone, co jeszcze nieznane | żadnego fizycznego ani klinicznego skutku |

W tym wymyślonym modelu modyfikacja przenosi zakładkę z jednej kategorii do drugiej bez zmiany tożsamości i liczebności całego katalogu. Zaznaczenie redakcyjne z gwiazdką oznacza dopuszczalność jednorazowej zmiany podczas rundy. Zakładki bez gwiazdki pozostają przypisane tak jak wcześniej. Runda kończy się zapisaniem faktycznych zmian, a nie liczby wszystkich życzeń. To arbitralna reguła gry, a nie proces chemiczny. Jeżeli w innym zadaniu reguła jest zmieniona, trzeba podać to wprost. Nie zakładamy, że kolejne rundy automatycznie przywrócą gwiazdki.

![Cztery odrębne pola: proporcja, odwracalne zakładki, kierunek, granica wniosku.](../assets/7_2_praktyka_mapa_stan_amortyzacja.svg)

```mermaid
flowchart TD
 S["📗 S: stan zapisany"] --> Z["🧩 Z: dostępne zmiany"]
 Z --> K["↔️ K: kierunek i runda"]
 K --> G["📝 G: wynik oraz ograniczenia"]
 G --> S
```

Alternatywa: najpierw ustal stan zapisany, następnie zasób odwracalnych zakładek, kierunek żądania, a na końcu wynik i granice jego interpretacji. Powrót do stanu oznacza rozpoczęcie od nowego zapisu, nie automatyczne odtworzenie poprzednich możliwości.

## Rozwiązany przykład

Katalog A ma cztery zakładki L i cztery P. Wszystkie L są oznaczone gwiazdką, lecz jedynie jedna P jest odwracalna. Katalog B ma dwanaście L i dwanaście P, ale w każdej części tylko dwie pozycje posiadają gwiazdkę. Początkowa proporcja L jest równa w obu katalogach. Redakcja w niezależnych, alternatywnych opowieściach prosi o zmianę trzech pozycji L na P.

W A możliwe są trzy zmiany, zatem po ich zapisaniu zostaje jedna L i siedem P. Udział L wynosi jedną ósmą. W B możliwe są tylko dwie zmiany: dziesięć L, czternaście P. Dwie dokonane zmiany nie oznaczają realizacji całego życzenia; jedna pozostaje niezrealizowana. Udział L wynosi dziesięć dwudziestych czwartych. B zmienił się procentowo mniej, chociaż miał mniej odwracalnych zakładek L; większy mianownik i ograniczenie liczby zmian współtworzą wynik. Nie można zatem opisać zdolności amortyzacji jedynie za pomocą liczby gwiazdek ani jedynie za pomocą obserwowanej proporcji. W tym modelu nazwą zdolności amortyzacji określamy zależność między zleceniem redakcyjnym a zmianą proporcji, zawsze z uwzględnieniem zasad i zrealizowanej części zlecenia.

Gdy prośba dotyczy odwrotnego kierunku, obliczenia nie mogą zaczynać się od liczb zakończonej poprzedniej opowieści. W nowej niezależnej opowieści A może przenieść jedną P do L, B dwie. Liczby cztery i dwa opisujące zasoby L nie mają tu zastosowania. Ważne jest, że określenie „większa zdolność” bez podania kierunku, sposobu rozliczenia i konkretnego zlecenia jest niepełne. Zapisz: „Przy prośbie dotyczącej trzech L katalog B wykazał mniejszą zmianę udziału L, lecz wykonał mniej zmian”. To dokładniejsze niż „B jest stabilny”.

## Stacja 1. Dwie początkowo równe proporcje

Otrzymujesz kartę magazynu ilustracji. Każdy zestaw rozpatruj osobno, a gwiazdki dotyczą wyłącznie stanu początkowego.

| Zestaw | L | P | Odwracalne L | Odwracalne P |
|---|---:|---:|---:|---:|
| C | 6 | 6 | 6 | 2 |
| D | 18 | 18 | 6 | 2 |
| E | 6 | 6 | 2 | 6 |

Redaktor składa w każdym zestawie prośbę o przeniesienie dokładnie dwóch L do P. Wszystkie dopuszczone zmiany zostają zapisane. Sporządź trzy wiersze z wartościami przed i po, liczbą zrealizowanych zmian i liczbą życzeń, które pozostały niewykonane. Ustal, czy stan początkowy identyfikuje zestaw i czy patrząc wyłącznie na stan końcowy, można wnioskować o niewykorzystanej liczbie gwiazdek. Porównaj zmianę udziału L, a nie jego wielkość końcową bez odniesienia do początku.

Następnie przygotuj trzy odrębne kopie wyjściowych stanów. W każdej z nich redaktor prosi o przeniesienie czterech P do L. Wyjaśnij różnicę między C i E, chociaż oba mają identyczny stan początkowy. Jeżeli rzecznik wystawy opisuje C i D zdaniem „D jest cztery razy bardziej odporne niż C”, zaznacz, co jest w tym zdaniu nieudokumentowane i zaproponuj krótkie zdanie podające rzeczywisty wynik porównania. Nie oceniaj jakości katalogu, gdyż zadanie nie ustala żadnego pożądanego udziału L.

## Stacja 2. Kolejne prośby i archiwum rundy

W katalogu F znajdują się L1, L2, L3, L4, P1, P2, P3, P4; gwiazdki mają L1, L2, P1. W pierwszej rundzie wykonano zmianę L1 na P oraz L2 na P. Druga runda odbywa się bez nadawania nowych gwiazdek. Prośba druga dotyczy jednej zakładki L, która ma stać się P, i jednej P, która ma stać się L. Wolno wykorzystać wyłącznie gwiazdkę niewykorzystaną podczas pierwszej rundy. Przeniesienie litery nie zmienia identyfikatora zakładki.

Przygotuj dla każdej rundy osobną kartę stanu, wymieniając pełne identyfikatory obu grup. Wybierz zakładkę dopuszczoną do drugiej rundy. Opisz, dlaczego samo dostrzeżenie P po zmianie nie przyznaje prawa do ponownego odwrócenia litery. Wykaż, ile niewykonanych życzeń istnieje po drugiej rundzie. Autor spisu chce skrócić zapis do „dwie operacje w drugiej rundzie, kolejność obojętna”. Oceń to zdanie na podstawie ustalonej reguły. Przygotuj precyzyjniejszy opis, który będzie zrozumiały również dla osoby nieznającej historii pierwszej rundy.

Rozważ osobną wersję F′, rozpoczynaną od dokładnie takiego samego stanu, w której instrukcja gry mówi o odnowieniu wszystkich gwiazdek przy rozpoczęciu następnej rundy. Załóż, że odnowienie dotyczy tych samych identyfikatorów; redaktor może wybrać na przykład L1, jeżeli aktualnie ma literę P. Czy wynik drugiej rundy musi być identyczny jak wcześniej? Wypisz jako osobny wniosek warunek, bez którego nie można porównywać tych dwóch katalogów.

## Stacja 3. Zewnętrzny stan nie odsłania wszystkich możliwości

Z katalogu G otrzymano wyłącznie spis „sześć L i sześć P, wszystkie zakładki widoczne”. Nie ma danych o odwracalności. W katalogu H dokładnie tyle samo zakładek, lecz znane są cztery odwracalne L i jedna odwracalna P. Katalog I ma sześć L, sześć P i całkowicie potwierdzony brak odwracalnych zakładek. Osoba prowadząca wystawę prosi o zmiany trzech L. Sporządź tabelę możliwych wyników, nie dopisując przypadkowych gwiazdek do G. Uzasadnij, czy brak informacji i potwierdzony brak możliwości są tym samym. Pokaż, przy jakich uzupełnieniach G mógłby naśladować H albo I. Ustal, czy podanie łącznej liczby zakładek do zmiany wystarczy do przewidzenia wyniku w konkretnym kierunku.

Stwórz jedno zdanie, które powstrzyma redaktora przed potraktowaniem nieznanego zasobu jako zera. W drugim zdaniu wskaż, co można powiedzieć o proporcji początkowej wszystkich trzech katalogów niezależnie od wyniku rundy. W trzecim zaproponuj bezstronne uzupełnienie papierowej informacji, które dotyczy wyłącznie reguł katalogu, nie osób.

## Stacja 4. Dwie odrębne przyczyny małej zmiany

Zestaw J ma osiem L i osiem P, z czego osiem L jest odwracalnych. Zestaw K ma osiem L i osiem P, ale tylko jedną odwracalną L. W każdym redaktor żąda pięciu zmian L na P. Zestaw M ma czterdzieści L i czterdzieści P, z czego osiem L jest odwracalnych, i otrzymuje identyczne żądanie. Po zapisaniu wszystkich możliwych zmian wylicz udział końcowy L i wielkość jego zmiany w punktach procentowych. Ustal, czy mała zmiana wynika z mniejszej zrealizowanej części żądania, większego mianownika, obu, czy z nieznanej przyczyny. Dla każdej pary wymyśl jedną rzetelną informację, którą wolno przekazać, unikając niejasnego rankingu „najbardziej odpornego” katalogu.

Rzecznik zamierza pokazać jedynie wykres końcowego udziału L. Zaproponuj układ nagłówków tabeli, który pozwala odróżnić wynik liczbowy od zakresu realizacji. Sprawdź, czy dodanie kolejnych zakładek do katalogu M w niezmienionej proporcji przy niezmienionym zasobie odwracalnym pozwala uzyskać jeszcze mniejszą zmianę udziału. Wyjaśnij, dlaczego taka zmiana postaci katalogu nie oznacza sama w sobie wzrostu jego zdolności do dokonania konkretnej redakcyjnej operacji.

## Stacja 5. Kontrola zdania i granica analogii

W fikcyjnym katalogu N zapisano „udział L: połowa”. Runda dotyczyła dwóch zmian, po których na wykresie pojawił się udział L równy jednej trzeciej. Brakuje liczebności oraz kierunku, a dokument nie mówi, czy zlecenie zostało wykonane w całości. Redaktor uznał, że wszystkie dane są kompletne. Zbuduj dwie odrębne możliwe historie zgodne z tym krótkim zapisem, różniące się mianownikiem i liczbą zrealizowanych zmian. Następnie zaproponuj historię pozornie zgodną z wykresem, ale sprzeczną z żądaniem dwóch zmian w ustalonym modelu. Wyjaśnij różnicę między nieznanym a niemożliwym, pamiętając, że cały katalog zachowuje liczbę zakładek i że liczymy zmianę litery, nie liczbę obserwacji.

Na końcu przygotuj notę dla osoby, która pierwszy raz korzysta ze stacji. W nocie odróżnij początkową proporcję od możliwości jej zmiany i od ilości rzeczywiście zrealizowanych zmian. Uwzględnij wpływ kierunku, wersji reguł i mianownika. Zakończ zdaniem wyznaczającym granice analogii: rozwiązania łamigłówek nie mówią nic o właściwościach organizmu, rzeczywistych substancji ani ich leczeniu.

## Zasoby i dostępność

- [OpenStax, Chemistry 2e, 14.6 Buffers](https://openstax.org/books/chemistry-2e/pages/14-6-buffers), wydanie 2019, EN: źródło naukowego rozróżnienia stanu i zdolności buforowania; wyłącznie lektura pojęciowa, nie wykonywanie przedstawionych doświadczeń.
- [Khan Academy, Buffer capacity](https://www.youtube.com/watch?v=pnPWdDOR9XE), 14.03.2016, EN; materiał ogólnochemiczny, identyfikacja i opis zweryfikowane, odtworzenie i licencja niepotwierdzone.
- [Khan Academy, Capacidad amortiguadora](https://es.khanacademy.org/science/ap-chemistry-beta/x2eef969c74e0d802%3Aacids-and-bases/x2eef969c74e0d802%3Abuffers/v/buffer-capacity-ap), ES, data niepotwierdzona; ten sam dostawca, nie niezależne potwierdzenie; link do pojęcia.
- [Chemistry Part 17: Buffers and Titrations](https://www.youtube.com/watch?v=InmhCdp-5Lk), wykład ogólnochemiczny, ok. 2021, język i autor niepotwierdzone w metadanych; nie traktuj jako źródła procedur; dostępność i licencja niepotwierdzone.
Żadnego filmu ani ilustracji zewnętrznej nie kopiujemy; podajemy wyłącznie odsyłacze, których opis sprawdzono 27.12.2026. Alternatywą jest powyższa teoria i własna mapa. 

🔎 [Interaktywna mapa H5P](../h5p/7_2_praktyka_mapa_stan_amortyzacja.h5p): cztery pola odkrywane kolejno, cztery fazy, własna animacja GIF, trzy pytania z feedbackiem, pełna alternatywa tekstowa. Pakiet sprawdzony statycznie; nie importowano do Moodle i nie potwierdzono renderowania. [Klucz do stacji](7_2_praktyka_stan_amortyzacja_klucz.md) i [samotest](7_2_praktyka_stan_amortyzacja_samotest.md) służą wyłącznie samodzielnej nauce.
