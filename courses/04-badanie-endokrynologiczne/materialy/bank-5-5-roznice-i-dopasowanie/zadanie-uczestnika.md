# Zadanie oceniane 5.5. Różnica sygnału czy niedopasowanie obrazu?

**Cel:** obliczysz różnice w dwóch papierowych wierszach i odróżnisz wzór powstający na przesuniętej krawędzi od różnicy pozostającej po dopasowaniu znacznika.

## Teoria

Obraz różnicowy zestawia odpowiadające sobie miejsca. Jeżeli w drugim obrazie kontur jest przesunięty, odejmowanie komórek o tych samych numerach może pokazać dodatnią i ujemną różnicę po przeciwnych stronach konturu, chociaż jego sygnał się nie zmienił. W papierowej siatce wolno porównywać pozycje po dopasowaniu według wyraźnego wspólnego znacznika. To uproszczenie, nie metoda dopasowania obrazów klinicznych.

## Rozwiązany przykład

Wiersz pierwszy: **0, 4, 4, 0, 0**. Wiersz drugi: **0, 0, 4, 4, 0**. Odejmując pierwszy od drugiego w tych samych kolumnach, dostajesz **0, −4, 0, +4, 0**. Po potwierdzonym na kartce przesunięciu drugiego w lewo o jedną komórkę wiersze odpowiadają sobie; na wspólnych czterech pozycjach różnica znika.

## Samodzielne zadanie (8 pkt)

Wiersz odniesienia to **0, 6, 6, 0, 0**. Zapis B bez dopasowania to **0, 0, 6, 6, 0**. Zapis C bez dopasowania to **0, 0, 8, 8, 0**. Niezależny znacznik na obu kartkach potwierdza w tym ćwiczeniu przesunięcie B i C o jedną kolumnę w prawo. Porównuj po dopasowaniu wyłącznie wspólne cztery pozycje.

1. Oblicz pięć różnic B minus odniesienie przed dopasowaniem.
2. Przesuń B i C w lewo zgodnie ze znacznikiem. Wypisz po cztery różnice względem odniesienia.
3. Wyjaśnij wynik B i C, nie stawiając przyczyny. Jak zmieniłby się wniosek, gdyby brakowało wspólnego znacznika?

- [Program kursu: rozdział 5.5](../../course.md#55-rezonans-magnetyczny-mri-w-diagnostyce-endokrynologicznej)
- [American College of Radiology: niedopasowanie krawędzi na obrazach różnicowych MRI](https://accreditationsupport.acr.org/support/solutions/articles/11000061017-clinical-image-testing-mri-revised-1-23-2025-)
