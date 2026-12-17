# 5.11. Czas synchronizacji widoku a czas jego odczytu

**Cel:** rozdzielić zmianę w źródle, pobranie kopii i późniejszy odczyt widoku. Przykład dotyczy fikcyjnego rejestru opisów, nie interpretacji obrazów.

Dziennik źródłowy potwierdza wprowadzenie V3 o 10:10. Widok lokalny ktoś otwiera o 10:30 i widzi V3. Oceniaj warianty osobno.

| Powiązany ślad | Co wiadomo? |
| --- | --- |
| A. Brak dziennika synchronizacji widoku. | V3 widziano o 10:30, a źródło zmieniono o 10:10. Nie wiadomo, kiedy ta kopia została pobrana. |
| B. Własny dziennik widoku potwierdza udany odczyt V3 o 10:18 i zapis do lokalnej kopii. | Są trzy różne chwile: źródło 10:10, synchronizacja 10:18, odczyt 10:30. |
| C. Dziennik pokazuje jedynie rozpoczęcie odświeżenia o 10:18 bez statusu i wersji. | To dowód próby, nie dowód zakończenia synchronizacji V3. |
| D. Dziennik innego stanowiska potwierdza synchronizację V3 o 10:18. | Znamy czas synchronizacji tamtego stanowiska, nie widoku użytego o 10:30. |

**Pytanie kontrolne:** Czy B pozwala zapisać „11 minut opóźnienia”, jeśli ktoś odejmie od 10:30 zaokrąglony czas pobrania 10:19? Nie. Znane dokładne minuty dają 8 minut od zmiany źródła do synchronizacji i 12 od synchronizacji do odczytu. Nie łącz tych odstępów pod jedną etykietą.

Zobacz też: [rozbieżne widoki a zmiana w rejestrze](5_11_rozne_widoki_a_zmiana_rejestru.md).
