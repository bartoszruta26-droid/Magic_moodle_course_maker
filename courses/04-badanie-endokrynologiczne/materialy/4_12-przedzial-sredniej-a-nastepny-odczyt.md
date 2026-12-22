# 4.12 · Przedział dla średniej a przedział dla następnego odczytu

**Cel:** wybierzesz inny przedział do szacowania średniej procesu i inny do przewidywania jednego kolejnego wyniku.

## Teoria

Przedział ufności dla średniej odpowiada na pytanie o średnią w opisywanym modelu. Przedział predykcji odpowiada na pytanie o pojedynczy przyszły odczyt. Obejmuje zarówno niepewność oszacowania średniej, jak i zmienność kolejnego odczytu, dlatego w poniższym modelu jest szerszy. Nie jest jednak zakresem referencyjnym dla pacjentów ani granicą decyzji klinicznej.

Dla niezależnych odczytów z tej samej stabilnej populacji o rozkładzie normalnym, przy nieznanym odchyleniu, oba przedziały są symetryczne wokół średniej `x̄`. Ich połowy szerokości to:

- dla średniej: `t × s / √n`;
- dla jednego nowego odczytu: `t × s × √(1 + 1/n)`.

Współczynnik `t` zależy od wybranego poziomu i liczebności, `s` oznacza odchylenie standardowe odczytów, a `n` ich liczbę.

## Rozwiązany przykład

W fikcyjnej karcie kontroli jest 9 niezależnych odczytów, średnia 20 i `s = 3` w jednostkach umownych. Przyjmij dla 95% `t = 2,306`. Przedział dla średniej to około 17,69–22,31. Przedział przewidywania jednego odczytu to około 12,71–27,29. Wynik 25 wypada poza pierwszym, lecz mieści się w drugim. Nie przeczy to oszacowaniu średniej: liczba 25 jest odczytem, nie nową średnią procesu.

## Zadanie

Karta B zawiera 4 niezależne odczyty ze stabilnego modelu, średnią 30 i `s = 2`. Dla 95% użyj `t = 3,182`.

1. Wyznacz oba przedziały.
2. W którym mieści się pojedynczy kolejny odczyt 35?
3. Czy można użyć tej samej predykcji, jeżeli kolejny odczyt jest z innej metody, której zmienności nie opisuje karta B?

## Odpowiedź i uzasadnienie

1. Dla średniej: `30 ± 3,182`, czyli około 26,82–33,18. Dla jednego nowego odczytu: `30 ± 3,182 × 2 × √1,25`, czyli około 22,88–37,12.
2. 35 mieści się w przedziale predykcji, nie w węższym przedziale dla średniej. Ocena pojedynczego odczytu według przedziału dla średniej pomyliłaby dwa pytania.
3. Nie bez dodatkowej weryfikacji. Przedział wykorzystuje model tej samej populacji odczytów; zmiana metody może zmienić średnią lub zmienność.

Źródła: [NIST, przedział predykcji dla przyszłej obserwacji](https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/predlimi.htm) oraz [NIST, przedział ufności dla średniej](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm). Przykłady nie są wynikami pacjenta i nie ustalają kryteriów kontroli laboratoryjnej.
