# 12.7. Powtórna transmisja nie uzupełnia brakującego okna

**Cel:** policzysz pokrycie zaplanowanych okien w fikcyjnym rejestrze zdalnego monitorowania, nie myląc liczby wiadomości z liczbą nowych obserwacji.

## Teoria

Urządzenie może dostarczyć ten sam wpis kilka razy. Dwie wiadomości można uznać za kopie tej samej obserwacji, jeżeli protokół ćwiczenia tak definiuje ich wspólny identyfikator i treść. Dwie niezależne obserwacje w jednym oknie nadal pokrywają tylko jedno zaplanowane okno. O przynależności do okna rozstrzyga czas obserwacji, nie czas dostarczenia. Brak wiadomości nie dowodzi, że nie wykonano obserwacji; dowodzi tylko braku odpowiedniego wpisu w przeglądanym rejestrze. Pokrycie mówi o kompletności dokumentacji, nie o stanie zdrowia.

## Rozwiązany przykład

Plan na papierze przewiduje cztery okna: A, B, C i D. Do rejestru wpłynęły cztery wiadomości: a1 z A, b1 z B, jego identyczna kopia b1 z B i d1 z D. Są **4 wiadomości, 3 odrębne obserwacje i 3 pokryte okna z 4**, czyli **75%**. Druga kopia b1 nie wypełnia C. Okno C oznaczamy jako „brak wpisu w rejestrze”, bez zgadywania powodu.

## Ćwiczenie samodzielne

Narysuj pięć zaplanowanych okien. Na kartach zapisz poniższe fikcyjne wiadomości. W tym ćwiczeniu powtórzenie tego samego identyfikatora oznacza identyczną kopię.

| Wiadomość | Identyfikator obserwacji | Okno obserwacji |
| --- | --- | --- |
| 1 | K | 1 |
| 2 | L | 2 |
| 3 | L | 2 |
| 4 | M | 2 |
| 5 | N | 4 |
| 6 | P | 5 |

Wiadomość 5 dotarła dopiero w oknie 5, ale na karcie widnieje czas obserwacji z okna 4.

1. Oblicz liczbę wiadomości, odrębnych obserwacji oraz pokrycie pięciu okien.
2. Wskaż okno bez wpisu i napisz jedno zdanie, które nie zgaduje przyczyny.
3. Dwa nowe wpisy mają identyczną wartość, lecz różne potwierdzone identyfikatory źródłowe. Czy sama zgodność wartości uzasadnia usunięcie jednego?

## Odpowiedź i uzasadnienie

1. **6 wiadomości, 5 odrębnych obserwacji, 4/5 pokrytych okien, czyli 80%**. L powtórzono, L i M pozostają w jednym oknie, a N liczy się w oknie 4 mimo późniejszego dostarczenia.
2. „W zaplanowanym oknie 3 brak wpisu w przeglądanym rejestrze; przyczyny nie ustalono.”
3. **Nie.** Taka sama wartość może wystąpić w wielu niezależnych obserwacjach. Tożsamość należy przypisać tylko na podstawie wiarygodnych danych o źródle i identyfikatorze, a przy sprzecznościach w rzeczywistym rejestrze poprosić odpowiedzialny zespół o weryfikację.

To zadanie z kompletności dokumentacji, nie kliniczny plan monitorowania ani ocena pacjenta.

**Źródło metodyczne:** [HL7 FHIR R5, Observation](https://hl7.org/fhir/R5/observation-definitions.html), pola `identifier`, `effective[x]` oraz `issued`. Reguły liczenia okien i dane zostały stworzone wyłącznie do ćwiczenia.
