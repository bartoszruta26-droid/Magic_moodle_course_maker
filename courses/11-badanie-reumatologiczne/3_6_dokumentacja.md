# 3.6. Dokumentacja badania reumatologicznego

[Spis kursu](course.md) · [Multimedia i H5P](modul-03/03-06/media.md)

> Materiał dydaktyczny do niezależnego przeglądu klinicznego i prawnego. Wszystkie karty są fikcyjne. Nie wykonujemy badań uczestników, nie wydajemy rozpoznań, nie aktualizujemy rzeczywistych kartotek. Cel tematu: 2500–3500 słów.

## 1. Dokumentacja jako odtwarzalna informacja

Dobrze prowadzona dokumentacja pozwala odróżnić informacje zgłaszane przez osobę od obserwacji specjalisty, wyników uzyskanych określoną metodą i interpretacji klinicznej. W reumatologii szczególnie ważne jest rozdzielenie strony ciała, okolicy anatomicznej, okoliczności obserwacji i zmian w czasie. Późniejsze porównanie wymaga wiedzy, czy dwie notatki odnoszą się do tego samego miejsca i porównywalnego sposobu oceny. Samo określenie „lepiej” nie informuje, co się zmieniło ani kto stwierdził zmianę.

Rzecznik Praw Pacjenta [1] przypomina, że pacjent ma prawo do dostępu do dokumentacji dotyczącej jego zdrowia i świadczeń. Rzetelny wpis jest ważny zarówno dla ciągłości opieki, jak i dla zrozumienia informacji przekazywanej pacjentowi. Polskie rozporządzenie dotyczące dokumentacji medycznej (tekst jednolity Dz.U. 2026 poz. 1391, § 4) [2] określa zasady wpisów i postępowania z błędnymi wpisami papierowymi. W przypadku omyłki nie skreślamy wpisu w sposób uniemożliwiający zachowanie jego treści; dokumentacja papierowa wymaga adnotacji o przyczynie, daty i oznaczenia osoby dokonującej poprawki. System elektroniczny musi odpowiadać obowiązującym wymaganiom prawnym i procedurom podmiotu. W ćwiczeniu prowadzimy wyłącznie modelowy ślad zmian, nie zastępujący konkretnej konfiguracji systemu EDM.

## 2. Stacja A. Cztery warstwy informacji

Uczestnik otrzymuje fikcyjny zapis: „Od trzech dni, według relacji osoby, trudniej zapinać guziki. W karcie obok zapisano 12, bez jednostki i strony. Brak wyniku oceny po drugiej stronie”. Na osobnych kartkach wypisuje relację, ewentualny zapis obserwacji, brakujące metadane oraz informację wymagającą wyjaśnienia. Liczba pozbawiona opisu nie jest interpretowana jako pomiar określonej cechy. Nie dopisujemy rozpoznania z braku danych.

| Warstwa | Przykład poprawnego zapisu | Typowa pułapka |
|---|---|---|
| Relacja | Osoba zgłasza trudność podczas zapinania guzików. | Zamiana relacji na wynik testu |
| Wynik | W modelowej karcie widnieje 12, bez jednostki. | Domyślna jednostka albo przypisanie strony |
| Kontekst | Nie podano metody ani daty uzyskania liczby. | Przyjęcie daty wydruku za datę obserwacji |
| Wyjaśnienie | Ustalenie metryki ze źródłem przez uprawniony zespół. | Uzupełnienie braków zgadywaniem |

Porównaj zapis z **[H5P: mapa wpisu](modul-03/03-06/mapa_wpisu.h5p)**: hotspoty pokazują cztery warstwy, a animowana sekwencja obrazuje ich uporządkowanie. Tekstową alternatywą jest powyższa tabela; animacja nie jest potrzebna do zaliczenia.

## 3. Stacja B. Sześć przypadków dokumentacyjnych

W parach jedna osoba otrzymuje fikcyjną kartę, druga weryfikuje zapis pod kątem źródła, czasu i tego, czy wniosek nie przekracza danych. Role zmieniamy co dwie karty. Nie korzystamy z własnych pomiarów, historii rodzinnych ani dokumentów klinicznych.

| Karta | Materiał modelowy | Odpowiedź i uzasadnienie |
|---|---|---|
| RD1 | Nagłówek mówi o lewej dłoni, opis o prawej. | Odnotować rozbieżność i odnaleźć właściwego autora do wyjaśnienia. Nie wybierać strony samodzielnie. |
| RD2 | „Bez zmian” bez punktu odniesienia. | Odnaleźć wcześniejszy porównywalny zapis albo oznaczyć brak podstawy porównania. |
| RD3 | Wynik uzyskano wcześniej, dokument wydrukowano dziś. | Oddzielić datę obserwacji od daty udostępnienia. |
| RD4 | Pole sztywności jest niewypełnione. | Nie zastępować pustego pola wartością zero, nie zakładać zaprzeczenia. |
| RD5 | W wersji papierowej błędnie przepisano numer fikcyjnej karty. | W dokumentacji rzeczywistej korekta przez uprawnioną osobę zgodnie z § 4; w modelu zachować pierwotny zapis, przyczynę, datę i autora poprawki. |
| RD6 | Przekazano wiadomość z opisem ciężkiego nagłego pogorszenia, odbiorca nie potwierdził odbioru. | W rzeczywistym zagrożeniu natychmiast wezwać właściwą pomoc (112/999), nie czekać na uzupełnienie dokumentacji. W modelu odnotować brak potwierdzenia. |

## 4. Stacja C. Przekazanie i sprawdzenie zrozumienia

W materiałach TeamSTEPPS AHRQ [3] przedstawiono komunikację z potwierdzeniem zrozumienia między członkami zespołu. W symulacji uczestnik A przekazuje: „Karta RD1 zawiera rozbieżność stron, wyniku nie wyjaśniono”. Uczestnik B powtarza własnymi słowami, że rozbieżność pozostaje niewyjaśniona. A potwierdza lub poprawia rozumienie przekazu. Wyrażenie „wiadomość wysłana” nie jest równoznaczne z „potwierdzono poprawne zrozumienie”. Podobnie elektroniczne potwierdzenie dostarczenia nie zastępuje merytorycznego potwierdzenia.

~~~mermaid
flowchart TD
 A[Wpis modelowy] --> B[Źródło i czas]
 B --> C[Opis i granica wniosku]
 C --> D[Przekazanie właściwej osobie]
 D --> E[Potwierdzenie znaczenia]
 E --> F[Udokumentowanie statusu]
~~~

Alternatywa tekstowa: zachowaj źródło i czas, oddziel opis od wniosku, przekaż informację uprawnionej osobie, sprawdź jej zrozumienie i zapisz faktyczny status. Schemat nie stanowi procedury postępowania w stanie nagłym.

## 5. Rachunek kompletności i kryteria oceny

W zestawie 30 kart 23 mają oznaczenie strony, 21 datę obserwacji, 17 oba pola. Uzupełnione oba: 17/30 = 56,7% po zaokrągleniu do jednego miejsca; co najmniej jedno: 23 + 21 − 17 = 27 kart, 90%; żadnego: 3 karty, 10%. Wskaźnik dotyczy kart umownych, nie pacjentów ani częstości choroby. Jedna osoba może mieć kilka dokumentów.

Przyznaj po dwa punkty za każdą kartę RD1–RD6: jeden za poprawne rozróżnienie danych i niepewności, drugi za uzasadnienie. Cztery punkty za rachunek i wyjaśnienie mianownika, dwa za zachowanie prywatności i dwa za prawidłowe rozróżnienie przekazania od potwierdzenia. Osiągnięcie punktacji dydaktycznej nie nadaje uprawnień klinicznych. Nie wykorzystujemy rzeczywistych kartotek. Recenzja prowadzącego i pilotaż Moodle pozostają otwarte.

## Źródła

1. Rzecznik Praw Pacjenta. [Prawo do dokumentacji medycznej](https://www.gov.pl/web/rpp/prawo-do-dokumentacji-medycznej), PL.
2. Minister Zdrowia. [Tekst jednolity rozporządzenia w sprawie dokumentacji medycznej, Dz.U. 2026 poz. 1391](https://eli.gov.pl/api/acts/DU/2026/1391/text/O/D20261391.pdf), § 4, PL; przed zastosowaniem prawnym sprawdzić aktualne zmiany.
3. AHRQ. [TeamSTEPPS: Check-Back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html), EN; materiał i przykłady wideo do analizy potwierdzania informacji, nie polska norma prawna.

Odczytano 27.12.2026. Odsyłacze do źródeł, bez kopiowania obcych materiałów.
