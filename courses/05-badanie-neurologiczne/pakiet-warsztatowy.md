# Pakiet warsztatowy: pliki według roli

[Pełna nawigacja](nawigacja.md) · [Trzy ścieżki powtórki](sciezki-powtorki.md)

Ta strona pomaga wybrać pliki do pracy z modułem 16. Nie jest listą czynności na prawdziwym pacjencie, formularzem dokumentacji klinicznej ani potwierdzeniem, że pakiet przeszedł recenzję lub import. Rekomendowany podział poniżej dotyczy **sposobu udostępnienia na zajęciach**. Sam link w repozytorium nie ogranicza dostępu do pliku. Zawsze sprawdź, do kogo i na jakim etapie ma trafić materiał.

## 1. Uczestnik

| Kiedy | Plik | Do czego służy |
|---|---|---|
| Przed sceną | [16.2. Przygotowanie do badania](16_2_przygotowanie_do_badania.md) | Powtórzenie warunków pracy na symulacji. |
| W symulacji | [Karta ćwiczeń w wersji HTML do druku](materialy/zalacznik_a_karta_do_druku.html) | Zapis fikcyjnych danych. [Załącznik A w Markdown](zalacznik_a_karta_badania_neurologicznego.md) zawiera wersję tekstową i objaśnienia. Do samodzielnego testu wybierz pustą kartę, nie przykładowe dane z objaśnieniami. |
| Po scenie | [Próba przekazu po stacji](materialy/zalacznik-e-proba-przekazu.html) | Osobny fragment dla stacji V albo S. [Załącznik E](zalacznik_e_przypadki_kliniczne_i_scenariusze_osce.md) jest źródłem scen; nie przekazuje się go w całości przed ocenianą próbą, bo zawiera uwagi i omówienia. |
| Po informacji zwrotnej | [Karta porównania dwóch prób](materialy/16_13_karta_dwoch_prob.md) | Oddziela zmianę zachowania uczestnika od zmiany instrukcji, karty lub wskazówki. Można ją wykonać w zwykłym edytorze tekstu, bez arkusza. |
| Przy powtórce | [Załącznik F: słownik](zalacznik_f_slownik_terminologii_neurologicznej.md) | Powtórzenie terminów; ich znajomość nie zastępuje udokumentowanej obserwacji. |

**Przed wysłaniem pakietu uczestnikowi:** najpierw otwórz wybrany plik jako odbiorca i obejrzyj pierwszą oraz ostatnią stronę, listę plików do pobrania i widoczne odnośniki. Do stacji ocenianej udostępniaj tylko uzgodnioną instrukcję uczestnika i puste pola. Nie przekazuj razem z nią klucza, kryteriów ukrytych w przypisach, karty obserwatora ani rozwiązań znajdujących się w tym samym pliku.

## 2. Prowadzący i obserwator

| Zadanie | Materiały robocze | Sprawdź przed użyciem |
|---|---|---|
| Uzgodnij przebieg pełnej symulacji | [16.12](16_12_symulacja_pelnego_badania_neurologicznego.md), [CSV scenariuszy](materialy/16_12_karta_stacji.csv) | W którym momencie prowadzący podaje dane i które sygnały są krytyczne. |
| Zaplanuj odczyt kart oraz obserwację V lub S | [Załącznik E](zalacznik_e_przypadki_kliniczne_i_scenariusze_osce.md), [arkusz obserwacji E](materialy/zalacznik-e-obserwacja.csv) | Czy każda karta niezbędna do oceny rzeczywiście została odczytana. Brak danych nie jest automatycznie nieudanym zachowaniem. |
| Uzgodnij ocenę rozbieżnych prób | [16.13](16_13_ocena_kompetencji_i_podsumowanie_warsztatow.md), [CSV kalibracji](materialy/16_13_kalibracja_oceniajacych.csv), [macierz zgodności](materialy/16_13_macierz_zgodnosci.html) | Czy para ocenia to samo kryterium w tej samej scenie, a nie dwie różne wersje zadania. |
| Zaplanuj niezależną recenzję kliniczną | [Karta i siedem kontroli](materialy/16_karta_recenzji_klinicznej.md) | Czy uwagi są powiązane z konkretnym wydaniem, źródłem i warunkiem powtórki. Sama karta nie jest akceptacją. |
| Sprawdź eksport i sposób udostępniania | [Protokół próbnego importu E i F](materialy/zalacznik-e-f-proba-moodle.md) | Czy wynik lokalnego przetwarzania odpowiada temu, co widzi użytkownik próbnej instancji Moodle. Lokalny test nie potwierdza uprawnień użytkownika ani układu strony w Moodle. |

### Pliki GIFT: osobna ścieżka dla prowadzącego

Repozytorium i pliki źródłowe nie kontrolują dostępu; banki nie nadają się jako poufny zestaw egzaminacyjny. W lokalnym teście konwerter kopiował bezpośrednio podlinkowane GIFT z treści lekcji jako zwykłe pliki, nie jako pytania lub quizy. Plik GIFT zawiera klucz odpowiedzi. Dlatego linków do GIFT nie umieszczamy w treści lekcji ani w spisie, z którego powstaje opis kursu. Są tutaj do pracy redakcyjnej:

- [Zestaw 16.05](question-bank/16_05.gift)
- [Zestaw 16.06](question-bank/16_06.gift)
- [Zestaw 16.07](question-bank/16_07.gift)
- [Zestaw 16.08](question-bank/16_08.gift)
- [Zestaw 16.09](question-bank/16_09.gift)
- [Zestaw 16.10](question-bank/16_10.gift)
- [Zestaw 16.11](question-bank/16_11.gift)
- [Zestaw 16.12](question-bank/16_12.gift)
- [Zestaw 16.13](question-bank/16_13.gift)
- [Zestaw zalacznik.a](question-bank/zalacznik_a.gift)
- [Zestaw zalacznik.b](question-bank/zalacznik_b.gift)
- [Zestaw zalacznik.c](question-bank/zalacznik_c.gift)
- [Zestaw zalacznik.d](question-bank/zalacznik_d.gift)

**Przed udostępnieniem w Moodle:** pracuj na autoryzowanym, ukrytym kursie próbnym; sprawdź oddzielnie import banku w roli prowadzącego i widok uczestnika. Uczestnik nie powinien móc pobrać źródłowego GIFT z treści lekcji ani z zasobów. Sprawdź również klucze i omówienia wpisane wprost w Markdown lub dokument HTML. Usunięcie linków do pliku nie usuwa odpowiedzi z treści. Środowiska testowego, uprawnień ról i realnego importu nie weryfikowano.

## 3. Próba odbioru 16.13: treść, bank i widok uczestnika

Zapisz pełny SHA materiału, wersję Moodle, wariant eksportu, datę, role obu kont i wynik każdego niżej wymienionego sprawdzenia. Użyj wyłącznie odrębnego, autoryzowanego kursu próbnego i fikcyjnego konta uczestnika; nie publikuj ani nie zmieniaj kursu produkcyjnego. Konto uczestnika nie może równocześnie mieć praw redakcyjnych, także dziedziczonych z kategorii. Jeśli gospodarz nie może udostępnić odrębnego kursu ani kont testowych, oznacz odpowiednie kontrole jako **niewykonane**. Lokalny test pakietu nie zastępuje testu kont.

| ID | Próba | Oczekiwany wynik | Dowód |
| --- | --- | --- | --- |
| NEU-16.13-A | Odtwórz widok lekcji z konta uczestnika po imporcie w kursie próbnym. Sprawdź spis lekcji i zasoby pod 16.13. | Widać ćwiczenia jawne i link do publicznego ćwiczebnego CSV. Brak pliku źródłowego GIFT i karty HTML przeznaczonej dla prowadzącego. | Lista zasobów i nazwy plików widocznych w roli uczestnika, bez zrzutów danych konta. |
| NEU-16.13-B | W roli prowadzącego zaimportuj źródłowy GIFT do pustej kategorii testowej zgodnie z dokumentacją. | Jest 17 pytań. Porównaj liczbę odpowiedzi, naliczenie punktów i informację zwrotną w co najmniej dwóch różnych pytaniach; nie oceniaj po samym komunikacie importu. | Liczba pozycji, dwa wyniki porównania, lista ostrzeżeń. |
| NEU-16.13-C | Jako uczestnik otwórz testowy Quiz utworzony z banku i rozpocznij fikcyjną próbę. | Źródłowy GIFT nie jest zwykłym plikiem do pobrania. Jeśli testujemy wariant punktowany, przed oddaniem próby nie widać prawidłowych odpowiedzi. Po oddaniu widoczność informacji zwrotnej zgadza się z ustawieniami przeglądu i przeznaczeniem testu. | Oddzielne wyniki dla widoku przed próbą, w trakcie, po oddaniu i po zamknięciu quizu, jeśli dotyczy. |
| NEU-16.13-D | Odczytaj sekcje 16.13.9–10 w roli uczestnika. | Omówienia pozostają jawne w wersji do nauki. Nie przedstawiaj tych samych scen ani rozwiązań jako tajnych zadań egzaminacyjnych. Formalna ocena wymaga odrębnego, niepublicznego materiału zatwierdzonego przez organizatora. | Jawne oznaczenie celu dydaktycznego i wynik kontroli, że wariant punktowany nie powtarza publicznego klucza. |

Nie zamykaj nieudanego kroku na podstawie innego wyniku: brak pliku GIFT w eksporcie nie dowodzi poprawnego naliczania punktów, a udany import nie dowodzi właściwego widoku odpowiedzi. W razie pomyłki zanotuj wersję i rolę oraz powtórz tylko wadliwą próbę po korekcie. [Import pytań w MoodleDocs](https://docs.moodle.org/405/en/Import_questions) jest punktem odniesienia; menu może się różnić w używanej wersji.

## 4. Gdy nie da się otworzyć pliku

Bez arkusza lub grafiki nadal można przeprowadzić ćwiczenie. Skopiuj treść tabeli z odpowiadającego rozdziału lub załącznika. W [karcie dwóch prób](materialy/16_13_karta_dwoch_prob.md) wystarczą: kod sceny, informacja o tym, kiedy podano wskazówkę, jeden obserwowalny szczegół, jego źródło i plan następnej próby. Nie otwieraj testowego pliku zawierającego realne dane pacjenta i nie przenoś do kursu dokumentów klinicznych.

**Stan:** pakiet nawigacyjny wersji roboczej. Wciąż potrzebne niezależna recenzja i test dostępu z rolami uczestnika oraz prowadzącego w autoryzowanym Moodle.
