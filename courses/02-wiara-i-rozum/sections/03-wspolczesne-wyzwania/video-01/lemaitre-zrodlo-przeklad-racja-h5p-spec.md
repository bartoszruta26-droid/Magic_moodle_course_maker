# NIEOPERACYJNA SPECYFIKACJA H5P — źródło, przekład, uzasadnienie

**Status:** projekt interaktywnej prezentacji; nie jest plikiem .h5p, ani automatycznie działającym H5P. Nie potwierdzono lokalnego zgodnego wzorca rich Hotspots/Column/Slide, istniejące pakiety w sekcji 03 są typu QuestionSet. Nie instalowano bibliotek, nie generowano niezweryfikowanej animacji. Autorski [SVG](lemaitre-zrodlo-przeklad-racja.svg) jest rzeczywistym statycznym zasobem. [Instrukcja i rozwiązania](instructions.md#63-cztery-ćwiczenia-praktyczne) stanowią tekstowy odpowiednik. Wykonanie wymaga zgodnego typu H5P i odrębnej walidacji przed importem.

## Koncepcja i fazy

| Ekran / faza ujawnienia | Zawartość | Działanie ucznia | Feedback |
|---|---|---|---|
| 1 — archiwum | 1964 emisja; 2022 odnalezienie; 2023 udostępnienie i opracowanie. | Przyporządkuj każdej dacie rodzaj momentu. | Poprawnie: odkrycie dokumentu ≠ powstanie modelu. Błędne: zamiana emisji i udostępnienia. |
| 2 — transkrypcja i przekład | Trzy fikcyjne zdania: możliwość, zgodność, niewystarczający dowód. | Wybierz parafrazę, która zachowuje stopień pewności. | Poprawnie: możliwość nie jest koniecznością. Błędne: wzmocnienie tezy lub pominięcie zakresu. |
| 3 — rodzaj argumentu | VRT, transkrypcja, źródło naukowe NASA, dokument watykański. | Dopasuj źródło do typu pytania: archiwalne, językowe, fizyczne, teologiczne. | Poprawnie: adekwatność źródła zależy od twierdzenia. Błędne: autorytet teologiczny nie zastępuje testu empirycznego. |
| 4 — korekta | Brak pierwszego pytania; późniejsze powtórzenie; odrębny wniosek. | Zredaguj krótkie podsumowanie i wybierz, czego nie wolno twierdzić. | Poprawnie: zachować niepewność i granicę. Błędne: wymyślić pytanie, utożsamić kopię z nowym źródłem lub doktrynę z dowodem fizycznym. |

W proponowanej realizacji każdy ekran odkrywa jedną warstwę mapy, aż widoczne są wszystkie cztery. Nie stosować automatycznego przewijania ani migotania. Wybór kart może być obsługiwany kolejno przez klawiaturę, lecz trzeba to rzeczywiście sprawdzić w przyszłym wdrożeniu. Nie wymagamy drag-and-drop: każda czynność ma odpowiednik w postaci listy tekstowej i pytania z wyborem. Stan skupienia, przyciski dalej/wstecz, wyraźny numer kroku i wersja statyczna pozwalają powrócić bez utraty treści. Nie wykorzystujemy filmu ani jego dźwięku — tylko opis źródła i oryginalną infografikę.

## Tekstowy odpowiednik 

1. 1964 = emisja; 2022 = odnalezienie; 2023 = współczesna publikacja i opracowanie. To nie data powstania teorii.
2. Możliwość nie jest koniecznością, zgodność nie jest wyłącznością, konkretny niewystarczający dowód nie oznacza ogólnej nierozstrzygalności.
3. Archiwum opisuje pochodzenie nagrania; transkrypcja przytacza treść; naukowe instytucje opisują aktualne pytania fizyczne; dokument kościelny przedstawia stanowisko w swoim zakresie.
4. Nie znamy niezarejestrowanego pytania, więc nie przypisujemy dziennikarzowi fikcyjnych słów. Komentarze mogą czerpać z jednego źródła. Nie utożsamiamy tezy metafizycznej z modelem fizycznym.

Kryterium samokontroli: uczestnik uzasadnia każdy wybór, a nie deklaruje wiary. Wynik nie zmienia ocen kursu. Przed ewentualnym wdrożeniem należałoby potwierdzić dostępne wersje bibliotek i typ prezentacji, zweryfikować manifest, dane, grafiki oraz rzeczywiste funkcje na osobnym środowisku testowym; nie przeprowadzono tych czynności. To projekt, nie animacja działająca w Moodle.