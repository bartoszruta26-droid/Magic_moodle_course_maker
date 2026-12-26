# 36.1 • Warsztat formujący: maska obserwacji i niejednoznaczność wzoru 📐

**Semestr III, kurs czteroletni.** Samodzielna praktyka związana z wiarygodnością informacji o zjawiskach biofizycznych. Nie jest to instrukcja badania, ustawiania sprzętu, rejestracji sygnałów biologicznych ani interpretacji wyniku osoby. Wszystkie ciągi poniżej są wymyślonymi kartami papierowymi; nie przedstawiają częstotliwości zdrowotnych, parametrów urządzeń, muzyki ani danych rzeczywistych. Wykonanie ćwiczeń nie potwierdza kompetencji klinicznych.

Cel: odróżnić wzór pełny od jego widoku po zastosowaniu maski, rozpoznać dwie różne historie dające taki sam zapis, sprawdzić jak zmiana położenia maski wpływa na widoczność oraz napisać ostrożne zdanie o zakresie wniosku. W tym warsztacie wiarygodność dotyczy wniosku matematycznego o papierowych kartach, nie przydatności żadnej metody medycznej. Przygotuj ołówek, kartkę w kratkę i miejsce na dwa wiersze po osiem pól. Nie potrzeba żadnego instrumentu, aplikacji ani udziału drugiej osoby. Pracuj bez oceny punktowej; zajrzyj do osobnego klucza dopiero po zapisaniu własnego rozumowania.

## 1. Cztery rozróżnienia

Pełny wzór to ciąg o określonej długości, z symbolem w każdej pozycji. Symbol może oznaczać czarny kwadrat albo pusty biały kwadrat; niczego nie mówi o organizmie. Maska jest zbiorem numerów pól, których zawartość została odczytana. Widok zawiera pary numeru i symbolu w tych polach. Raport jest zdaniem o tym widoku, z podaniem granic wniosku. Nie należy utożsamiać raportu z oryginalnym wzorem.

Na przykład maska {1,3,5,7} zasłania co drugie pole. Jeżeli w widoku są cztery czarne kwadraty, białe pola mogły istnieć w zasłoniętych miejscach. Zgodność wszystkich widocznych symboli nie dowodzi identyczności wzorów, a nieobecny symbol w widoku nie jest dowodem nieobecności w pełnym wzorze. Rozróżnienie znaku pustego od zakrytego jest ważne: biały kwadrat jest faktycznie zapisanym znakiem, podczas gdy znak zapytania oznacza brak wiedzy z określonej maski.

W teorii sygnałów istnieje pojęcie aliasingu: odmienne przebiegi mogą mieć identyczne wartości w punktach próbkowania. W naszym uproszczonym, skończonym modelu nie stosujemy kryterium rekonstrukcji przebiegów ciągłych. Nie przenosimy żadnych parametrów z matematyki na urządzenie medyczne. Uczymy się logicznego warunku identyfikowalności: czy wszystkie dopuszczone wzory, które pasują do widoku, dają tę samą odpowiedź na konkretne pytanie.

| Warstwa | Pytanie do papierowej karty | Czego nie wolno dopowiadać |
|---|---|---|
| Wzór | Co zawierają wszystkie ponumerowane pola? | Treści zakrytych pól na podstawie wyglądu wyświetlacza |
| Maska | Które pola zostały ujawnione? | Że powtórzenie kopii powiększyło pokrycie |
| Widok | Jakie symbole naprawdę zapisano? | Że białe pole i pole niewidoczne to jedno |
| Wniosek | Czy określona własność jest wspólna wszystkim kandydatom? | Że rozstrzygnięcie jednego pytania identyfikuje cały wzór |

![Cztery kroki: pełny wzór, maska, dwa zgodne widoki, ograniczony wniosek](36_1_praktyka_maska_i_niejednoznacznosc.svg)

```mermaid
flowchart TD
 A["🔲 Pełny wzór A"] --> C["Maska: pola 1,3,5,7"]
 B["🔳 Pełny wzór B"] --> C
 C --> D["Ten sam widok"]
 D --> E{"Czy własność wspólna?"}
 E -->|Tak| F["Wniosek tylko o tej własności"]
 E -->|Nie| G["Wniosek nierozstrzygnięty"]
```

Alternatywa tekstowa: dwa różne pełne rzędy mogą prowadzić przez tę samą maskę do jednakowego widoku. Własność można potwierdzić, jeśli jest wspólna wszystkim dopuszczalnym rzędom; inaczej pozostaje nierozstrzygnięta.

## 2. Rozwiązany przykład — okno katalogu

Wiersz P ma osiem pól: 1 0 1 0 1 0 1 0. Wiersz Q: 1 1 1 1 1 1 1 1. Jedynka oznacza czarną kartę, zero białą. Maską M są pozycje nieparzyste. Widok obu rzędów to cztery jedynki, lecz pełny P ma cztery jedynki, Q osiem. Pytanie „czy pozycja 3 jest czarna?” rozstrzygamy tak; pytanie „czy wszystkie pola są czarne?” nie jest rozstrzygnięte. Pytanie „czy przynajmniej cztery pola są czarne?” rozstrzygamy tak. Widać, że różne pytania o jeden widok mają różny status, niezależnie od pewności odczytu symboli. Dopiero dodatkowe jawne założenie o pełnym wzorze może ograniczyć zbiór kandydatów; trzeba je nazwać, nie przemycać jako fakt. Zapis roboczy: „Dla pozycji 1,3,5,7 potwierdzono jedynki. Pozostałe pozycje nieudostępnione. Liczba jedynek w całej karcie może wynosić od czterech do ośmiu, przy założeniu niezależności czterech zakrytych pól i dopuszczeniu obu symboli”. To zdanie jest prawdziwe w opisanym modelu; nie przelicza się go na rzeczywisty sygnał.

## 3. Sześć stacji papierowych 🧩

### A. Jeden widok, wiele uzupełnień

Otrzymujesz zapis „1 ? 0 ? 1 ? 0 ?”. Wszystkie osiem pozycji ma być oznaczone zerem albo jedynką, ale nie wiadomo, co jest pod czterema zasłonami. Zapisz dwa skrajnie różne pełne rzędy zgodne z tym widokiem. Następnie zapisz trzeci rząd, który ma dokładnie cztery jedynki, i czwarty, który ma dokładnie pięć. Nie zmieniaj pól odkrytych. Obok każdego rzędu zanotuj liczbę jedynek i liczbę miejsc, w których różni się on od pierwszego. W kolejnym kroku narysuj tabelę z trzema pytaniami: czy pozycja 3 jest biała, czy jedynek jest dokładnie cztery, czy jedynek jest co najmniej dwie. Przy każdym zaznacz „rozstrzygnięte” albo „niewystarczający widok” oraz wskaż konkretny dowód lub kontrprzykład. Uzasadnij górną i dolną granicę liczby jedynek bez powoływania się na średnią z czterech odkrytych pól. Na marginesie napisz, ile różnych uzupełnień jest możliwych, jeśli każdy z czterech nieznanych symboli jest niezależnie wybierany z dwóch wartości. Wyjaśnij różnicę między liczbą możliwych uzupełnień a prawdopodobieństwem któregokolwiek z nich.

### B. Przesunięcie maski a współrzędne

Dwie karty mają wzory A = 0 1 0 1 0 1 0 1 i B = 0 0 0 0 0 0 0 0. Maska M1 to {1,3,5,7}, a M2 to {2,4,6,8}. Wypełnij cztery wiersze tabeli: karta, maska, widoczne pary numer-symbol, czy można odróżnić oba wzory. Uwzględnij fakt, że w tym zadaniu dopuszczamy tylko A i B, co nie wynika z samych odczytów, lecz jest jawnie ustalonym warunkiem. Następnie porównaj widok A/M1 z B/M2. Czy jednakowe cztery zera są tym samym widokiem, jeśli numery pól zachowujemy? Wyobraź sobie teraz kopię, w której ktoś usunął oryginalne numery i ponumerował wyniki od 1 do 4. Napisz, jaką informację usunął i dlaczego kopia nie potwierdza zgodności pełnych wzorów. Przygotuj krótką etykietę archiwalną dla każdej z czterech kombinacji, z identyfikatorem źródła i numerami pozycji. Nie opisuj sposobu pozyskania rzeczywistego sygnału.

### C. Kopie, suma zbiorów i pokrycie

Dla papierowej karty K przewidziano maseczki: A={1,2,3,4}, B={3,4,5,6}, C={1,2,3,4}, D={7,8}. Widoki A i C są kopiami tego samego zapisu, B i D mają inne pozycje. Narysuj osiem kolumn, a pod nimi cztery wiersze, zaznaczając zakres każdej maski. Policz wszystkie pokazania pól z uwzględnieniem kopii, liczbę różnych ujawnionych pozycji po A+B, po A+B+C, po A+B+C+D. Zwróć uwagę, że na podstawie liczby ekranów lub wydruków nie da się ustalić pokrycia. Ułóż dwa raporty: pierwszy dla biblioteki mającej tylko A i B, drugi po dodaniu D. W obu wymień pozycje zakryte i określ, czy pytanie o pełny wzór da się rozstrzygnąć, jeżeli widoki są zgodne i odnoszą się do dokładnie tej samej wersji K. Wymień też jeden warunek, którego rysunek maski sam nie dowodzi.

### D. Rozbieżność a różne wersje

Papierowa karta R ma widok X: pozycje 1=0, 3=1, 5=0, 7=1; karta o tym samym identyfikatorze, widok Y pokazuje 3=0, 5=0, 7=1. Pierwszy zapis ma wersję v1, drugi oznaczono v2. Porównaj tylko wspólne pozycje zamiast traktować wszystkie brakujące pola jako zera. Sporządź listę zgodności i rozbieżności z numerami. Napisz dwie możliwe historie zgodne z dokumentami: jedna uwzględnia rzeczywistą zmianę wzoru między wersjami, druga błędną transkrypcję. Nie decyduj, która jest prawdziwa na podstawie samego widoku. Ułóż trzy pytania do archiwisty o pochodzenie, czas wersji i zasady odczytu. W osobnej kolumnie zaproponuj, co należałoby zachować w notatce zamiast automatycznie zastępować 1 przez 0. Wyjaśnij, dlaczego kompletność wspólnej części nie jest równoznaczna z potwierdzeniem historii powstania dokumentów.

### E. Ograniczony zbiór kandydatów

Katalog wzorów pokazuje trzy dopuszczalne szablony: U = 1 0 1 0 1 0 1 0; V = 1 1 1 1 1 1 1 1; W = 1 0 1 0 0 1 0 1. Otrzymujesz widok po masce {1,3,5}: wszystkie trzy pola są czarne. Wykreśl niezgodne szablony i zapisz te pozostałe. Odpowiedz, które własności są wspólne pozostałym wzorom: znak w pozycji 7, znak w pozycji 8, obecność białego pola, minimum liczby jedynek. Następnie dodaj odczyt pozycji 2 = 0 i powtórz eliminację. Przedstaw różnicę pomiędzy stwierdzeniem „szablon U jest jedyny w tym katalogu pasujący do odczytu” a „U jest jedynym możliwym wzorem bez względu na przyjęte założenia”. Na koniec skonstruuj czwarty wzór spoza katalogu, który pasuje do rozszerzonego odczytu, lecz różni się od U. Wyraźnie zaznacz, że katalog jest wymyślonym założeniem matematycznym, nie klasyfikacją stanów zdrowia.

### F. Informacja końcowa dla czytelnika

Zredaguj krótką kartę katalogową fikcyjnego zbioru S. Widok ma pola 1=1, 2=0, 4=1, 8=0, a opis dostawcy mówi „pełna seria wykazuje naprzemienność”. Wersja pliku to v3, nie udostępniono listy dopuszczalnych szablonów ani pól 3,5,6,7. Najpierw przepisz ustalenia bez dopowiadania. Potem sprawdź, czy zgłoszony wzór naprzemienny rozpoczynający się jedynką pasuje do wszystkich czterech odczytów. Wskaż konkretną pozycję obalającą to twierdzenie. Odróżnij zaprzeczenie twierdzeniu o naprzemienności od potwierdzenia innego pełnego wzoru. Napisz swoją końcową notatkę w czterech częściach: źródło, pokrycie, wniosek, nierozstrzygnięcie. Poproś innego czytelnika (lub samodzielnie odłóż zadanie na chwilę) o wskazanie miejsca, w którym zdanie mogłoby sugerować większy zakres niż dostępne dane. Popraw je, zachowując obie wersje w ćwiczeniu.

## 4. Multimedia i lektura

Poniższe odnośniki są źródłami teorii matematycznej, nie zaleceniami klinicznymi. Zweryfikowano publiczne opisy i metadane 26.12.2026; nie potwierdzono pełnego odtworzenia ani praw do ponownego rozpowszechniania. Nie pobierano filmów ani muzyki.

- MIT OpenCourseWare, Alan V. Oppenheim, Harold Edgerton, [Lecture 16: Sampling](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/), kurs 2011, USA, angielski. Porównaj pojęcie identycznych próbek z naszym skończonym widokiem; nie kopiuj demonstracji technicznych.
- Universitat Politècnica de València, [Sampling: Nyquist Sampling Frequency](https://www.youtube.com/watch?v=eNZv07rkdIU), 2013 według metadanych, Hiszpania, angielski. Zwróć uwagę na rolę jawnych założeń o klasie przebiegów. Licencja filmu niepotwierdzona.
- ECSE-4530, [DSP Lecture 13: The Sampling Theorem](https://www.youtube.com/watch?v=_Z7ErH7UTMs), 2014 według metadanych, angielski, region kanału niepotwierdzony. W opisie wyodrębniono część o aliasingu; link wyłącznie do obejrzenia u autora.
- Lektura źródłowa [MIT 2.161 Sampling and DFT](https://ocw.mit.edu/courses/2-161-signal-processing-continuous-and-discrete-fall-2008/80ec6fb9bd027f30adcdc16577e8ab16_samplingdft.pdf), 2008, USA, EN. Tekst omawia założenia jednoznacznej rekonstrukcji. W warsztacie celowo nie stosujemy ich do kliniki.

🎞️ [Interaktywny H5P](../h5p/36_1_praktyka_maska_i_niejednoznacznosc.h5p) — cztery hotspoty, cztery fazy, własna animacja i trzy pytania z feedbackiem. Wersja tekstowa jest w przykładzie, tabeli, diagramie oraz kluczu. Pakiet repozytorium sprawdzony statycznie; nie potwierdzono importu, renderu ani obsługi klawiaturą w Moodle. Ucz się bez konieczności uruchamiania animacji.