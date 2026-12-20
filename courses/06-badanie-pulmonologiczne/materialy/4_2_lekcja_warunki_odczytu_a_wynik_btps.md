# Lekcja 4.2. Warunki odczytu a wynik raportowany w BTPS

**Cel:** Na fikcyjnych liczbach rozróżnisz odczyt przed przeliczeniem i wynik w warunkach BTPS, a następnie wskażesz, kiedy wspólny mnożnik znosi się w ilorazie.

Uzupełnienie [modułu 4.2](../course.md) i [lekcji o ilorazie raportowanych wartości](4_2_lekcja_iloraz_wartosci_raportowanych.md). Podane mnożniki są umowne i nie służą do poprawiania prawdziwych wyników ani ustawiania urządzeń.

## Teoria

Według standardu ATS/ERS wyniki spirometrii raportuje się w warunkach BTPS: temperatury ciała, otaczającego ciśnienia barometrycznego i nasycenia parą wodną. Wynik w tych warunkach nie jest dodatkowym pomiarem. Otrzymuje się go przez odpowiednie uwzględnienie warunków pomiaru, zgodnie z działaniem urządzenia i procedurą laboratorium. Drugie przeliczenie już przygotowanego wyniku byłoby podwójną korektą.

W naszym uproszczonym modelu mnożymy FEV₁ i FVC tej samej próby przez jeden fikcyjny współczynnik k. Wartości w litrach się zmieniają, ale **(k × FEV₁)/(k × FVC) = FEV₁/FVC**. Wyrównanie ilorazu nie potwierdza prawidłowej jakości próby ani poprawności przeliczenia obu objętości.

## Przykład rozwiązany

Fikcyjna próba ma surowe FEV₁ = 2,40 l i FVC = 3,00 l. Przy założonym k = 1,10 wartości raportowane to **2,64 l** i **3,30 l**. W obu zapisach iloraz wynosi **0,80**. Zmieszanie raportowanego FEV₁ z surową FVC dałoby 2,64/3,00 = 0,88, czyli inny wynik bez zmiany samej próby.

## Zrób samodzielnie

W drugim przykładzie odczyt surowy to FEV₁ = 1,50 l, FVC = 2,50 l, a umowny mnożnik wynosi 1,08.

1. Oblicz obie wartości raportowane i stosunek. Porównaj z ilorazem surowych objętości.
2. Przez pomyłkę do arkusza przepisano raportowane FEV₁, ale surową FVC. Oblicz otrzymany iloraz i wskaż problem.
3. Na raporcie trzeciej próby nie oznaczono, czy objętości są już w warunkach BTPS. Czy można użyć 1,08 jeszcze raz?

## Odpowiedź i uzasadnienie

1. **1,62 l**, **2,70 l**, iloraz **0,60**. Surowe 1,50/2,50 także daje 0,60, bo zastosowano ten sam mnożnik.
2. **1,62/2,50 = 0,648**, czyli **64,8%** zamiast 60%. W ilorazie użyto objętości z dwóch różnych warunków zapisu.
3. **Nie.** Najpierw należy ustalić warunki raportowania w źródle. Nie przenosimy umownego współczynnika między próbami, nie korygujemy wyniku ponownie i nie wyciągamy z tego ćwiczenia rozpoznania.

**Źródło:** [ATS/ERS, Standardization of Spirometry 2019 Update, sekcja BTPS Adjustment](https://academic.oup.com/ajrccm/article/200/8/e70/8497012).
