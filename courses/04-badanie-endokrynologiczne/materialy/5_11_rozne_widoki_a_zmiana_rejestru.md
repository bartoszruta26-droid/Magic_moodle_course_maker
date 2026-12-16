# 5.11. Rozbieżne widoki a zmiana w rejestrze

**Cel:** rozpoznać, czy dwa odczyty opisują ten sam stan źródłowy, czy jedynie pokazują różne kopie. Przykład dotyczy fikcyjnego rejestru opisów obrazowych, bez danych pacjentów i bez interpretacji obrazów.

Widok A i widok B pokazują opis o tym samym identyfikatorze. O 12:00 w A widnieje V2, a w B V3. Odpowiedz oddzielnie dla każdego wariantu.

| Dodatkowy ślad | Co można stwierdzić? |
| --- | --- |
| 1. Brak wskazania źródła i czasu odświeżenia obu widoków. | Dwie etykiety są różne. Nie wiadomo, czy rejestr się zmienił, czy tylko widoki są niespójne. |
| 2. A opisuje kopię z 11:30, B pokazuje potwierdzony stan rejestru z 12:00. | O 12:00 rejestr wskazuje V3. Sam odczyt A nie potwierdza, kiedy i czy V2 była aktualna w źródle. |
| 3. Dziennik źródłowy potwierdza przejście V2→V3 o 11:45. | Można zapisać zdarzenie zmiany. Przyczyna tego, że A nadal pokazuje V2, nie jest przez to ustalona. |
| 4. A i B deklarują odczyt tej samej wersji V3 z tego samego rejestru, ale pola opisu są różne. | Sama zgodność etykiety nie rozstrzyga zgodności treści. Zachowaj rozbieżność i porównaj konkretną kopię ze źródłem. |

**Pytanie kontrolne:** Czy w wariancie 2 godzina 12:00 jest godziną zmiany? Nie. To chwila odczytu stanu; godzinę zmiany daje dopiero odpowiedni wpis źródłowy, jak w wariancie 3.

Materiał poprzedzający: [wersja pośrednia a stan rejestru](5_11_wersja_posrednia_a_status_w_rejestrze.md).
