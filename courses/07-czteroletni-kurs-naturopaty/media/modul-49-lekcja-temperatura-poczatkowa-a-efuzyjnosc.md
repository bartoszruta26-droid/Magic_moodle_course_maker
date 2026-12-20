# Moduł 49. Ta sama temperatura nie oznacza tej samej temperatury styku

**Cel:** Z fikcyjnych danych obliczysz temperaturę styku dwóch materiałów w uproszczonym modelu krótkiego kontaktu.

Uzupełnienie [modułu 49](../course.md) i [lekcji o przewodności i dyfuzyjności](modul-49-lekcja-przewodnosc-a-dyfuzyjnosc.md). To ćwiczenie rachunkowe: bez ogrzewania przedmiotów, dotykania gorących powierzchni i zastosowań terapeutycznych.

## Teoria

Temperatura początkowa mówi, jak ciepły jest materiał przed zetknięciem. **Efuzyjność cieplna** opisuje, jak łatwo materiał wymienia ciepło na styku na początku kontaktu. Zależy zarówno od przewodności k, jak i od pojemności cieplnej jednostki objętości ρc: **e = √(kρc)**. W idealnym modelu dwóch grubych ciał, krótkiego czasu i doskonałego styku:

**Tₛ = (e₁T₁ + e₂T₂)/(e₁ + e₂).**

Większa efuzyjność przesuwa temperaturę styku bliżej temperatury początkowej tego materiału. Przy dłuższym kontakcie, cienkich warstwach albo słabym przyleganiu taki rachunek nie musi opisywać rzeczywistej powierzchni.

## Przykład rozwiązany

W fikcyjnych danych blok A ma 30°C i efuzyjność 4 w umownej skali. Dwa chłodniejsze bloki mają po 20°C: B ma efuzyjność 4, C ma 12. Dla A i B wychodzi **25°C**. Dla A i C wychodzi **(4 × 30 + 12 × 20)/16 = 22,5°C**. B i C zaczynały z tą samą temperaturą, ale temperatura ich styku z A jest różna.

## Zrób samodzielnie

Blok D ma 28°C i efuzyjność 3. Bloki E i F mają po 18°C, a ich efuzyjności wynoszą odpowiednio 2 i 7 w tej samej skali.

1. Oblicz temperaturę styku dla D–E i D–F.
2. W której parze temperatura styku jest bliższa 18°C? Wyjaśnij dlaczego.
3. Jeżeli oba bloki mają 18°C, czy różne efuzyjności same wywołają przepływ ciepła?

## Odpowiedź i uzasadnienie

1. **D–E: (3 × 28 + 2 × 18)/5 = 24°C. D–F: (3 × 28 + 7 × 18)/10 = 21°C.**
2. **D–F**, ponieważ blok F ma większą wagę w średniej, a jego początkowa temperatura to 18°C.
3. **Nie.** Bez różnicy temperatur nie ma napędzającej wymianę różnicy, a wzór daje 18°C niezależnie od wag.

Źródło: [Jain, wymiana ciepła i ograniczenia modelu kontaktu dwóch grubych ciał](https://www.sciencedirect.com/science/article/pii/S0017931022011899).
