# Zadanie oceniane: 06:00 na ekranie a sześć minut od startu

**Moduł 4.7:** [Próby wysiłkowe i testy funkcjonalne](../../4_7_proby_wysilkowe_i_testy_funkcjonalne.md). **Cel:** zestawić dwa zapisy czasu i rozpoznać, kiedy dystans dotyczy rzeczywistego sześciominutowego okna. Czas: 10 minut. Maksymalnie: 8 pkt.

## Teoria i przykład

W teście sześciominutowego marszu (6MWT) krótki postój nie zatrzymuje zegara próby. Sześć minut dotyczy czasu od startu, a nie sumy czasu w ruchu. Przykład: mija 360 s od startu, w tym 35 s postoju. Czas w ruchu wynosi 325 s, ale dystansu nie przelicza się z 325 s na 360 s. Został już zebrany w całym sześciominutowym oknie.

## Zadanie

Poniżej są trzy fikcyjne karty. Zegar niezależny nie był nigdy zatrzymywany i we wszystkich kartach zaczął od zera. Każda karta podaje dystans w chwili zakończenia zapisu. Nie ma pośrednich odczytów dystansu.

| Karta | Start | Koniec według niezależnego zegara | Zegar przyrządu przy końcu | Dystans przy końcu | Stan zapisu |
| --- | --- | --- | --- | --- | --- |
| A | 00:00 | 06:00 | 06:00 | 330 m | Jeden postój 02:10–02:50; zegar przyrządu biegł |
| B | 00:00 | 06:40 | 06:00 | 370 m | Postój 02:10–02:50; zegar przyrządu zatrzymano na czas postoju |
| C | 00:00 | 05:20 | 05:20 | 300 m | Próbę zakończono, a przyczyny nie podano |

1. Oblicz w sekundach czas od startu do końca A i B. Podaj także czas postoju i czas w ruchu w A.
2. Który dystans z A i B odpowiada rzeczywistemu pełnemu sześciominutowemu oknu? Uzasadnij odpowiedź mimo identycznego napisu „06:00”.
3. Czy z podanych danych da się odzyskać dystans B dokładnie po rzeczywistych sześciu minutach? Wskaż jeden konkretny odczyt, który pozwoliłby to zrobić.
4. Napisz krótką notatkę o C: podaj dystans i czas, zaznacz brak przyczyny zakończenia i nie przypisuj mu przyczyny klinicznej.

[Standard techniczny ERS/ATS, część o przebiegu i zapisie 6MWT](https://publications.ersnet.org/content/erj/44/6/1428/). To ćwiczenie papierowe, nie instrukcja samodzielnego przeprowadzania próby.
