# Ocenianie w Moodle — przeliczenie punktów nie zachowuje decyzji po zmianie progu

**Karta dla prowadzących.** To fikcyjna rubryka, a nie domyślne zachowanie Moodle. Wersja R1 ma maksimum 20 pkt i próg **65%**; R2 ma maksimum 25 pkt i próg **75%**. Zalicza wynik co najmniej równy progowi. Założono proporcjonalne przeliczenie bez ponownej oceny punktów składowych.

| Wynik w R1 | Wynik po przeliczeniu R2 | Procent | Decyzja R1 | Decyzja R2 |
|---|---|---:|---|---|
| 13/20 | 16,25/25 | 65% | Zaliczenie | Brak zaliczenia |
| 14/20 | 17,50/25 | 70% | Zaliczenie | Brak zaliczenia |
| 15/20 | 18,75/25 | 75% | Zaliczenie | Zaliczenie |

**Zadanie:** czy po samym zwiększeniu maksimum do 25 pkt zmieniłaby się decyzja w drugim wierszu, gdyby próg nadal wynosił 65%? Co zrobić, jeśli raport ma jedną rubrykę „zaliczono”, ale nie podaje, którą wersję progu należy stosować?

**Klucz:** przy zachowaniu 65% decyzja się nie zmienia. Zmianę powoduje podwyższenie progu, nie wzrost mianownika. Bez podstawy wyboru rubryki trzeba zapisać osobne decyzje dla R1 i R2, nie przenosić statusu automatycznie i nie nadpisywać statusu historycznego.

Zobacz też: [Ta sama próba, inne maksimum punktów](moodle-ta-sama-proba-a-inne-maksimum.md).
