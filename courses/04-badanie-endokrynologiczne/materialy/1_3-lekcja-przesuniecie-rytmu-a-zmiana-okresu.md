# 1.3. Przesunięty szczyt czy inna długość cyklu?

**Cel:** z kolejnych znaczników czasu odróżnij stałe przesunięcie dwóch rytmów od różnicy długości ich cykli.

## Teoria

Sygnały związane z regulacją hormonalną mogą zmieniać się rytmicznie. Na modelowej krzywej **okres** to odstęp między dwiema kolejnymi powtórkami tego samego fragmentu, np. między sąsiednimi szczytami. **Pora szczytu** mówi, kiedy przypada maksimum względem wybranego zegara. Rytm można przesunąć o kilka godzin bez zmiany okresu. Jeśli jednak dwa rytmy mają różne okresy, odstęp między odpowiadającymi sobie szczytami może się stopniowo zmieniać. W poniższej makiecie znamy wszystkie kolejne szczyty; nie wnioskujemy o rzeczywistym rytmie z rzadkich odczytów.

## Rozwiązany przykład

W modelu A maksimum przypada przez trzy dni o 06:00, w modelu B przez trzy dni o 08:00. W obu okres między sąsiednimi szczytami wynosi 24 h. B jest stale przesunięty o 2 h względem A. Różnica pory nie oznacza tu różnicy okresu.

## Zadanie

W tabeli podano całe dni i wszystkie szczyty na nieruchomym zegarze modelowym. Doba ma 24 h.

| Sygnał | Dzień 1 | Dzień 2 | Dzień 3 |
|---|---|---|---|
| C | 20:00 | 20:00 | 20:00 |
| D | 21:00 | 22:00 | 23:00 |
| E | 22:00 | 22:00 | 22:00 |

1. Oblicz oba odstępy między szczytami dla każdego sygnału.
2. Który sygnał ma względem C stałe przesunięcie, a przy którym różnica narasta?
3. Czy z samego odczytu pierwszego dnia można było odróżnić przesunięcie od innego okresu?

## Odpowiedź i uzasadnienie

C i E mają po **24 h** między szczytami, D ma po **25 h**. E jest stale o 2 h później od C. D jest później od C kolejno o 1, 2 i 3 h, więc odstęp narasta. Jedna para czasów z pierwszego dnia pokazuje tylko różnicę położenia szczytów tego dnia, a nie długość cyklu; do obliczenia okresu potrzebny jest co najmniej kolejny szczyt w każdej serii.

Źródło pojęć: [Refinetti i wsp., Procedures for numerical analysis of circadian rhythms](https://pmc.ncbi.nlm.nih.gov/articles/PMC3663600/). To papierowe sygnały, bez wskazówek dotyczących pory badania, leczenia lub rozpoznania.
