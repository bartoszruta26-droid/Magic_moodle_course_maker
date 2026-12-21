# Moduł 12.8. Wynik dodatni w dwóch populacjach

**Cel:** Z podanych częstości, czułości i swoistości obliczysz dodatnią wartość predykcyjną oraz wyjaśnisz, dlaczego nie jest ona stałą cechą testu.

## Teoria

Czułość to odsetek dodatnich wyników wśród przypadków, które mają szukaną cechę. Swoistość to odsetek ujemnych wyników wśród przypadków bez cechy. **Dodatnia wartość predykcyjna (PPV)** odpowiada na odwrotne pytanie: jaki odsetek wszystkich dodatnich wyników jest trafny? Mianownik obejmuje zatem zarówno prawdziwie, jak i fałszywie dodatnie wyniki.

## Rozwiązany przykład

W zbiorze 100 fikcyjnych rekordów 10 ma cechę odniesienia. Przy czułości 80% otrzymujemy 8 wyników prawdziwie dodatnich. Przy swoistości 90% wśród 90 rekordów bez cechy jest 9 wyników fałszywie dodatnich. Dodatnia wartość predykcyjna wynosi **8 ÷ (8 + 9) ≈ 47,1%**, a nie 80%.

## Zadanie (8 pkt)

Dwa zbiory syntetyczne mają po 200 rekordów. Cecha odniesienia występuje w 10 rekordach zbioru A i w 40 rekordach zbioru B. W obu zbiorach przyjmij czułość 80% i swoistość 90%.

1. Dla A wyznacz liczby wyników prawdziwie i fałszywie dodatnich. (2 pkt)
2. Dla B wyznacz te same dwie liczby. (2 pkt)
3. Oblicz PPV w obu zbiorach. Podaj ułamki lub wartości procentowe. (2 pkt)
4. Wyjaśnij różnicę w PPV mimo niezmienionej czułości i swoistości. Czy PPV ze zbioru B można bez sprawdzenia przenieść do A? (2 pkt)

Liczby dotyczą rekordów szkoleniowych, nie konkretnego testu medycznego ani decyzji o pacjencie.

Źródło: [Altman i Bland, Diagnostic tests 2: Predictive values](https://www.bmj.com/content/309/6947/102.1).
