# 1.4. Liczenie znaczników po obu stronach granicy

**Cel:** pokazać, jak dokładne znaczniki czasu przypisują fikcyjne obserwacje do dwóch przedziałów. To model ćwiczeniowy, nie harmonogram oznaczeń ani próg kliniczny.

W modelu techniczna granica to 10:15:00. Znaczniki wcześniejsze należą do grupy „przed”, a granica i wszystko później do grupy „od granicy”. Etykieta wyświetla najbliższą minutę, od 30 sekund w górę.

| Znacznik | Dokładny zapis | Etykieta |
| --- | --- | --- |
| A | 10:14:20 | 10:14 |
| B | 10:14:50 | 10:15 |
| C | 10:14:59 | 10:15 |
| D | 10:15:00 | 10:15 |
| E | 10:15:30 | 10:16 |

## Zadanie i klucz

- **Dokładny czas:** przed granicą są A, B i C; od granicy D i E. Wynik to **3 i 2**.
- **Błędny podział według samych etykiet:** jeśli każdą etykietę 10:15 potraktować jako „od granicy”, wyjdzie **1 i 4**. B i C trafią do niewłaściwej grupy.
- **Gdy dokładne czasy usunięto:** A jest na pewno przed, E na pewno od granicy. Dla B, C i D strona jest nieustalona. Liczba znaczników przed granicą może wynosić od 1 do 4, a liczba od granicy jest dopełnieniem do 5. Nie przyjmuj błędnego podziału jako danych odtworzonych.

Materiał poprzedzający: [czas zaokrąglony a granica okna](1_4_czas_zaokraglony_a_granica_okna.md).
