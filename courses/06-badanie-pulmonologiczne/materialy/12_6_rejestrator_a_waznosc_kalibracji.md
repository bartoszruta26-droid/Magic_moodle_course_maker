# Moduł 12.6 — Znany rejestrator, niepewna ważność kalibracji

**Fikcyjna karta dokumentacji.** Doręczenie raportu jest potwierdzone na osi odniesienia o 12:00:20. Potwierdzenie techniczne ma odczyt 12:01:10 i na pewno pochodzi z rejestratora B. Zewnętrzny rejestr podaje poprawkę −40 s dla pierwszej sesji B i −25 s dla drugiej. Odczyt lokalny sam nie pozwala ustalić sesji: po ponownym uruchomieniu mógł się powtórzyć.

| Co wiemy o sesji potwierdzenia? | Co wolno zapisać? |
|---|---|
| Identyfikator sesji wskazuje pierwszą i reguła ją obejmuje. | 12:00:30, czyli 10 s po doręczeniu. |
| Wiemy, że obie sesje wyczerpują możliwości, ale nie znamy właściwej. | 12:00:30 lub 12:00:45, czyli 10 s lub 25 s. |
| Potwierdzono sesję po ponownym uruchomieniu, której nie obejmuje żadna z dwóch reguł. | Nie wyznaczamy odstępu z tych reguł. Nie przyjmujemy poprawki 0 s. |

**Pytanie.** Czy wystarczy, że wpis i certyfikat mają ten sam numer rejestratora?

**Klucz:** nie. Trzeba także sprawdzić, czy kalibracja obejmuje sesję tego odczytu. Brak danych o sesji i potwierdzony brak reguły to różne sytuacje. Odstęp do potwierdzenia technicznego nadal nie jest czasem przeczytania raportu.

Zobacz też: [Poprawka przypisana do rejestratora, nie do raportu](12_6_zakres_poprawki_a_rejestrator.md).
