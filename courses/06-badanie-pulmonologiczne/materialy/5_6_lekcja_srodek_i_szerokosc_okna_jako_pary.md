# 5.6 · Dwie listy, gotowe pary okien

**Cel:** dopasujesz środek i szerokość każdego okna według pozycji oraz rozpoznasz niekompletny zapis, nie oceniając obrazu klinicznego.

## Teoria

DICOM **Window Center** i **Window Width** opisują parametry prezentacji, a nie nowe wartości w pliku obrazu. Jeżeli oba pola mają wiele wartości, muszą mieć tyle samo elementów. Pierwszy środek łączy się z pierwszą szerokością, drugi z drugą itd. Każda para daje alternatywny sposób prezentacji tego samego obrazu, nie dodatkowe badanie. [DICOM PS3.3, C.11.2.1.2.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.11.2.html).

## Przykład rozwiązany

Fikcyjna karta zawiera środki `[15, 40]` i szerokości `[120, 60]`. Okno 1 to **(15, 120)**, a okno 2 **(40, 60)**. Posortowanie samych szerokości stworzyłoby dwie inne pary, których nie zapisano. Nie wolno też tworzyć wszystkich czterech kombinacji jako „opcji nadanych przez plik”.

## Samodzielna praktyka

| Karta | Środki | Szerokości |
|---|---|---|
| A | [12, 30, 50] | [90, 40, 70] |
| B | [12, 30] | [90] |
| C | [12, 12] | [90, 40] |

1. Wypisz wszystkie pary w A i C. Czy powtórzony środek oznacza, że w C są dwa identyczne okna?
2. Oceń B. Czy można potwierdzić drugie okno, kopiując podaną szerokość?
3. Ktoś mówi: „Po przełączeniu okna numer 2 poprawiono zapis pikseli”. Czy sam wybór innej pary uzasadnia to zdanie?

## Odpowiedź i uzasadnienie

1. A: **(12, 90), (30, 40), (50, 70)**. C: **(12, 90), (12, 40)**. Środki w C są identyczne, ale szerokości różne, więc pary nie są identyczne.
2. **Nie.** Liczby elementów się nie zgadzają. Nie mamy potwierdzonego kompletnego zestawu; nie dopisujemy brakującej szerokości z domysłu.
3. **Nie.** Zmieniono parametry prezentacji. Sam fakt, że obraz wygląda inaczej, nie dowodzi zmiany zapisanych pikseli.

Parametry są umowne i nie stanowią ustawień diagnostycznych ani zaleceń do przeglądarki obrazów klinicznych.
