# Klucz prowadzącego: przewinięcie ekranu czy pominięcie menu?

**B** przechodzi próbę. Odsyłacz jest osiągalny jako pierwszy, widoczny przy fokusie, a aktywacja pozwala kontynuować nawigację w treści. W **A** zmienia się widok, nie pozycja fokusu: użytkownik nadal musi przejść przez menu. W **C** fokus trafia do treści po aktywacji, ale odsyłacz jest osiągalny dopiero po przejściu całego bloku, który miał ominąć.

**Test:** (1) od początku strony naciśnij Tab: odsyłacz jest pierwszy i widoczny; (2) aktywuj go Enterem i sprawdź pozycję fokusu na początku treści; (3) naciśnij Tab ponownie, by sprawdzić, czy nawigacja kontynuuje w treści, zamiast wracać do menu. W A popraw obsługę aktywacji tak, by przenosiła fokus do początku głównej treści, nie tylko przewijała ekran.

## Rubryka, maksymalnie 8 pkt

- **2 pkt:** B (1) i uzasadnienie, że widoczność przy fokusie wystarcza w tej próbie (1).
- **2 pkt:** poprawna diagnoza A (1) i C (1).
- **3 pkt:** po jednym punkcie za każdy z trzech kroków testu.
- **1 pkt:** poprawka A przenosi fokus, a nie tylko zmienia przewinięcie.

Akceptuj równoważne opisy sekwencji. Nie oceniaj zgodności całej strony na podstawie jednej techniki.

**Źródło:** [W3C G1](https://www.w3.org/WAI/WCAG21/Techniques/general/G1).
