# Moduł 107. Przycisk: stała nazwa albo nazwa następnej akcji

**Cel:** Rozpoznasz, czy kontrolka kursu opisuje stałą funkcję ze stanem, czy nazywa następną akcję, i zaproponujesz spójny wariant.

## Teoria

Osoba korzystająca z kursu powinna rozpoznać tę samą, powtarzającą się funkcję na różnych stronach. To zasada WCAG 2.2, kryterium 3.2.4. W przypadku przycisku dwustanowego W3C APG opisuje dwa wzorce:

- **Stała nazwa i osobny stan.** Przycisk nazywa funkcję, np. „Wyciszenie lektora”. Wzorzec `aria-pressed` przekazuje, czy wyciszenie jest włączone. Nazwa nie zmienia się po użyciu.
- **Nazwa następnej akcji.** Zwykły przycisk mówi „Wycisz lektora” przy aktywnym dźwięku, a po wyciszeniu „Włącz dźwięk lektora”. Opisuje wtedy to, co zrobi następne naciśnięcie. We wzorcu APG nie trzeba dodawać `aria-pressed` do takiej dynamicznej nazwy.

Nie myl zmiany nazwy następnej akcji ze zmianą nazwy tej samej funkcji tylko dlatego, że użytkownik wszedł na inną stronę. Nie oceniaj też obu wzorców wyłącznie po kształcie ikony.

## Rozwiązany przykład

W dwóch lekcjach odtwarzacz ma przycisk „Wyciszenie lektora”. Przed naciśnięciem nazwa jest taka sama i `aria-pressed=false`; po naciśnięciu nazwa jest nadal taka sama i `aria-pressed=true`. Działanie jest przewidywalne. Gdy w trzeciej lekcji tę samą funkcję przełącznika nazwano „Ustawienia”, mimo że nie otwiera ona ustawień, użytkownik musi zgadnąć, co zrobi przycisk. Wyrównaj nazwy przełącznika i zostaw zmianę stanu oddzielnie. Prawdziwy przycisk „Ustawienia”, otwierający panel, powinien pozostać inną funkcją.

## Zadanie do samodzielnego wykonania

Projekt końcowy zawiera odtwarzacz materiałów szkoleniowych. W lekcji A i B dla tej samej funkcji stosuje zwykły przycisk:

- gdy napisy są wyłączone: „Pokaż napisy”;
- po włączeniu: „Ukryj napisy”.

W lekcji C jest stała nazwa „Napisy”, lecz po kliknięciu zmienia się tylko kolor ikony. Nie ma komunikatu programowego o stanie. Czy nazwy w A i B są niespójne? Jak poprawisz C, jeśli chcesz zachować nazwę „Napisy”? Co sprawdzisz klawiaturą i technologią asystującą?

### Odpowiedź i uzasadnienie

A i B używają tej samej pary nazw w równoważnych stanach; zmiana z „Pokaż” na „Ukryj” opisuje nowe działanie, nie rozbieżność nazewnictwa. W C przy stałej nazwie dodaj dostępny programowo stan przycisku, np. `aria-pressed=false` przed włączeniem i `true` po włączeniu. Aby użytkownik rozpoznawał tę samą funkcję na wszystkich stronach, wybierz wspólny wzorzec dla powtarzającego się odtwarzacza, zamiast mieszać oba bez potrzeby. Przejdź do przycisku Tabem, użyj Spacji lub Enter i sprawdź, czy napisy oraz stan zmieniają się razem. Przeczytaj nazwę i stan na każdej stronie za pomocą narzędzi dostępności; sam kolor nie potwierdza, że zmiana jest odczytywana.

**Źródła:** W3C [WCAG 2.2, zrozumienie kryterium 3.2.4](https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification.html) oraz [ARIA APG, Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/). Ćwiczenie uczy sposobu sprawdzenia projektu; nie potwierdza zgodności gotowego kursu.
