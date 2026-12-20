# Lekcja 4.1. Odchylenie pojedynczych pomiarów a granica różnicy dwóch wyników

**Cel:** Z fikcyjnego odchylenia standardowego powtarzalności obliczysz przybliżoną granicę dla pary i odróżnisz ją od samego odchylenia oraz od granicy decyzji klinicznej.

Uzupełnienie [modułu 4.1](../course.md) i [lekcji o zmienności między dniami](4_1_lekcja_powtarzalnosc_a_zmiennosc_miedzy_dniami.md). Tylko rachunki na fikcyjnych danych.

## Teoria

Odchylenie standardowe powtarzalności **sᵣ** opisuje typowy rozrzut pojedynczego wyniku uzyskanego w warunkach powtarzalności. Kiedy odejmujemy dwa niezależne wyniki o tym samym rozrzucie, oba wnoszą zmienność. Odchylenie standardowe ich różnicy wynosi **√2 × sᵣ**. Dla przybliżonej granicy dwustronnej około 95%, przy dużej liczbie stopni swobody i założeniach modelu, stosuje się **r ≈ 2,8 × sᵣ**. Przy mniejszej liczbie stopni swobody używa się właściwego współczynnika t zamiast przybliżenia.

Z granicą porównujemy **bezwzględną różnicę** dwóch wyników w tych samych warunkach. Nie jest to kryterium rozpoznania ani dowód trafności obu wyników. Zmiana dnia, urządzenia lub metody może wymagać innej oceny precyzji.

## Przykład rozwiązany

Załóżmy sᵣ = 2 jednostki. Przybliżona granica pary to **2,8 × 2 = 5,6**. Wyniki 40 i 44 różnią się o 4: więcej niż pojedyncze sᵣ, ale mniej niż granica dla pary. Z tego rachunku nie wynika, że którykolwiek z odczytów zgadza się z prawdziwą wartością.

## Zrób samodzielnie

W drugiej fikcyjnej karcie sᵣ = 1,5 jednostki. Załóż odpowiednie warunki powtarzalności dla par A i B.

| Para | Pierwszy wynik | Drugi wynik | Warunki |
| --- | ---: | ---: | --- |
| A | 30 | 34 | te same |
| B | 30 | 35 | te same |
| C | 30 | 35 | różne dni |

1. Oblicz przybliżoną granicę r.
2. Porównaj bezwzględne różnice par A i B z r.
3. Czy można tak samo rozstrzygnąć parę C bez dodatkowych informacji? Czy przekroczenie r dowodzi zmiany stanu pacjenta?

## Odpowiedź i uzasadnienie

1. **r ≈ 2,8 × 1,5 = 4,2 jednostki.**
2. **A: 4, poniżej granicy. B: 5, powyżej granicy.** Odwrócenie porządku dwóch odczytów nie zmienia tej oceny.
3. **Nie.** Dla C nie ustalono zgodności z warunkami, dla których oszacowano sᵣ. Przekroczenie granicy jest informacją o wyniku w modelu pomiarowym, nie rozpoznaniem ani dowodem zmiany klinicznej.

Źródło: [Eurachem, The Fitness for Purpose of Analytical Methods, §5.7.4 Precision limits](https://www.eurachem.org/images/stories/Guides/pdf/MV_guide_3rd_ed_V1_EN.pdf#page=55).
