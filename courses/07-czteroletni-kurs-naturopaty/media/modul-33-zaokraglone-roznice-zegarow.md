# Moduł 33. Zaokrąglone różnice mogą wyglądać na stałe

**Cel:** sprawdzić, czy jednakowe różnice w raporcie oznaczają stałe przesunięcie zegarów. Dane są fikcyjne i nie są oceną sprawności uczestnika.

Zegar A i zegar B zapisują czas tych samych trzech punktów. Najpierw odejmujemy dokładne wartości B−A, a dopiero wynik wyświetlamy z dokładnością do najbliższych 10 sekund.

| Punkt | A | B | Dokładne B−A | Wyświetlone B−A |
| --- | --- | --- | --- | --- |
| Start | 10:00:00 | 10:00:16 | 16 s | 20 s |
| Pośredni | 10:03:00 | 10:03:20 | 20 s | 20 s |
| Koniec | 10:06:00 | 10:06:24 | 24 s | 20 s |

**Klucz:** raport pokazuje 20/20/20 s, ale przesunięcie zmieniło się o 8 s między startem i końcem. Czas na A wynosi 6 min, a na B 6 min 8 s. Jeżeli pozostały tylko trzy etykiety „20 s”, zarówno stała różnica, jak i zmienna różnica mieszcząca się w tym samym zakresie zaokrąglenia pozostają możliwe.

**Próba kontrolna:** zaokrąglenie dwóch czasów przed odjęciem jest inną operacją. Przykład: A pokazuje 10:00:04, B 10:00:16. Dokładna różnica wynosi 12 s i po zaokrągleniu daje 10 s; po wcześniejszym zaokrągleniu wskazań do 10:00:00 i 10:00:20 odejmowanie daje 20 s. W raporcie nazwij zastosowaną kolejność.

Zobacz też: [stałe przesunięcie a trzy punkty](modul-33-stale-przesuniecie-a-trzy-punkty.md).
