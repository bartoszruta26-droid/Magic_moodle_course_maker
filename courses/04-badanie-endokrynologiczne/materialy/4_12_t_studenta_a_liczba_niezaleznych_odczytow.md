# 4.12. Taki sam błąd standardowy, różne przedziały dla średniej

**Cel:** dobierzesz współczynnik z rozkładu t do liczby niezależnych odczytów i pokażesz, dlaczego sam błąd standardowy nie wystarcza do wyznaczenia przedziału.

## Teoria

W prostym zadaniu z niezależnymi odczytami z jednego rozkładu normalnego, gdy odchylenie populacji jest nieznane, szacujemy błąd standardowy średniej jako s/√n. Dwustronny 95-procentowy przedział ufności dla średniej ma postać: **średnia ± t × błąd standardowy**. Współczynnik t odczytujemy z kolumny 0,975 i wiersza n−1. Przy małej próbie jest większy niż przy dużej, bo odchylenie szacowane na podstawie małej liczby odczytów jest mniej pewne. Nie jest to przepis na dowolny budżet niepewności laboratoryjnej.

## Rozwiązany przykład

W dwóch fikcyjnych seriach średnia to 10,00, a błąd standardowy 0,20. Seria A obejmuje 5 niezależnych odczytów, więc t ≈ 2,776, a połowa szerokości wynosi 0,5552. Seria B obejmuje 25 odczytów, więc t ≈ 2,064, a połowa szerokości wynosi 0,4128. Po zaokrągleniu otrzymujemy odpowiednio 9,445–10,555 oraz 9,587–10,413. To przedziały dla średniej, nie zakres przyszłych pojedynczych odczytów.

## Samodzielna praktyka

Arkusz C podaje średnią 20,00 i błąd standardowy 0,30 z 4 niezależnych odczytów. Arkusz D podaje te same wartości z 16 niezależnych odczytów. Użyj współczynników t dla 3 i 15 stopni swobody: 3,182 i 2,131. Oblicz oba przedziały i wskaż, co się zmieni, jeśli cztery wiersze z C okażą się kopiami jednego odczytu.

## Odpowiedź i uzasadnienie

C: 20,00 ± 0,9546, czyli około 19,045–20,955. D: 20,00 ± 0,6393, czyli około 19,361–20,639. Jeśli w C cztery wiersze są kopiami, nie ma czterech niezależnych odczytów. Nie wolno użyć n = 4 i nie można oszacować odchylenia z jednego odczytu tą metodą. Najpierw trzeba wyjaśnić pochodzenie wierszy. Te liczby nie są zakresem referencyjnym ani granicą decyzji klinicznej.

Źródła: [NIST, Confidence Limits for the Mean](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm) i [tablica rozkładu t](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm). Dane są fikcyjne.
