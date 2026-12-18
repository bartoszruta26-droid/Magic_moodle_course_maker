# Moduł 106. Lekcja: istnienie kopii a potwierdzenie odtworzenia

**Cel:** na fikcyjnych kartach rozpoznasz różnicę między utworzeniem kopii a sprawdzeniem, czy da się z niej odzyskać potrzebny zestaw dokumentów.

## Teoria

Komunikat „utworzono kopię” dotyczy zapisu kopii, nie jej późniejszej użyteczności. Próba odtworzenia sprawdza, czy właściwą wersję można odzyskać w oddzielnym miejscu i czy odzyskany zestaw odpowiada ustalonemu zakresowi. Otwarcie jednego pliku dowodzi odczytu tego pliku, nie kompletności całego zestawu. W ćwiczeniu nie używamy rzeczywistych dokumentów ani systemów.

## Przykład rozwiązany

Fikcyjny zestaw ma trzy karty: **grafik v2, instrukcję v1 i spis v3**. Po próbie odtworzenia znalazły się trzy pliki o właściwych nazwach, ale grafik ma wersję v1. Zapis „3/3 nazwy obecne” jest prawdziwy. Zapis „odtworzono aktualny zestaw” byłby błędny, ponieważ jedna z wersji się nie zgadza.

## Ćwiczenie samodzielne

Zestaw testowy oczekiwany: **A v2, B v4, C v1**.

| Próba | Co udało się potwierdzić |
|---|---|
| P | Komunikat „kopia utworzona”, bez próby otwarcia. |
| Q | Otworzono A v2 i B v4; C nie znaleziono. |
| R | W oddzielnym miejscu otworzono wszystkie trzy pliki w oczekiwanych wersjach. Sprawdzono tylko ten zestaw. |

1. Co dokładnie potwierdza każda próba, a czego nie potwierdza?
2. Która pozwala zapisać „odtworzenie tego zestawu potwierdzone”?
3. Czy z R wolno wnioskować, że można odtworzyć wszystkie inne dokumenty i systemy?

## Odpowiedź i uzasadnienie

1. **P:** potwierdzenie utworzenia kopii, bez wyniku odtworzenia. **Q:** dwa potwierdzone pliki i brak trzeciego, więc zestaw niekompletny. **R:** potwierdzenie odczytu wszystkich trzech oczekiwanych wersji w zakresie ćwiczenia.
2. **Tylko R.** Sprawdzono zakres, wersje i możliwość odczytu.
3. Nie. Próba odnosi się do określonej kopii i zestawu. Wniosek nie obejmuje danych, których nie testowano.

Zadanie wykonaj na papierze albo na samodzielnie przygotowanych niepoufnych plikach. Nie nadpisuj działającego źródła.

- [Program kursu: moduł 106](../course.md)
- [CISA: tworzenie kopii i sprawdzanie odtwarzania](https://www.cisa.gov/sites/default/files/publications/protecting_your_networks_from_ransomware.pdf#page=5)
