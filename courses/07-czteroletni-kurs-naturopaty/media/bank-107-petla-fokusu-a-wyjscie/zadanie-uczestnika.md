# Zadanie oceniane: pętla fokusu a pułapka klawiatury

Moduł 107 · 8 punktów · 15 minut  
**Cel:** sprawdzisz klawiaturą, czy z okna kursu da się wrócić do głównej treści.

**Teoria.** Modalne okno celowo zatrzymuje przechodzenie klawiszem Tab wewnątrz swoich przycisków, dopóki jest otwarte. Sama pętla nie jest pułapką, jeśli okno można zamknąć samą klawiaturą. WCAG 2.2 (2.1.2) wymaga poinformowania o niestandardowej metodzie wyjścia, gdy jest potrzebna. Wzorzec dialogu WAI-ARIA opisuje również Escape jako sposób zamknięcia i zwykle przywraca fokus elementowi otwierającemu.

**Rozwiązany przykład.** Na stronie kursu naciskasz Enter na „Pokaż podpowiedź”. Tab przechodzi kolejno przez podpowiedź i przycisk „Zamknij”, po czym wraca na początek dialogu. Naciskasz Enter na „Zamknij”, a fokus wraca do „Pokaż podpowiedź”. Pętla działa tylko do zamknięcia; w tej próbie wyjście klawiaturą działa.

## Zadanie

Poniższe wyniki dotyczą fikcyjnego okna z zasadami oddawania projektu. W każdej karcie można wejść do okna klawiaturą.

| Karta | Zachowanie w próbie |
|---|---|
| A | Tab pozostaje w oknie; Escape zamyka i przywraca fokus otwierającemu przyciskowi. |
| B | Tab pozostaje w oknie; Escape nie działa; „Zamknij” reaguje tylko na mysz. Nie ma innego wyjścia klawiaturą. |
| C | Wyjście działa tylko udokumentowanym nietypowym skrótem. Przed otwarciem i w oknie widnieje instrukcja czytelna także bez myszy. |
| D | Wyjście działa tylko nietypowym skrótem poznanym od projektanta. W interfejsie nie ma instrukcji. |

1. Dla każdej karty oceń, czy w opisanej próbie spełniono wymaganie 2.1.2. Uzasadnij każde rozstrzygnięcie.
2. Zaproponuj poprawkę do B, odróżniając możliwość wyjścia od miejsca, w którym fokus pojawi się po zamknięciu.
3. Napisz krótki test regresji poprawionej wersji B od otwarcia okna do powrotu do strony, bez użycia myszy.

Źródła: [W3C: WCAG 2.2, 2.1.2 No Keyboard Trap](https://www.w3.org/WAI/WCAG22/Understanding/no-keyboard-trap.html) i [WAI-ARIA APG: Modal Dialog Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/).
