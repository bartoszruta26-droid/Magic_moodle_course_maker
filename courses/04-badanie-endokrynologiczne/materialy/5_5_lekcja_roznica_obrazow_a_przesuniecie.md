# 5.5. Odejmowanie obrazów MRI: różnica sygnału czy przesunięcie?

[Rozdział 5.5: rezonans magnetyczny](../5_5_rezonans_magnetyczny_mri_w_diagnostyce_endokrynologicznej.md) · 10 minut

**Cel:** odejmiesz odczyty na prostej siatce i sprawdzisz, czy niezerowa różnica może wynikać z przesunięcia zamiast zmiany struktury.

## Teoria

Obraz różnicowy zestawia wartości z odpowiadających sobie miejsc na dwóch obrazach. Jeżeli miejsce na drugim obrazie nie odpowiada temu samemu fragmentowi, np. wskutek ruchu, po odjęciu mogą zostać ślady krawędzi. W papierowym modelu trzymamy stałą skalę i liczymy ze znakiem „później minus wcześniej”. Prawdziwy wyświetlacz może przedstawiać te różnice inaczej. Niezerowy wynik sam nie wyjaśnia, co się zmieniło.

## Rozwiązany przykład

W trzech sąsiednich polach wcześniejszy obraz ma wartości **[0, 5, 0]**. Na późniejszym obraz tej samej figury przesunął się w prawo: **[0, 0, 5]**. Po odjęciu pole po polu otrzymujemy **[0, −5, +5]**. Dwa ślady nie oznaczają powstania ani zaniku dwóch figur: w tym modelu tę samą figurę przeniesiono o jedno pole.

## Przećwicz samodzielnie

1. W modelu A wcześniejszy obraz to [2, 8, 2, 2], a późniejszy [2, 2, 8, 2]. Policz różnice. Co jest zgodne z prostym przesunięciem?
2. W modelu B wcześniejszy obraz to [2, 8, 2, 2], a późniejszy [2, 11, 2, 2]. Policz różnice. Czym ta tabela różni się od A?
3. Fikcyjny raport podaje tylko „po odjęciu widać jasny brzeg”. Czy pozwala rozstrzygnąć, że sygnał tej samej struktury wzrósł?

## Klucz

1. **[0, −6, +6, 0]**. Ubytek i przyrost o tej samej wielkości leżą obok siebie, a najwyższy odczyt przeszedł do sąsiedniego pola. W tym modelu wyjaśnia to przesunięcie.
2. **[0, +3, 0, 0]**. Najwyższy odczyt pozostał w tym samym polu i zwiększył się; na zadanej siatce nie ma pary śladów z modelu A.
3. Nie. Trzeba wiedzieć, czy porównano odpowiadające sobie miejsca, i obejrzeć obrazy źródłowe. Sam jasny brzeg bez tych informacji nie rozstrzyga przyczyny.

Model nie jest instrukcją obsługi aparatu ani interpretacji wyniku konkretnej osoby. Źródło: [ACR, Clinical Image Testing: MRI, część o artefaktach obrazu różnicowego](https://accreditationsupport.acr.org/support/solutions/articles/11000061017-mri-clinical-testing-instructions).
