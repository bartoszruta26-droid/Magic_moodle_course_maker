# H5P – Prawda i Natura: praktyczna synteza

Interaktywne utrwalenie po sekcji 03: [materiał źródłowy](../page-01-synteza-i-pytania-egzystencjalne.md). Dziesięć pytań jednokrotnego wyboru, trzy odpowiedzi w każdym, informacja zwrotna dla wszystkich 30 odpowiedzi. Proponowany próg samokontroli 60% (6/10), nie zmienia formalnej oceny kursu. Pytania oceniają rozumowanie w fikcyjnych sytuacjach, nie prywatne przekonania. W razie potrzeby prowadzący zapewnia równoważne ćwiczenie tekstowe bez ujawniania danych osobistych.

## Plik i import testowy

- [content.h5p](content.h5p) – pakiet content-only, 4372 B, SHA-256 `4ab9c4d430abe26a0faf7d20c665ba3d82887bfc3be2f4bf666c6ccd55f3e005`.
- Wtyczka Interactify Beta utworzyła quiz i kartę odtwarzacza. Pobranie jej archiwum przez środowisko automatyzacji zwróciło HTTP 403. Niniejszy pakiet treści przygotowano z faktycznej listy pytań i odpowiedzi oraz komentarzy wykorzystując zweryfikowany wcześniej schemat H5P.QuestionSet z tego repozytorium. Nie jest to identyczny plik eksportu wtyczki.
- Pakiet zawiera `h5p.json` i `content/content.json`, bez dystrybucji cudzych bibliotek. W Moodle wymagane są zgodne, zainstalowane biblioteki: QuestionSet 1.21, MultiChoice 1.16 i zależności wykazane w h5p.json. Jeśli środowisko nie ma bibliotek, administrator uzupełnia je z oficjalnego źródła zgodnie z własnymi zasadami.
- Lokalnie sprawdzono ZIP CRC, JSON, unikatowe identyfikatory, 10 pytań i 30 odpowiedzi z komentarzami, dokładnie jedną prawidłową opcję na pytanie oraz próg 60%. Nie przeprowadzono testu odtwarzacza ani importu na serwer Moodle. Przed publikacją sprawdź działanie klawiaturą, odczyt komunikatów i naliczanie punktów; nie zmieniaj wag ocen bez uzgodnienia.

## Interaktywna mapa syntezy — drugi, uzupełniający zasób

[Mapa prawdy, dobra, godności i odpowiedzialności](mapa_syntezy_dobro_wspolne.h5p) jest odrębnym pakietem (639436 B, identyfikator blob Git `f8452346fb2fb5d57e044c51224d2b16775321c5`). Nie zastępuje dziesięciopytaniowego quizu i nie dodaje automatycznie jego punktów do oceny. Zawiera cztery klikalne punkty, samodzielny wybór czterech etapów na planszach, autorski GIF 4 klatki/3,2 s bez zapętlenia oraz trzy pytania decyzyjne z objaśnieniami. Materiał zawiera tekstową alternatywę i nie wymaga oglądania animacji do rozwiązania zadań. Przed wykorzystaniem w rzeczywistych zajęciach należy sprawdzić, czy odtwarzacz zachowuje te właściwości.

### Przebieg dla uczestnika

1. Wybierz dowolne pole z mapy i przeczytaj jego opis; następnie wróć do pozostałych.
2. Przejdź do kart etapów i porównaj fakty, dobro, wybrany środek oraz korektę. Zwróć uwagę, że nie zawsze rozpoznajemy wszystkie dane w pierwszym kroku.
3. Rozwiąż trzy decyzje i przeczytaj uzasadnienia. Odpowiedź nie jest oceną osobistego sumienia.
4. Zapisz przykładową korektę fikcyjnego komunikatu, podając rację, nie cudze dane. Nie musisz ujawniać osobistych przekonań.
5. Możesz osobno przejść do quizu dziesięciopytaniowego jako dalszej samokontroli.

### Równoważne ścieżki bez animacji

| Pole | Zadanie tekstowe |
|---|---|
| Co wiemy? | Oddziel fakt od domysłu w zdaniu o modelowym raporcie. |
| Jakie dobro chronimy? | Wyjaśnij pobudkę pomocy bez określania wartości osób. |
| Czy środek szanuje osobę? | Zaproponuj informację bez publikowania zbędnych danych. |
| Jak sprawdzimy i poprawimy? | Zaproponuj sposób sprostowania błędnego komunikatu. |

Klucz trzech decyzji z mapy: wyjaśnić kryterium bez ujawniania danych; usunąć nieuzasadniony warunek publicznej pochwały za pomoc; poprawić błędną liczbę i oznaczyć korektę. Wariant tekstowy powinien umożliwiać uzyskanie tej samej informacji zwrotnej, nie stanowi jednak automatycznie skonfigurowanej aktywności Moodle.

## Pracownia jakości — przyszły pilotaż, nie wykonany test

[Dokumentacja Moodle 5.3 dotycząca banku treści](https://docs.moodle.org/503/en/contenbank) i [opis aktywności H5P](https://docs.moodle.org/501/en/H5P_activity) rozróżniają zasób w banku od konkretnej aktywności w kursie. Nie zakładamy, że instancja używana przez prowadzącego ma te same wersje bibliotek i konfigurację. W oddzielnym środowisku testowym, jeśli zostanie udostępnione, zapisz następujące wyniki.

| Próba | Kryterium akceptacji |
|---|---|
| T1: pakiety i biblioteki | Osobno otwierają się oba zasoby; brak błędu manifestu. |
| T2: klawiatura | Cztery pola dają się otworzyć i zamknąć; fokus jest widoczny. |
| T3: mały ekran | Przy szerokości 320 CSS px instrukcja i odpowiedzi nie są ucięte. |
| T4: ruch | GIF kończy się po jednym przebiegu, nie miga; tekstowa ścieżka pozostaje dostępna. |
| T5: informacja zwrotna | Każdy z trzech wyborów zwraca odpowiednie objaśnienie; wyniki quizu pierwotnego pozostają osobne. |
| T6: ponowienie | Sprawdzić nową próbę i odczyt informacji w roli fikcyjnego uczestnika. |

Wskazówki źródłowe: W3C [Keyboard](https://www.w3.org/WAI/WCAG21/Understanding/keyboard.html), [Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow) i [Pause, Stop, Hide](https://www.w3.org/WAI/WCAG20/Understanding/pause-stop-hide.html). Język EN. Odsyłacze zweryfikowano 27.12.2026. Krótki GIF bez zapętlenia nie jest sam w sobie dowodem zgodności z wymaganiami dostępności. Weryfikacja struktury archiwum mapy, plików i trzech kluczy została wykonana na pliku odczytanym z GitHub; wszystkie powyższe próby odtwarzacza pozostają PENDING. Nie modyfikowano oryginalnego quizu, ustawień ocen ani środowiska Moodle.
