# 4.1. Średnia reszt a dopasowanie kalibracji

**Cel:** obliczyć reszty i ocenić, czy ich rozkład sugeruje niedopasowanie, nawet gdy średnia jest bliska zeru. Dane są fikcyjne; nie dotyczą pacjenta ani konkretnego analizatora.

## Teoria i rozwiązany przykład

Reszta to sygnał obserwowany minus sygnał przewidziany przez model. Oba sygnały i reszta mają tę samą jednostkę. Reszta dodatnia oznacza, że model zaniżył sygnał; ujemna, że go zawyżył. Przykład: model przewiduje 23 jednostki, a odczyt wynosi 21. Reszta to −2; model zawyżył odczyt o 2 jednostki.

## Zadanie (8 pkt)

Model przewiduje sygnał 12, 22, 32 i 42 jednostki dla czterech kolejnych poziomów wzorca. Dwie fikcyjne plansze walidacyjne dały takie odczyty:

| Poziom wzorca | Sygnał modelu | Odczyt A | Odczyt B |
|---|---:|---:|---:|
| 1 | 12 | 14 | 10 |
| 2 | 22 | 20 | 24 |
| 3 | 32 | 30 | 30 |
| 4 | 42 | 44 | 44 |

1. Oblicz cztery reszty dla każdej planszy, zachowując znaki (4 pkt).
2. Oblicz średnią reszt dla każdej planszy. Czy same średnie pozwalają odróżnić plansze? (2 pkt)
3. W której planszy model zaniża sygnał na obu krańcach i zawyża go na obu poziomach środkowych? Wyjaśnij, dlaczego warto sprawdzić dopasowanie w całym przedziale, zamiast uznać model za zweryfikowany na podstawie średniej (2 pkt).
