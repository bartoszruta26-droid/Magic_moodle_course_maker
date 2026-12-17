# Moduł 5.11 — Co zmienia dopuszczenie tej samej minuty na krańcu okna?

**Fikcyjna karta dokumentacji obrazowania, bez wskazań klinicznych.** Na zegarze stanowiska punkty A i B zapisano o 09:00 i 09:12. Zegar jest poprawny albo wyprzedza o godzinę; wtedy prawdziwe etykiety A i B to 08:00 i 08:12. Niezależny rejestr umieszcza punkt K w przedziale **08:12–09:00**, wliczając oba końce. Model porównuje wyłącznie etykiety pełnych minut.

## Zadanie

Porównaj cztery reguły dotyczące kolejności K względem A i B. Podaj zgodne minuty dla obu konfiguracji zegara. Czy ogólne dopuszczenie „tej samej minuty na jednym z krańców” pozwala wybrać konfigurację?

## Klucz

| Dopuszczone krańce umownego okna A–B | Zegar poprawny | Zegar wyprzedza o godzinę |
|---|---|---|
| Żaden: A < K < B | Brak | Brak |
| Tylko krańcowa minuta A: A ≤ K < B | 09:00 | Brak |
| Tylko krańcowa minuta B: A < K ≤ B | Brak | 08:12 |
| Oba: A ≤ K ≤ B | 09:00 | 08:12 |

Jeśli relacja mówi tylko „jeden kraniec jest dopuszczalny”, ale nie wskazuje który, obie konfiguracje pozostają możliwe. Wybrany kraniec pozwala rozstrzygnąć konfigurację w tym modelu, lecz **identyczna etykieta minuty nie dowodzi równoczesności co do sekundy**. Odstęp A→B pozostaje 12 minut w obu konfiguracjach.

**Ocena odpowiedzi:** wskaż, który kraniec przywraca każdy wariant, i uzasadnij, dlaczego dopuszczenie krańców nie zmienia odstępu A–B.

Zobacz też: [Niezależny punkt kontrolny bez dokładnej godziny](5_11_niepewny_czas_niezaleznego_punktu.md).
