# Moduł 4.12 — Zaokrąglony kraniec może pozostawić dwie skale

**Fikcyjna karta dokumentacji.** Sekundy opisują znacznik w ćwiczeniu, a nie wynik oznaczenia ani próg kliniczny.

Skala S1 dopuszcza 15 albo 17 s, a S2 dopuszcza 14, 16 albo 18 s. Rejestr sprawdza, czy znacznik mieści się w przedziale **[15, U)**: 15 s jest dokładnym początkiem i należy do zakresu; rzeczywisty koniec U jest wyłączony. W wydruku pozostało „górna granica: 16 s”. Rejestr zaokrągla U do najbliższej całej sekundy, z połową w górę. Rozważ jako przykłady U = 15,8, 16,0 oraz 16,2 s.

| Dokładne U | Wartości dopuszczalne w S1 | Wartości dopuszczalne w S2 |
|---:|---|---|
| 15,8 s | 15 s | brak |
| 16,0 s | 15 s | brak: 16 s jest wyłączonym krańcem |
| 16,2 s | 15 s | 16 s |

## Pytania i klucz

1. **Czy etykieta „16 s” wystarcza do wybrania S1?** Nie. Każdy z trzech końców daje tę samą etykietę, lecz przy 16,2 s obie skale pozostają możliwe.
2. **Co wiadomo o S1 bez dokładnej wartości U?** Z podanej reguły wynika 15,5 ≤ U < 16,5. W całym tym zakresie 15 s należy do przedziału, a 17 s nie. S1 pozostaje możliwa.
3. **Jaki warunek rozstrzyga, czy S2 jest możliwa?** U musi być **ściśle większe niż 16 s**. Stwierdzenie „U jest co najmniej 16 s” nie wystarcza. Stwierdzenie „U nie przekracza 16 s” wyklucza S2 w tym modelu.
4. **Co zmieniłoby włączenie górnego krańca?** Dla dokładnego U = 16,0 s skala S2 także stałaby się możliwa. Sama etykieta nadal nie gwarantowałaby żadnej wartości U.

**Ocena odpowiedzi:** oddziel wartość widoczną, dokładną granicę i regułę włączenia. Nie zamieniaj zgodności skali z przedziałem w potwierdzenie, której skali użyto.

Zobacz też: [Te same liczby graniczne, różna reguła włączenia](4_12_granica_przedzialu_a_wybor_skali.md).
