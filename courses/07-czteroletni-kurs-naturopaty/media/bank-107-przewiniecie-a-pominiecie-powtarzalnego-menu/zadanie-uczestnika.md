# Zadanie oceniane: przewinięcie ekranu czy pominięcie menu?

**Cel:** W makiecie kursu sprawdzisz klawiaturą, czy odsyłacz pozwala ominąć blok powtarzalnej nawigacji. **Maksimum: 8 pkt.**

## Przypomnienie i rozwiązany przykład

Kryterium WCAG 2.2 **2.4.1 (A)** wymaga mechanizmu pomijania bloków powtarzanych na wielu stronach. Jednym ze sposobów jest technika G1: pierwszy interaktywny element prowadzi do głównej treści, jest widoczny co najmniej przy fokusie i po aktywacji przenosi fokus za powtarzany blok. Możliwe są też inne mechanizmy; tu oceniamy konkretnie odsyłacz typu G1.

**Przykład:** na trzech stronach kursu powtarza się menu z 12 odsyłaczami. Pierwsze naciśnięcie Tab pokazuje „Przejdź do treści”. Enter przenosi fokus do początku lekcji, a następny Tab do pierwszego odsyłacza lekcji. Uczestnik nie musi przechodzić przez 12 wcześniejszych pozycji. Odsyłacz spełnia sprawdzane warunki G1, mimo że przed naciśnięciem Tab nie był widoczny.

## Samodzielna ocena

Rozważ trzy niezależne makiety kursu z tym samym menu na kilku stronach. W żadnej nie ma innego mechanizmu pominięcia.

- **A:** odsyłacz jest pierwszy i zawsze widoczny. Enter przewija ekran do treści, ale kolejny Tab nadal przechodzi do pierwszej pozycji menu.
- **B:** odsyłacz jest pierwszy i widoczny po naciśnięciu Tab. Enter przenosi fokus na początek treści; kolejny Tab idzie do kontrolki lekcji.
- **C:** działający odsyłacz umieszczono po wszystkich 12 pozycjach menu. Można go aktywować z klawiatury dopiero po ich przejściu.

1. Wskaż makietę, która przechodzi próbę G1. Wyjaśnij osobno, co nie działa w A i C.
2. Zapisz trzy kroki testu klawiaturą oraz jedną poprawkę potrzebną w A.

**Źródła:** [W3C: 2.4.1](https://www.w3.org/WAI/WCAG22/Understanding/bypass-blocks.html) i [technika G1](https://www.w3.org/WAI/WCAG21/Techniques/general/G1).
