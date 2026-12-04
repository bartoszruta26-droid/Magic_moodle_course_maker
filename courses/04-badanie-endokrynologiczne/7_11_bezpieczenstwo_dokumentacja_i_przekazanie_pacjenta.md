# 7.11. Bezpieczeństwo, dokumentacja i przekazanie pacjenta

> Wersja robocza do niezależnej recenzji klinicznej. Przykłady uczą przekazu i odpowiedzialności za otwarte zadanie, nie wyznaczają progów klinicznych ani schematów leczenia.

## 7.11.1. Cele i moment przekazania

Uczestnik odróżnia czas zdarzenia od czasu odczytu, rozpoznaje status wyniku i nazywa odbiorcę, który rzeczywiście przyjął odpowiedzialność za następny krok. Nie utożsamia wpisu w systemie z uzyskaniem odpowiedzi. Jeśli stan pacjenta wskazuje na nagłe zagrożenie, uruchomienie pomocy zgodnie z miejscowym trybem ma pierwszeństwo przed kompletowaniem historii; poza placówką w Polsce pogotowie można wezwać pod 999 lub 112 [1].

## 7.11.2. Karta wyników z więcej niż jedną godziną

| Pole | Co przekazać | Błąd, którego unikać |
|---|---|---|
| Zdarzenie | Początek objawu, jeśli ustalony; w przeciwnym razie godzinę zauważenia i źródło relacji. | Przybliżonej godziny nie nazywaj pewnym początkiem. |
| Pobranie | Czas pobrania i istotny kontekst zapisany w źródle, np. po jakim zdarzeniu albo przed jaką czynnością. | Nie zastępuj czasu pobrania godziną wydruku. |
| Status | Oczekujący, wstępny, ostateczny lub skorygowany, tylko jeśli źródło potwierdza status. | Nie zamieniaj wyniku oczekującego w prawidłowy. |
| Odczyt | Nazwę oznaczenia, jednostkę, metodę lub źródło, jeśli istotne i dostępne; zakresy przytaczaj z raportu, nie z pamięci. | Nie porównuj samych liczb z różnych raportów bez sprawdzenia jednostki i warunków. |
| Przekaz | Czas wysłania i potwierdzenia, odbiorcę, uzgodniony krok oraz co zrobić, gdy nikt nie potwierdzi. | Nie zastępuj odbiorcy listą adresatów ani domniemaniem przejęcia. |

Do zgłoszenia używaj tylko zatwierdzonego kanału i zakresu danych potrzebnych odbiorcy. Fikcyjne ćwiczenia nie wymagają prawdziwych identyfikatorów. Karta z kursu nie zastępuje wymogów dotyczących dokumentacji medycznej ani sposobu wprowadzania sprostowań w systemie placówki.

## 7.11.3. Wynik oczekujący w chwili zmiany zespołu

Stosuj małą listę otwartych pozycji: **czego oczekujemy**, **kto sprawdzi**, **kiedy według procedury lub uzgodnienia** i **jaka jest droga eskalacji przy braku potwierdzenia**. Jeśli zmiana stanu jest już znana, przekaz zaczyna się od niej, a nie od kolejki badań. Lista jest pomocą w rozmowie z odbiorcą: jeśli osoba nie może przejąć pozycji, potrzebny jest inny uzgodniony odbiorca według zasad miejsca. Brak przypisania to osobna informacja, nie powód do wpisania dowolnego nazwiska.

Przegląd AHRQ dotyczący przejść między oddziałem a opieką ambulatoryjną opisuje wyniki oczekujące w chwili wypisu jako problem bezpieczeństwa [2]. Przenosimy do ćwiczenia potrzebę wskazania odpowiedzialności, ale nie zagraniczne warunki organizacyjne, czasy reakcji ani wymagania prawne. Właściwe terminy i funkcje określa miejscowa procedura oraz okoliczności pacjenta.

## 7.11.4. Odczyt, decyzja i działanie to trzy różne ślady

Powtórzenie zwrotne według TeamSTEPPS polega na tym, że odbiorca odtwarza najważniejszą informację, a nadawca potwierdza albo koryguje odczyt [3]. W ćwiczeniu sprawdza się nazwę oznaczenia, status raportu i zamierzony następny krok. Powtórzenie jednostki przez odbiorcę nie dowodzi wykonania działania; podobnie potwierdzenie odbioru nie jest interpretacją wyniku. Sprostowanie powiąż z poprzednią wersją w sposób widoczny dla osób, do których trafiła, z użyciem procedury placówki. Nie usuwaj śladu w karcie ćwiczeniowej.

```mermaid
flowchart TD
    A["Wynik dostępny lub nadal oczekiwany"] --> B["Zapisz status, czas i źródło"]
    B --> C["Przekaż wskazanemu odbiorcy"]
    C --> D{"Czy odbiór i następny krok potwierdzono?"}
    D -->|Nie| E["Zastosuj uzgodnioną ścieżkę eskalacji"]
    D -->|Tak| F["Oddziel potwierdzenie odbioru od wykonania"]
    E --> C
    F --> G["Zapisz rzeczywiste działanie lub pozostaw zadanie otwarte"]
```

Alternatywa tekstowa: zapisz stan wyniku i jego źródło, przekaż informację odbiorcy, poproś o potwierdzenie i uzgodnij następny krok. Przy braku potwierdzenia zastosuj miejscową eskalację. Nie zamykaj zadania na podstawie samego odbioru.

## 7.11.5. Warsztat: ustal, co jeszcze jest otwarte

| Scena fikcyjna | Właściwy zapis w ćwiczeniu |
|---|---|
| A. Wysłano prośbę do zespołu o sprawdzenie oczekiwanego raportu. Nie ma odpowiedzi. | Wysłano, brak potwierdzenia przejęcia; potrzebna miejscowa ścieżka przy braku odpowiedzi. |
| B. W raporcie skorygowano jednostkę oznaczenia, a oddział zna tylko pierwszą wersję. | Zapisz wersję i czas korekty; wskaż ponowny przekaz do właściwego odbiorcy oraz potwierdzenie. |
| C. Dwa dokumenty podają tę samą liczbę, lecz pomiar miał miejsce o innych porach. | Odtwórz pochodzenie i kontekst obu wyników; nie opisuj bez sprawdzenia jako kontynuacji tego samego pomiaru. |
| D. Odbiorca prawidłowo powtórzył treść, lecz nie potwierdził przyjęcia dalszej oceny. | Potwierdzono poprawne zrozumienie, nie przejęcie zadania; uzgodnij odpowiedzialność. |

[Karta ćwiczeń CSV](materialy/7_11_karta_otwartych_wynikow.csv). W parach zaproponuj pierwsze zdanie przekazu, określ jedną niewiadomą i zapisz, na jakiej podstawie zadanie pozostaje otwarte albo jest zamykane. Warunek zaliczenia: czas, źródło i następny krok są odtwarzalne, a zapis nie obiecuje wykonania, którego nie potwierdzono.

## Bibliografia

1. Ministerstwo Zdrowia. System Państwowe Ratownictwo Medyczne [Internet; cyt. 4 gru 2026]. [Zasady wezwania pomocy w Polsce](https://www.gov.pl/web/zdrowie/system-panstwowe-ratownictwo-medyczne).
2. Agency for Healthcare Research and Quality. Inpatient-to-Outpatient Transitions [Internet; cyt. 4 gru 2026]. [Przegląd bezpieczeństwa przekazu](https://www.ahrq.gov/diagnostic-safety/resources/issue-briefs/dxsafety-care-transitions5.html).
3. Agency for Healthcare Research and Quality. TeamSTEPPS: Check-Back (or Repeat-Back) [Internet; cyt. 4 gru 2026]. [Instrukcja metody](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html).
