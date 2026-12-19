# Moduł 47. Moc elektryczna: pomnóż pary odczytów, zanim obliczysz średnią

[Wróć do programu](../course.md) · Rok II, semestr IV · około 15 minut  
Punkt wyjścia: [Co jest wspólne w obwodzie?](modul-47-lekcja-co-jest-wspolne-w-obwodzie.md)

## Cel

Z fikcyjnej tabeli obliczysz energię i średnią moc odbiornika, zachowując pary napięcia i prądu z tego samego odcinka czasu.

## Teoria

Moc mówi, jak szybko odbiornik pobiera energię. Jeżeli w danym odcinku napięcie **U** i prąd **I** są stałe, moc wynosi **P = U × I**. Wat to dżul na sekundę. Energię danego odcinka obliczysz jako **P × czas odcinka**. Średnia moc całego zapisu to **suma energii ÷ łączny czas**.

Mnożenie średniego napięcia przez średni prąd gubi informację o tym, które odczyty wystąpiły razem. W tabeli najpierw licz moc w każdym wierszu, potem energię tego wiersza, a na końcu średnią moc. Możesz narysować wykres mocy: każdy odcinek jest prostokątem o wysokości w watach i szerokości w sekundach, a jego pole odpowiada energii w dżulach.

## Rozwiązany przykład

| Odcinek fikcyjnego zapisu | Czas | Napięcie | Prąd | Moc | Energia |
|---|---:|---:|---:|---:|---:|
| A | 4 s | 3 V | 0,5 A | 1,5 W | 6 J |
| B | 4 s | 1 V | 1,5 A | 1,5 W | 6 J |

Odbiornik pobrał **12 J** w **8 s**. Średnia moc to **1,5 W**. Średnie napięcie wynosi 2 V, a średni prąd 1 A, ale iloczyn tych średnich daje 2 W. To nie jest poprawny wynik: w żadnym z odcinków para 2 V i 1 A nie wystąpiła.

## Zadanie do samodzielnego wykonania

| Odcinek fikcyjnego zapisu | Czas | Napięcie | Prąd |
|---|---:|---:|---:|
| C | 2 s | 4 V | 0,5 A |
| D | 6 s | 2 V | 1 A |

1. Uzupełnij moc i energię obu odcinków. Narysuj ich prostokąty na papierze.
2. Oblicz energię całkowitą i średnią moc.
3. Czy odcinki dostarczyły tej samej energii, skoro mają tę samą moc? Wyjaśnij różnicę w jednym zdaniu.

## Odpowiedź i uzasadnienie

1. C: **2 W i 4 J**. D: **2 W i 12 J**. Prostokąty mają tę samą wysokość, ale D jest trzy razy szerszy.
2. Razem **16 J** w **8 s**. Średnia moc to **2 W**.
3. Nie. Odbiornik pobierał energię w tym samym tempie, ale D trwał trzy razy dłużej i dostarczył trzy razy więcej energii.

To ćwiczenie rachunkowe z fikcyjnym odbiornikiem. Nie jest instrukcją podłączania układu, doboru parametrów aparatury ani wykonywania zabiegu.

Źródło: [OpenStax, University Physics Volume 2, §9.5 Electrical Energy and Power](https://openstax.org/books/university-physics-volume-2/pages/9-5-electrical-energy-and-power).
