# Moduł 1.3. Ten sam przepływ, inne ciśnienie pomiędzy odcinkami

**Cel:** wyliczyć ciśnienie w punkcie pomiędzy dwoma oporami i wyjaśnić, dlaczego same pomiary na końcach go nie wyznaczają.

## Teoria

W prostym modelu dwóch sztywnych odcinków połączonych szeregowo, bez odgałęzienia, wycieku i gromadzenia płynu, ustalony przepływ Q jest taki sam w obu. Przy liniowym oporze spadek ciśnienia na odcinku to Q × R. Spadki się sumują, więc przestawienie odcinków nie zmieni sumy oporów ani przepływu przy tych samych ciśnieniach na końcach. Zmienić się może ciśnienie w miejscu połączenia, ponieważ znajduje się ono za innym pierwszym oporem.

W ćwiczeniu wszystkie czujniki mają to samo zero. To model stanowiska dydaktycznego, nie instrukcja pomiaru u osoby ani opis zmiennego przepływu w drogach oddechowych.

## Rozwiązany przykład

Na wejściu jest 12 Pa, na wyjściu 0 Pa. Dwa odcinki mają opory 2 i 4 Pa·s/L. Przepływ wynosi 12/(2 + 4) = **2 L/s**. Za odcinkiem o oporze 2 ciśnienie wynosi 12 − 2 × 2 = **8 Pa**. Po zamianie kolejności za pierwszym odcinkiem jest 12 − 2 × 4 = **4 Pa**. Czujniki na końcach i przepływomierz nie odróżnią tych dwóch układów.

## Zadanie samodzielne

Teraz czujniki na wejściu i wyjściu wskazują odpowiednio **20 Pa i 5 Pa**. Opory dwóch odcinków to 1 i 4 Pa·s/L. Oblicz przepływ oraz ciśnienie w miejscu połączenia w obu ustawieniach: najpierw opór 1 albo najpierw opór 4. Jeżeli sprawdzony czujnik w połączeniu wskazuje 8 Pa, który układ pasuje do modelu? Czy samo Q wystarczyłoby do tego rozróżnienia?

## Odpowiedź i uzasadnienie

- Przepływ: (20 − 5)/(1 + 4) = **3 L/s** w obu ustawieniach.
- Przy oporze 1 na początku: 20 − 3 × 1 = **17 Pa**.
- Przy oporze 4 na początku: 20 − 3 × 4 = **8 Pa**.

Odczyt 8 Pa pasuje w tym modelu do większego oporu na początku. Sam przepływ nie pozwala ustalić kolejności. Gdy warunki modelu lub wspólne zero nie są potwierdzone, taki odczyt nie jest samodzielnym dowodem na położenie oporu.

Źródło zależności dla liniowego oporu przepływu: [OpenStax, University Physics, §14.7](https://openstax.org/books/university-physics-volume-1/pages/14-7-viscosity-and-turbulence).
