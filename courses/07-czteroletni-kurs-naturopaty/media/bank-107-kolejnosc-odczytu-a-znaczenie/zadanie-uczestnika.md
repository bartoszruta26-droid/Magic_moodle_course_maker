# Zadanie oceniane 107. Gdy kolejność odczytu zmienia znaczenie

**Cel:** Rozpoznasz, które części fikcyjnej lekcji muszą zachować kolejność w kodzie, i zaproponujesz poprawkę niezależną od układu wizualnego.

## Teoria i przykładowe rozwiązanie

WCAG 2.2, kryterium 1.3.2, wymaga, aby oprogramowanie mogło ustalić poprawną kolejność odczytu tam, gdzie kolejność zmienia sens. Nie nakazuje jednej kolejności dla wszystkich niezależnych części strony. Kolejność odczytu treści to też nie to samo co kolejność fokusu klawiaturą.

Przykład: lekcja składa się z instrukcji „Wybierz kartę”, a potem „Przepisz jej numer”. Osobny słowniczek można przeczytać wcześniej albo później. Odczyt instrukcji „Przepisz jej numer” przed wyborem karty utrudnia ustalenie, o którą kartę chodzi. W kodzie warto więc zachować te dwa kroki we właściwej kolejności, a słowniczek może pozostać osobną częścią.

## Zrób samodzielnie

W kursie są trzy karty. Poniżej pokazano ich tekst w kolejności wynikającej z kodu, bez CSS:

- **A:** „Wynik: podziel tę liczbę przez 10”. Następnie: „Wybierz przykładową liczbę z tabeli”. Wizualnie CSS pokazuje tabelę i wybór przed poleceniem dzielenia.
- **B:** „O kursie” i „Kontakt z prowadzącym” to dwa oddzielne bloki, zrozumiałe bez siebie. Wąski ekran zamienia ich miejscami.
- **C:** strona zawiera dwa samodzielne opisy, każdy z nagłówkiem i akapitem. Odczyt z kodu brzmi: nagłówek pierwszego, nagłówek drugiego, treść pierwszego, treść drugiego. W tym zapisie akapity nie mówią wprost, do których nagłówków należą.

1. Wskaż problem w A i zaproponuj właściwą kolejność treści w kodzie. (3 pkt)
2. Czy w B zamiana pozycji sama w sobie dowodzi problemu z kryterium 1.3.2? Uzasadnij. (2 pkt)
3. Zaproponuj kolejność w C i podaj jeden sposób sprawdzenia, czy treść będzie zrozumiała także bez układu wizualnego. (3 pkt)

**Źródło:** [W3C: Understanding WCAG 2.2 SC 1.3.2, Meaningful Sequence](https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence.html).
