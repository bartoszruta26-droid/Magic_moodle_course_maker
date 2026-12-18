# 7.5. Najwyższy wynik a utrzymanie wysiłku

[Wróć do programu kursu, rozdział 7.5](../course.md) · Czas: około 12 minut.

## Cel
W modelu siły mięśni oddechowych rozróżnisz najwyższą wartość chwilową od utrzymania zadanej wartości przez określony czas.

## Teoria
Najwyższa chwilowa wartość odpowiada na pytanie „jak wysoko sięgnął zapis?”. Utrzymanie obciążenia odpowiada na inne pytanie: „jak długo zapis pozostawał co najmniej na zadanym poziomie?”. Jedna liczba nie zastępuje drugiej. W ocenie mięśni oddechowych istnieją odrębne pomiary siły i wytrzymałości, a wynik zależy od metody i warunków pomiaru. Tu używamy wyłącznie symulatora, który zwraca jedną umowną wartość dla każdej kolejnej sekundy. Nie porównujemy ich z normą kliniczną.

## Przykład rozwiązany
W sześciu kolejnych sekundach zapis A wynosi **9, 8, 3, 3, 3, 3**. Jego szczyt to 9, a odczyt na umownym poziomie 6 lub wyżej trwał nieprzerwanie 2 sekundy. W zapisie B **7, 7, 7, 7, 7, 7** szczyt to 7, ale poziom 6 lub wyższy utrzymał się przez wszystkie 6 sekund tego zapisu. Nie wiemy, co stało się później.

## Praktyka samodzielna
Wartości odnoszą się do pełnych kolejnych sekund. Szukamy najdłuższego **nieprzerwanego** odcinka o wartości co najmniej 6.

| Zapis | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| C | 8 | 8 | 5 | 8 | 8 | 5 |
| D | 6 | 6 | 6 | 6 | 5 | 5 |
| E | 7 | 7 | brak | 7 | 7 | 5 |

1. Podaj szczyt i długość najdłuższego nieprzerwanego odcinka C i D.
2. Ile sekund na poziomie co najmniej 6 da się z całego bloku E **potwierdzić na podstawie zapisanych wartości**, nie wymagając ciągłości?
3. Czy można potwierdzić pięć **nieprzerwanych** sekund w E? Uzasadnij.

## Odpowiedzi z uzasadnieniem

1. **C: szczyt 8 i 2 sekundy bez przerwy; D: szczyt 6 i 4 sekundy bez przerwy.** Dwa odcinki C rozdziela wartość 5.
2. **Cztery odnotowane sekundy:** 1, 2, 4 i 5. Brak danych nie dodaje potwierdzonej sekundy.
3. **Nie.** Trzecia wartość mogła być zarówno poniżej 6, jak i na poziomie 6 lub wyższym. Możemy wskazać dwa potwierdzone odcinki po 2 sekundy, ale nie połączyć ich na podstawie nieznanej wartości.

Nie odtwarzaj ćwiczenia jako próby oddechowej. Nie podajemy techniki badania, wskazań, progów ani diagnozy. Źródło odrębnych pojęć pomiarowych: [ERS Statement on Respiratory Muscle Testing](https://publications.ersnet.org/content/erj/53/6/1801214).
