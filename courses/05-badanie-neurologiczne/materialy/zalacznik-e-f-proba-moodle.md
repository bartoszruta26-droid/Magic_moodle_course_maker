# Próba techniczna Moodle: załączniki E i F

**Stan:** kontrola lokalna wykonana 4 grudnia 2026 r.; import do Moodle i recenzja kliniczna otwarte. Zakres to dwie stacje i ich omówienie (E) oraz dwa zestawy samokontroli (E, F), nie odtworzenie całego kursu.

## 1. Co przeszło kontrolę lokalną

| Plik lub obszar | Kryterium | Wynik |
|---|---|---|
| [Próba przekazu w HTML](zalacznik-e-proba-przekazu.html) | Dokument PL, tabela z opisem, 3 nagłówkami kolumn i 2 nagłówkami wierszy. Brak skryptów, ramek i formularzy. | Zgodne w parserze HTML; odnośnik z Załącznika E istnieje również po konwersji Markdown przez Pandoc. |
| [Bramka pilności](../grafiki/zalacznik-e-bramka-osce.svg) | Istniejący plik wskazany ścieżką względną; alternatywa w treści HTML wystarcza do ćwiczenia bez obrazu. | Ścieżka sprawdzona, odrębny SVG wyrenderowany w Inkscape. Nie jest to dowód, że osadzona grafika działa w Moodle. |
| [GIFT E](../question-bank/zalacznik_e.gift) i [GIFT F](../question-bank/zalacznik_f.gift) | Niemodyfikowane źródła z commitu `c6971bbaaaf8fecc5f694dc27798cb24379f424a`; 8 pytań na plik i po 3 odpowiedzi. | Oba wygenerowane XML dały identyczne identyfikatory, treści pytań i odpowiedzi, klucze 100/0/0 oraz komplet 48 komunikatów zwrotnych zgodnych z parserem GIFT. |
| [Bank kursu](../question-bank/) | CLI waliduje wszystkie pliki GIFT łącznie. | Poprawny: 188 pytań wielokrotnego wyboru przy sprawdzonym stanie banku. |

Raport techniczny nie potwierdza zgodności merytorycznej pytań ani zachowania renderowania w przeglądarce Moodle. Nie utworzono kursu ani kategorii na serwerze. Lokalna próba uruchomienia Chromium nie wystartowała (brak pliku wykonywalnego Chromium na hoście); nie wykonano pomiaru układu responsywnego ani testu czytnika.

## 2. Powtórzenie bez dostępu do serwera

Z katalogu głównego repozytorium, z działającą instalacją pakietu projektu:

```bash
base=courses/05-badanie-neurologiczne
dest="$(mktemp -d)"
python -m magic_moodle bank-validate "$base/question-bank"
python -m magic_moodle gift-to-xml "$base/question-bank/zalacznik_e.gift" "$dest/e.xml"
python -m magic_moodle gift-to-xml "$base/question-bank/zalacznik_f.gift" "$dest/f.xml"
```

XML są plikami pochodnymi do próby, nie drugą kopią źródła banku. Wariant domyślny XML ma kategorię techniczną; **nie wgrywaj obu formatów do tej samej kategorii**. [Dokumentacja Moodle: import pytań](https://docs.moodle.org/503/en/Importing_questions) opisuje oba formaty. Dostosuj opcje do wersji instancji, ponieważ przebieg i nazwy ekranów mogą się różnić.

## 3. Kryterium akceptacji w autoryzowanym kursie próbnym

1. **Rozdziel materiały według roli.** Osobie zdającej pokaż najpierw tylko V0 lub S0. HTML z przykładami błędnego przekazu udostępnij na omówieniu, nie w widoku ocenianej stacji; klucz i reszta warunków ujawnienia pozostają przy materiale dla prowadzącego.
2. **Sprawdź widok uczestnika.** Przenieś treść z wnętrza `main` do kontrolowanego edytora. Jeżeli moduł ma już tytuł strony, nie dubluj nagłówka pierwszego poziomu. Ścieżka względna do SVG działa w drzewie repozytorium, nie automatycznie w Moodle. Wstaw ponownie grafikę mechanizmem plików instancji, jeśli dopuszcza SVG; w przeciwnym razie użyj zatwierdzonego formatu lub pozostaw samą pełną alternatywę tekstową. Zapisz, otwórz ponownie jako uczestnik i sprawdź podpis tabeli, poprawne przypisanie nagłówków, polskie znaki i czytelność na telefonie.
3. **Zrób jeden import na kategorię.** W odrębnych pustych kategoriach testowych zaimportuj po jednym pliku źródłowym GIFT dla E i F. Zanotuj: przyrost 8/8 w każdej, liczba odrzuconych 0, widoczne stabilne identyfikatory. Jeśli porównujesz XML, użyj innych pustych kategorii i osobno sprawdź ustawienia kategorii z pliku. Zastąpienie kategorii nie jest częścią próby.
4. **Sprawdź działanie oceny, a nie sam licznik.** W podglądzie po jednym pytaniu z E i F wybierz odpowiedź poprawną i niepoprawną, w osobnych próbach. Porównaj wynik i właściwy komunikat dla wybranej odpowiedzi. Sprawdź, czy kolejność odpowiedzi nie zdradza klucza: zapis źródłowy obsadza pierwszą pozycję kluczem; w lokalnym XML jest ustawione tasowanie, ale widoku Moodle jeszcze nie sprawdzono.
5. **Przetestuj jedną ścieżkę pośrednią V lub S.** Zakończ próbę raz z odczytem zamykającym pętlę i raz bez wydania właściwej karty. Prowadzący powinien w drugiej sytuacji móc zapisać „brak okazji”, nie „nie wykonał”. Do protokołu wpisz wersję Moodle, rolę, identyfikatory pytań, liczbę importowanych, przyjęty wariant grafiki, wynik sprawdzenia na telefonie oraz osobę zatwierdzającą. Nie umieszczaj danych uczestników ani pacjentów w repozytorium.

Ten kurs ma płaskie drzewo plików. Nie ma w nim `course.yaml` ani katalogu `sections/` właściwego dla dokumentowanej ścieżki pełnego eksportu repozytorium. Próba fragmentu i banku nie tworzy archiwum MBZ i nie daje podstaw do automatycznej publikacji.
