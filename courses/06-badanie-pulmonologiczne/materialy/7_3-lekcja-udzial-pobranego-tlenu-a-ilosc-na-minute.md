# 7.3. Jaka część tlenu została pobrana, a ile pobrano na minutę?

**Cel:** policz w modelu przepływu całkowite pobranie tlenu i procent dostarczonego tlenu pobrany po drodze, nie zamieniając tych wielkości.

## Teoria

W prostym bilansie stacjonarnym ilość pobierana na minutę to przepływ pomnożony przez różnicę zawartości tlenu na wejściu i wyjściu (zasada Ficka). Dostarczenie tlenu to przepływ razy zawartość na wejściu. Udział pobrany obliczamy jako pobranie podzielone przez ilość dostarczoną. Gdy używamy l/min i ml tlenu/l, obie ilości wychodzą w ml tlenu/min, ale udział jest bez jednostki i można go podać w procentach.

## Rozwiązany przykład

W papierowym modelu A przepływ wynosi 5 l/min, a zawartość to 200 ml/l przed wymianą i 150 ml/l po niej. Dostarczenie to **1000 ml/min**, pobranie to **250 ml/min**, udział pobrany to **25%**. To nie jest odczyt saturacji ani rozpoznanie.

## Zadanie

| Model | Przepływ (l/min) | Zawartość na wejściu (ml/l) | Na wyjściu (ml/l) |
|---|---:|---:|---:|
| B | 4 | 200 | 150 |
| C | 5 | 160 | 120 |
| D | 4 | 160 | 110 |

Oblicz dostarczenie, pobranie i udział pobrany. Wskaż parę z takim samym udziałem, a także parę z takim samym pobraniem, lecz innym udziałem. Co się zmieniło w jednym wierszu, jeśli udział wzrósł, ale ilość pobrana pozostała taka sama?

## Odpowiedź i uzasadnienie

- **B:** 800 ml/min dostarczono, 200 ml/min pobrano, czyli 25%.
- **C:** 800 ml/min dostarczono, 200 ml/min pobrano, czyli 25%.
- **D:** 640 ml/min dostarczono, 200 ml/min pobrano, czyli 31,25%.

B i C mają ten sam udział. B i D (lub C i D) mają takie samo pobranie, lecz inny udział, ponieważ w D zmalał mianownik: ilość dostarczona. Nie można z tej arytmetyki wywnioskować przyczyny zmiany w rzeczywistym organizmie.

Źródło: [Regulation of Tissue Oxygenation, rozdział o bilansie tlenu i zasadzie Ficka](https://www.ncbi.nlm.nih.gov/books/NBK54115/). Wyłącznie model dydaktyczny, bez zaleceń klinicznych.
