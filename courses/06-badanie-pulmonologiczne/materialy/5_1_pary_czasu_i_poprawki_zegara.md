# Moduł 5.1 — Poprawkę zegara stosuj do odczytu, z którym ją zarejestrowano

**Fikcyjna karta dokumentacji.** Dziennik A na zegarze odniesienia pokazuje **08:11 UTC** po zaokrągleniu do pełnej minuty. Surowe sekundy zgodne z tą etykietą to **08:10:30–08:11:29**. Dziennik B pokazuje **08:10:00** po zaokrągleniu do najbliższych 30 s. W obu przypadkach połowę zaokrągla się w górę.

Ślad techniczny podaje trzy możliwe pary „surowy odczyt B i przypisana mu poprawka”. Są to kompletne alternatywy, a nie dwie niezależne listy. Poprawkę dodajemy do odczytu, żeby przejść na skalę A.

| Surowy odczyt B | Poprawka przypisana do tego odczytu | Czas po przeliczeniu | Zgodny z etykietą A? |
|---|---:|---|---|
| 08:10:08 | +25 s | 08:10:33 | Tak |
| 08:10:14 | +16 s | 08:10:30 | Tak |
| 08:10:10 | +19 s | 08:10:29 | Nie |

**Pytanie.** Czy z tych zapisów wolno wyprowadzić 08:10:39, dodając największą poprawkę do najpóźniejszego odczytu B? Czy możliwa jest każda sekunda pomiędzy 08:10:30 i 08:10:33?

**Klucz:** nie. Poprawka +25 s jest przypisana wyłącznie do odczytu 08:10:08. Zgodne są tylko 08:10:30 albo 08:10:33. Zgodność nie potwierdza jeszcze, że oba dzienniki opisują ten sam wpis.

Zobacz też: [Zaokrąglenie odczytu i błąd zegara to osobne warunki](5_1_zaokraglenie_z_niepewnym_zegarem.md).
