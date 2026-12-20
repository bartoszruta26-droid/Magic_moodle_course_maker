# Moduł 107. Okno modalne a pułapka klawiatury

**Cel:** sprawdzić, czy użytkownik może opuścić element samą klawiaturą, i odróżnić tę możliwość od chwilowego ograniczenia fokusu.

## Teoria

Fokus wskazuje element, który odbiera polecenia z klawiatury. W oknie modalnym klawisz Tab może krążyć tylko po elementach okna. To nie jest pułapka, jeśli okno da się opuścić samą klawiaturą. WCAG 2.2, kryterium 2.1.2, wymaga wyjścia klawiaturą z elementu, do którego można nią wejść. Jeśli konieczny jest nietypowy sposób wyjścia, użytkownika trzeba o nim poinformować. Sama obecność krzyżyka widocznego dla osoby używającej myszy nie potwierdza dostępnego wyjścia.

## Przykład rozwiązany

W fikcyjnym formularzu edukacyjnym otwierasz okno „Podgląd”. Tab przechodzi między przyciskami „Wróć” i „Drukuj”. Po wybraniu „Wróć” klawiszem Enter okno znika, a fokus wraca do przycisku „Podgląd”. W tym scenariuszu nie ma pułapki: nie można przejść do tła, gdy okno jest otwarte, ale można je zamknąć samą klawiaturą. Powrót do przycisku otwierającego pomaga zachować miejsce na stronie.

## Ćwiczenie samodzielne

| Fikcyjna wersja | Co dzieje się po wejściu klawiaturą |
| --- | --- |
| A | Tab krąży w oknie; fokusowalny przycisk „Zamknij” działa na Enter. |
| B | Tab krąży w oknie; zamknąć je można wyłącznie wskaźnikiem. |
| C | Wyjście działa tylko skrótem nietypowym dla tego środowiska; na stronie nie podano skrótu. |

1. Oceń każdą wersję wyłącznie pod kątem kryterium 2.1.2.
2. Zaproponuj poprawkę B oraz C, a następnie opisz próbę ponownego sprawdzenia bez myszy.

## Odpowiedź i uzasadnienie

1. **A:** opis pokazuje działające wyjście klawiaturą. **B:** to pułapka; użytkownik klawiatury nie może opuścić okna. **C:** sam nietypowy skrót nie wystarcza bez informacji, jak go użyć.
2. W B dodaj przycisk „Zamknij” dostępny z klawiatury. W C zapewnij zwykłą drogę wyjścia albo podaj instrukcję nietypowego skrótu w sposób dostępny przed lub w obrębie komponentu. Otwórz okno klawiaturą, przejdź między kontrolkami, użyj zapowiedzianej drogi wyjścia i potwierdź, że możesz działać dalej na stronie bez myszy.

To próba jednego kryterium w modelu, a nie audyt zgodności całego kursu.

[Program kursu](../course.md) · [W3C: WCAG 2.2, 2.1.2 No Keyboard Trap](https://www.w3.org/WAI/WCAG22/Understanding/no-keyboard-trap.html).
