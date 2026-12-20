# Lekcja 5.5. Kategoria echa MRI a wielokrotne echa spinowe

**Cel:** Na podstawie fikcyjnych skrótów metadanych Enhanced MR odróżnisz rodzaj echa od tego, czy wielokrotne echa spinowe służą do zebrania danych dla jednej klatki.

Uzupełnienie [modułu 5.5](../course.md). To odczyt kart na papierze, nie dobór parametrów badania ani interpretacja obrazu pacjenta.

## Teoria

W module sekwencji impulsów Enhanced MR dwa pola odpowiadają na różne pytania:

- **Echo Pulse Sequence `(0018,9008)`** określa kategorię echa: `SPIN`, `GRADIENT` albo `BOTH`.
- **Multiple Spin Echo `(0018,9011)`** opisuje, czy wielokrotne echa spinowe służą do zebrania różnych linii danych w przestrzeni k dla **jednej klatki**. Pole ma wartości `YES` lub `NO` i nie podaje liczby klatek ani liczby ech.

Pole Multiple Spin Echo jest wymagane, gdy pierwsza wartość Image Type to `ORIGINAL` lub `MIXED`, a Echo Pulse Sequence to `SPIN` lub `BOTH`. Przy `DERIVED` może być obecne dla `SPIN` lub `BOTH`, ale nie jest wtedy wymagane. W skróconej karcie „nie podano” nie znaczy `NO`; warto zajrzeć do pełnych metadanych.

## Przykład rozwiązany

Na karcie widnieje `ORIGINAL / SPIN / YES`. Zapis mówi o kategorii spinowej i o użyciu wielokrotnych ech spinowych do zebrania różnych linii danych dla jednej klatki. Nie wynika z niego, że plik ma więcej niż jedną klatkę. Karta `ORIGINAL / SPIN / NO` nadal ma kategorię spinową: `NO` dotyczy drugiego pola, nie pierwszego.

## Zrób samodzielnie

| Karta | Image Type, wartość 1 | Echo Pulse Sequence | Multiple Spin Echo |
| --- | --- | --- | --- |
| A | `ORIGINAL` | `BOTH` | `NO` |
| B | `MIXED` | `SPIN` | nie pokazano |
| C | `DERIVED` | `SPIN` | nie pokazano |
| D | `ORIGINAL` | `GRADIENT` | nie pokazano |

1. Co w A oznacza `NO` i czy usuwa kategorię echa spinowego?
2. Gdzie brak widocznej wartości wymaga szczególnie sprawdzenia pełnego nagłówka jako brak pola warunkowo obowiązkowego?
3. Czy z którejkolwiek karty można odczytać liczbę klatek?

## Odpowiedź i uzasadnienie

1. **Nie usuwa.** Kategoria pozostaje `BOTH`. `NO` odnosi się do sposobu pozyskania danych dla jednej klatki, nie do braku echa spinowego.
2. **B.** `MIXED + SPIN` spełnia warunek obowiązkowej obecności pola. C nie spełnia warunku obowiązkowości; D ma kategorię gradientową. W żadnym z tych przypadków brak pola w skrócie nie jest jawnym `NO`.
3. **Nie.** Tabela nie zawiera pola opisującego liczbę klatek, a żadne z pokazanych pól go nie zastępuje.

Źródło: [DICOM PS3.3, C.8.13.4, MR Pulse Sequence Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.4.html#table_C.8-87).
