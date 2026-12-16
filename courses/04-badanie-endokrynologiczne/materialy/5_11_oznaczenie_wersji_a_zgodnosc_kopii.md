# 5.11. To samo oznaczenie wersji nie potwierdza zgodności kopii

**Cel:** rozdzielić trzy informacje: identyfikator wersji, zgodność bajtów i pochodzenie kopii. Używamy fikcyjnych plików tekstowych zamiast obrazów; wszystkie przykłady odnoszą się do oznaczenia A9 v3.

| Dostępne informacje | Co można odnotować? |
| --- | --- |
| Oba pliki mają oznaczenie A9 v3, ale porównanie bajtów wykazało różnicę. | Oznaczenia się zgadzają, kopie nie są identyczne. Sama różnica nie mówi, która kopia jest poprawna ani czy zmieniła się informacja merytoryczna. |
| Oznaczenia są takie same, a porównanie bajtów nie wykazało różnicy. Brakuje danych o pochodzeniu. | Potwierdzono tożsamość dostępnych kopii na poziomie bajtów. Nie potwierdzono ich źródła ani autoryzacji. |
| Jest tylko jeden dostępny plik A9 v3, a drugi wpis prowadzi do niedostępnego archiwum. | Nie można porównać kopii. Zgodny zapis identyfikatora nie zastępuje dostępu do danych. |

**Klucz (4 punkty):** po 1 punkcie za rozróżnienie w każdym wierszu. Dodatkowy punkt: w pierwszym wierszu odnotuj rozbieżność bez podmieniania którejkolwiek kopii na drugą. W fikcyjnym przykładzie różnicę bajtów może powodować nawet dodatkowy koniec wiersza, więc nie oznaczaj automatycznie treści jako klinicznie zmienionej.

Odniesienie techniczne: [NIST, Secure Hash Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final), jako przykład wykrywania zmiany danych za pomocą skrótu. Karta nie opisuje procedury medycznej ani prawdziwego archiwum.
