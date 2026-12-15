# Dziennik ocen Moodle: puste pole a wystawione zero

Karta dla prowadzącego czteroletni kurs naturopaty. Ćwiczenie dotyczy kategorii ocen, nie pojedynczych prób quizu. Przykład nie ustala rzeczywistych zasad kursu.

**Dane fikcyjne:** trzy pozycje o równych wagach. Każda ma zakres 0–10. Agregacja: średnia ocen, bez dodatkowych punktów, odrzucania najniższych ocen ani ręcznej zmiany sumy kategorii.

| Stan dziennika | Pozycje | Z pomijaniem pustych ocen | Bez pomijania pustych ocen |
| --- | --- | ---: | ---: |
| Praca czeka na ocenę | 9, 6, brak | 7,5/10 | 5/10 |
| Prowadzący wystawił 0 | 9, 6, 0 | 5/10 | 5/10 |
| Prowadzący wystawił 3 | 9, 6, 3 | 6/10 | 6/10 |

### Próby odbiorcze do wykonania na kopii

1. **Brak wpisu:** sprawdź, czy przełączenie ustawienia zmienia jedynie sposób agregacji. Pierwszy wiersz nie dowodzi, że uczestnik dostał zero: w jednym trybie brak jest pomijany, w drugim działa jak zero w obliczeniu.
2. **Wystawione zero:** wprowadź zero jako odrębną ocenę fikcyjną. Ma być liczone także przy pomijaniu pustych pozycji. Nie importuj pustego pola jako zera tylko po to, by uzupełnić tabelę.
3. **Uzupełnienie:** wpisz 3 i odczytaj wartości z obu widoków (uczestnik i prowadzący). Oba obliczenia powinny dać 6/10 w opisanym układzie. Na zrzucie lub karcie kontroli zapisz wersję Moodle, metodę agregacji, wagi i stan opcji.

Jeżeli komunikujesz średnią cząstkową, dopisz, czy pomija pozycje bez oceny. Nie traktuj jej jako potwierdzenia spełnienia wszystkich warunków zaliczenia.

**Źródło:** [MoodleDocs 5.1: ustawienia kategorii ocen i pomijanie pustych ocen](https://docs.moodle.org/501/en/Grade_category_settings).
