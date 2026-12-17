# Moduł 5.11 — Niepewne przesunięcie zegara a pewność kolejności

**Fikcyjna karta dokumentacji obrazowania.** Dwa rejestry wyświetlają tę samą etykietę **09:00**, zaokrąglając własny odczyt do najbliższej minuty z połową w górę. Surowe zapisy są w całych sekundach. Zegar A jest odniesieniem. B wyprzedza A o k sekund, ale dziennik kalibracji może podawać tylko zakres k.

Każda etykieta dopuszcza odczyt lokalny od 08:59:30 do 09:00:29. Przed korektą różnica surowych odczytów wynosi od −59 do +59 s. Po sprowadzeniu do wspólnej osi odejmujemy k od różnicy.

| Co niezależnie ustalono o k? | Możliwa różnica B − A po korekcie | Co wiadomo o kolejności? |
|---|---|---|
| 58–62 s | od −121 do +1 s | B może być wcześniej, w tej samej sekundzie lub później. |
| 59–62 s | od −121 do 0 s | B nie jest później; ta sama sekunda nadal możliwa. |
| 60–62 s | od −121 do −1 s | B na pewno jest wcześniej. |
| Dokładnie 60 s | od −119 do −1 s | B na pewno wcześniej, ale odstęp nadal nie jest dokładny. |

**Pytanie.** Dlaczego potwierdzenie dolnej granicy 60 s ustala kolejność, choć nie znamy dokładnego przesunięcia? Czy przy gwarancji kolejności wolno wpisać dokładny czas B?

**Klucz:** największa surowa różnica +59 s staje się najwyżej −1 s. Nie znamy jednak surowego odczytu B ani dokładnego k. Ta karta dotyczy znaczników w dzienniku, nie wskazań klinicznych ani potwierdzenia zapoznania się z opisem.

Zobacz też: [Ta sama etykieta minuty z dwóch różnych zegarów](5_11_wspolna_etykieta_przesuniety_zegar.md).
