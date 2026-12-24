# 12.7. Telemedycyna i zdalne monitorowanie

*Materiał szkoleniowy do recenzji klinicznej i prawnej. Zajęcia wykorzystują fikcyjne raporty. Nie wykonuje się badań, nie uruchamia urządzeń u pacjentów i nie zmienia leczenia.*

## Cele

Uczestnik wyjaśnia ograniczenia teleporady w pulmonologii, rozróżnia monitorowanie ciągłe i okresowe, identyfikuje błędy danych domowych oraz planuje bezpieczne przekazanie informacji do zespołu. Potrafi rozpoznać sytuację wymagającą natychmiastowej pomocy zamiast oczekiwania na zdalną odpowiedź. Rozumie, że zapis monitorowania nie stanowi diagnozy ani gwarancji bieżącej obserwacji przez personel.

## 1. Organizacja opieki zdalnej

Teleporada może wspierać omówienie wyników, edukację, ocenę zgłaszanych objawów i kontrolę uprzednio ustalonego planu opieki. Nie pozwala na pełne badanie fizykalne i może być niewystarczająca przy nowych albo nasilających się objawach. Portal Pacjent.gov.pl wskazuje potrzebę prywatnego miejsca, przygotowania dokumentacji i otwartej komunikacji o stanie zdrowia [1].

| Pytanie | Co ustalić w ćwiczeniu |
|---|---|
| Kto uczestniczy? | Role, zgoda na udział, właściwa identyfikacja przez uprawniony personel |
| Gdzie jest dana osoba? | Możliwość wezwania pomocy w razie zagrożenia; na karcie tylko dane fikcyjne |
| Jaki jest cel kontaktu? | Kontrola, pytanie, omówienie wyniku czy nowe pogorszenie |
| Jakie dane są dostępne? | Objawy, czas pomiaru, źródło i ograniczenia urządzenia |
| Kiedy będzie odpowiedź? | Uzgodnione godziny obsługi monitoringu i kanał pilnego kontaktu |
| Kiedy potrzebna jest wizyta? | Gdy nie można wiarygodnie ocenić stanu zdalnie; decyzja właściwego profesjonalisty |

W realnym przypadku nasilona duszność, utrata przytomności, silny ból w klatce piersiowej lub inne oznaki nagłego zagrożenia wymagają odpowiedniej pilnej reakcji. W Polsce w bezpośrednim zagrożeniu należy dzwonić pod 112 lub 999 [2]. Nie czekać, aż system zdalnego monitorowania potwierdzi odbiór danych.

## 2. Domowa pulsoksymetria i spirometria

Pulsoksymetr szacuje wysycenie krwi tlenem; nie mierzy bezpośrednio wentylacji ani stężenia dwutlenku węgla. FDA opisuje ograniczenia zależne m.in. od ukrwienia, temperatury, pigmentacji skóry i właściwości urządzenia [3]. Wartość może różnić się od rzeczywistego stanu, więc nie należy ignorować objawów na podstawie pozornie uspokajającego odczytu. Nie wszystkie urządzenia konsumenckie są przeznaczone do decyzji klinicznych.

Spirometria domowa może dostarczać danych trendu, ale zależy od właściwego sprzętu, przeszkolenia, jakości manewru i oceny przeciwwskazań. ATS/ERS omawiają wymagania pomiarowe, jakość, bezpieczeństwo i raportowanie w standardzie spirometrii [4]. Zdalne wyniki nie zastępują pełnowartościowego badania diagnostycznego, jeśli nie wykazano porównywalności. W trakcie kursu nie prowadzimy rzeczywistych manewrów oddechowych ani kwalifikacji do domowego badania.

```mermaid
flowchart TD
 A["Nowe dane lub zgłoszone objawy"] --> B{"Oznaki nagłego zagrożenia?"}
 B -->|Tak| C["Pilna pomoc ratunkowa"]
 B -->|Nie| D["Kontrola źródła i jakości"]
 D --> E["Przekazanie do właściwego zespołu"]
 E --> F["Uzgodniony termin oceny"]
```

Opis: najpierw bezpieczeństwo, potem jakość danych i przekazanie; nie jest to samodzielny algorytm diagnozy ani ustawiania urządzeń.

## 3. Pracownia A: dziennik i obliczenia (25 minut)

Fikcyjny zapis tygodniowy, wyłącznie do nauki jakości danych. Zespół miał otrzymać jeden raport dziennie; nie ma tu uniwersalnego zalecenia częstotliwości.

| Dzień | Raport | SpO2 z fikcyjnego urządzenia | Uwaga |
|---|---|---:|---|
| 1 | Tak | 96% | Brak dodatkowych informacji |
| 2 | Tak | 95% | Inna pora pomiaru |
| 3 | Nie | — | Brak transmisji |
| 4 | Tak | 96% | Niejasny identyfikator sprzętu |
| 5 | Tak | 94% | Zgłoszone nowe objawy |
| 6 | Nie | — | Przyczyna nieznana |
| 7 | Tak | 95% | Brak oceny jakości |

Kompletność raportów: 5/7 × 100% ≈ 71,4%. Brakujące raporty: 2/7 ≈ 28,6%. Rozstęp zapisanych wartości: 96−94 = 2 punkty procentowe. Nie interpretujemy tego rozstępu jako zmiany klinicznej, ponieważ pora, sprzęt, objawy i jakość różnią się lub są nieznane. Brak danych nie jest wynikiem równym zero. Średnia z dostępnych odczytów nie rozstrzyga bezpieczeństwa.

Dodatkowa karta spirometryczna: FEV1 wynosi fikcyjnie 2,10 L w okresie A i 1,95 L w B. Różnica B−A = −0,15 L (−150 mL), względnie −0,15/2,10 ×100% ≈ −7,1%. Przed interpretacją trzeba znać jakość, sposób pomiaru i warunki porównania; nie stosować przykładowej wartości jako progu alarmowego [5].

## 4. Pracownia B: sześć sytuacji (25 minut)

| Fikcyjny przypadek | Oczekiwana odpowiedź |
|---|---|
| Pacjent opisuje nasilającą się duszność mimo pozornie prawidłowego odczytu. | Nie uspokajać na podstawie liczby; rozpoznać potrzebę pilnej oceny, a w bezpośrednim zagrożeniu pomocy ratunkowej. |
| Urządzenie ma flagę niewystarczającego sygnału. | Oznaczyć niepewność i przekazać do weryfikacji, nie korygować ręcznie wyniku. |
| Dwa raporty spirometrii pochodzą z różnych urządzeń. | Nie zakładać zamienności; zweryfikować metadane i jakość. |
| Osoba zakłada, że jej aplikacja jest obserwowana całą dobę. | Wyjaśnić godziny obsługi oraz odrębne kanały pilnej pomocy. |
| Opiekun prosi o zwiększenie przepływu tlenu przez aplikację. | Nie zmieniać ustawień; skontaktować się z odpowiednim zespołem zgodnie z planem opieki. |
| System przypisuje wynik do niezweryfikowanej osoby. | Wstrzymać wykorzystanie błędnych danych, zgłosić zdarzenie zgodnie z procedurą. |

## 5. Pracownia C: projekt bezpiecznego monitorowania (30 minut)

Zaprojektuj fikcyjny formularz: data, czas, rodzaj danych, identyfikator syntetyczny, informacja o jakości, zgłoszone objawy, status odczytu przez personel, odpowiedzialna rola i kolejny termin. Uwzględnij możliwość braku sprzętu, łączności i kompetencji cyfrowych. Zapewnij alternatywę w postaci uzgodnionej wizyty lub kontaktu telefonicznego. Dane zdrowotne wymagają szczególnej ochrony na podstawie RODO art. 9; stosuje się minimalizację, kontrolę dostępu i bezpieczeństwo odpowiednie do ryzyka [6]. Nie umieszczaj prawdziwych raportów w publicznych formularzach ani repozytorium.

Ocena: 0–2 pkt za kompletność, jakość danych, matematykę, poprawną eskalację, prywatność i dostępność. Próg 10/12 z zaliczeniem bezpieczeństwa oraz ochrony danych. Nie zastępuje kwalifikacji medycznych.

## Bibliografia

1. Pacjent.gov.pl. [Jak w pełni skorzystać z wizyty](https://pacjent.gov.pl/jak-w-pelni-skorzystac-z-wizyty).
2. Pacjent.gov.pl. [Kiedy wezwać karetkę](https://pacjent.gov.pl/kiedy-wezwac-karetke).
3. FDA. [Pulse Oximeter Basics](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics).
4. Graham BL i wsp. [Standardization of Spirometry 2019 Update. ATS/ERS Technical Statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/). Am J Respir Crit Care Med. 2019;200:e70–e88.
5. Stanojevic S i wsp. [ERS/ATS technical standard on interpretive strategies for routine lung function tests](https://publications.ersnet.org/content/erj/60/1/2101499). Eur Respir J. 2022;60:2101499.
6. UE. [Rozporządzenie 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=PL). Art. 5,9,32.

*Przed publikacją potrzebna niezależna recenzja kliniczna, prawna i próba importu Moodle.*
