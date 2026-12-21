# 107. Zadanie: ikona, odsyłacz i tekst obok

**Cel:** dobrać opis alternatywny tak, aby po ukryciu obrazu cel odsyłacza był nadal zrozumiały, bez niepotrzebnego powtarzania tekstu.

## Teoria

Obraz, który jako jedyny nazywa odsyłacz, powinien otrzymać `alt` opisujący cel odsyłacza. Jeśli ten sam odsyłacz zawiera już odpowiedni tekst, a ikona niczego nie dodaje, można przypisać jej pusty `alt=""`. Tekst znajdujący się poza odsyłaczem nie staje się automatycznie jego nazwą. W tym ćwiczeniu nie ma innych powiązań dostępności, na przykład `aria-labelledby`.

## Rozwiązany przykład

Ikona lupy z `alt=""` i tekstem „Przeszukaj kurs” wewnątrz jednego odsyłacza działa jako ozdoba tego odsyłacza. Gdy tekst przeniesiemy obok, a wewnątrz pozostanie tylko ikona, trzeba nadać odsyłaczowi nazwę, np. przez `alt="Przeszukaj kurs"` na obrazie.

## Zadanie samodzielne

Zaproponuj `alt` i uzasadnienie dla czterech elementów fikcyjnej strony projektu końcowego.

1. Sama ikona pobierania w odsyłaczu do arkusza ocen PDF.
2. Ta sama ikona i tekst „Pobierz arkusz ocen (PDF)” wewnątrz jednego odsyłacza, bez dodatkowego znaczenia ikony.
3. Ikona jako jedyna zawartość odsyłacza do arkusza, a tekst „Pobierz arkusz ocen (PDF)” dopiero w następnym, osobnym akapicie.
4. Zdjęcie ozdobne oddzielające dwie części instrukcji, bez dodatkowej informacji.

Źródła: [W3C WAI: obrazy funkcyjne](https://www.w3.org/WAI/tutorials/images/functional/) i [obrazy dekoracyjne](https://www.w3.org/WAI/tutorials/images/decorative/).
