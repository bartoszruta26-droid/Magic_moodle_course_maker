# Moduł 10. Kondensatory: ten sam ładunek czy to samo napięcie?

Rok I · Biofizyka i bioelektryczność organizmu · 10 minut  
[Wróć do programu](../course.md) · [Przypomnij sobie schematy obwodów](modul-10-lekcja-obwod-szeregowy-a-rownolegly.md)

**Cel:** obliczysz pojemność zastępczą dwóch idealnych kondensatorów i wskażesz, co jest wspólne w każdym z połączeń.

## Teoria

Dla kondensatora wielkość ładunku na okładce wynosi **Q = C × U**. W szeregu idealnych, początkowo nienaładowanych kondensatorów o odizolowanym węźle pośrednim wartości ładunku na każdym są równe, a napięcia się dodają. Dlatego `1/Cz = 1/C₁ + 1/C₂`. Równolegle wspólne jest napięcie, a ładunki się dodają: `Cz = C₁ + C₂`. Nie przenoś tu przepisu na dodawanie oporów z lekcji o opornikach.

## Przykład rozwiązany

Na papierowym schemacie masz **2 µF** i **6 µF**, a całkowite napięcie wynosi **4 V**. Szeregowo pojemność zastępcza to **1,5 µF**. Każdy kondensator ma ładunek o wartości **6 µC**, więc napięcia to **3 V** i **1 V**. Równolegle pojemność zastępcza to **8 µF**, oba napięcia wynoszą **4 V**, a ładunki to **8 µC** i **24 µC**.

## Zrób samodzielnie

Narysuj dwa schematy dla **3 µF** i **6 µF** oraz fikcyjnego napięcia całkowitego **6 V**. W pierwszym kondensatory są w szeregu, w drugim równolegle. Dla obu podaj pojemność zastępczą, napięcie na każdym kondensatorze i ładunek na jednej okładce każdego, jako wartość bez znaku. Przy którym połączeniu kondensator o mniejszej pojemności ma większe napięcie?

**Odpowiedź:** Szeregowo: **2 µF**, po **12 µC**, napięcia **4 V** na 3 µF i **2 V** na 6 µF. Równolegle: **9 µF**, po **6 V**, ładunki **18 µC** i **36 µC**. Większe napięcie na mniejszej pojemności pojawia się w szeregu: dla tego samego Q zależność `U = Q/C` daje większe U przy mniejszym C.

To wyłącznie ćwiczenie rachunkowe, bez budowy obwodu lub użycia na ciele. Źródło: [OpenStax, University Physics, §8.2: Capacitors in Series and in Parallel](https://openstax.org/books/university-physics-volume-2/pages/8-2-capacitors-in-series-and-in-parallel).
