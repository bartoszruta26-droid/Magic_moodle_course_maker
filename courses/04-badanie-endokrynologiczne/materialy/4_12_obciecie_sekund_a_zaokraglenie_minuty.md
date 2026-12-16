# 4.12. Pomijanie sekund a zaokrąglanie do najbliższej minuty

**Cel:** sprawdzić, czy znaczniki z dwóch fikcyjnych rejestrów pozwalają ustalić kolejność wpisów. Ćwiczenie dotyczy zapisu czasu, nie warunków pobierania próbek ani interpretacji wyniku.

Oba rejestry korzystają w ćwiczeniu z tego samego zegara i zapisują zdarzenia z dokładnością do całej sekundy. Rejestr A usuwa sekundy z wyświetlanej etykiety. Rejestr B zaokrągla do najbliższej minuty: od 30 sekund w górę.

| Wpis | Wyświetlona etykieta | Możliwy dokładny czas |
| --- | --- | --- |
| A | 09:00 | 09:00:00–09:00:59 |
| B | 09:01 | 09:00:30–09:01:29 |

## Pytania i klucz

1. **Czy B musiało wystąpić po A?** Nie. Gdy A jest o 09:00:59, a B o 09:00:30, B jest o 29 sekund wcześniej.
2. **Czy zdarzenia mogły być jednoczesne?** Tak, np. oba o 09:00:45.
3. **Jak duże może być wyprzedzenie A przez B lub opóźnienie B?** Dla różnicy „czas B minus czas A” granice to −29 i +89 sekund. Dodatnia granica odpowiada A o 09:00:00 i B o 09:01:29.
4. **Co gdyby oba rejestry usuwały sekundy?** B przypadałoby na 09:01:00–09:01:59. Różnica wyniosłaby od 1 do 119 sekund i B musiałoby być później.

Jeżeli nie znamy reguły wyświetlania czasu, nie wybieramy jednego z tych wariantów jako potwierdzonego. Ćwiczenie nie obejmuje rozbieżności zegarów ani pochodzenia wpisów.

Materiał poprzedzający: [Zapis minutowy a dokładny odstęp](4_12_zapis_minutowy_a_dokladny_odstep.md).
