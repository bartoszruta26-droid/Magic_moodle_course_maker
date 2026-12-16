# 12.6. Dwie reguły wyświetlania tej samej minuty

W fikcyjnym rejestrze przekazania Z v3 granica oznacza 12:00:00 włącznie. Dwa logi pokazują „12:00” dla tego samego doręczenia. Zegar jest wspólny, czas zapisano w całych sekundach. Log O obcina sekundy do pełnej minuty; log Z zaokrągla do najbliższej minuty, a dokładne pół minuty zaokrągla w górę.

| Dostępny zapis | Możliwy czas po uwzględnieniu reguły |
| --- | --- |
| Tylko O: „12:00”. | 12:00:00–12:00:59. |
| Tylko Z: „12:00”. | 11:59:30–12:00:29. |
| Oba zapisy dla tej samej czynności. | 12:00:00–12:00:29. |

**Zadanie:** czy wspólna etykieta pozwala potwierdzić terminowość? Czy wynik zmieni się, jeśli dodatkowe źródło potwierdzi, że doręczenie nastąpiło przed 12:00:01, z dokładnością do całej sekundy?

**Klucz:** dwa logi zawężają przedział, ale nie rozstrzygają terminu. W części wspólnej mieści się dokładna granica oraz 29 późniejszych sekund. Dodatkowy dowód pozostawia 12:00:00, czyli doręczenie w terminie. Nie przecinaj zakresów, jeśli logi dotyczą różnych czynności albo nie uzgodniono ich zegarów. To ćwiczenie z dokumentowania, nie reguła kliniczna.

Zobacz też: [Jedna wyświetlona minuta a dokładny termin](12_6_minuta_doreczenia_a_dokladna_granica.md).
