# Moduł 1.4. Odsetek zajętych miejsc a odsetek związanych cząsteczek

**Cel:** policzyć dwa odsetki z tym samym licznikiem i poprawnie dobrać mianownik do pytania.

## Teoria

W modelu z jedną klasą miejsc wiążących cząsteczka ligandu może być wolna albo związana. Jeżeli jedno miejsce wiąże jedną cząsteczkę, w liczniku obu odsetków jest ta sama ilość związana B. Pytanie „ile miejsc jest zajętych?” odnosi B do całkowitej pojemności miejsc `B_max`. Pytanie „ile ligandu jest związane?” odnosi B do całego ligandu `F + B`, gdzie F to ilość wolna. W stałej objętości możemy liczyć na równoważnych stężeniach w tych samych jednostkach. W prostym modelu równowagi `B = B_max × F/(F + Kd)`.

## Rozwiązany przykład

W modelu dydaktycznym `B_max = 6` i `Kd = 2` w jednakowych jednostkach stężenia. Przy F = 1 model daje B = 2. Zajęte jest **2/6 = 33,3% miejsc**, a związane **2/(1 + 2) = 66,7% ligandu**. Przy F = 4 otrzymujemy B = 4: zajętych jest **4/6 = 66,7% miejsc**, a związane **4/(4 + 4) = 50% ligandu**. Liczba związanych cząsteczek wzrosła, ale wzrosła też liczba wszystkich cząsteczek, do której porównujemy B.

## Zadanie samodzielne

Zachowaj `B_max = 6` i `Kd = 2`. Oblicz B, procent zajętych miejsc i procent związanego ligandu przy F = 2 oraz F = 10. Uzupełnij zdanie: „Po zwiększeniu F liczba zajętych miejsc ___, a odsetek całego ligandu związany z miejscami ___”. Czy z tych obliczeń wynika wielkość odpowiedzi tkanki?

## Odpowiedź i uzasadnienie

- F = 2: B = **3**, zajęte **50% miejsc**, związane **60% ligandu**.
- F = 10: B = **5**, zajęte **83,3% miejsc**, związane **33,3% ligandu**.

Liczba zajętych miejsc **wzrosła**, a odsetek całego związanego ligandu **spadł**. Całkowity ligand zwiększył się z 5 do 15 jednostek, a maksymalna liczba miejsc była stała. Te obliczenia nie wyznaczają odpowiedzi tkanki: model nie zawiera etapu przekazania sygnału.

Źródło równania wysycenia: [Assay Guidance Manual, sekcja Saturation Binding](https://www.ncbi.nlm.nih.gov/books/NBK91992/#receptorbinding.Saturation_Binding). Przykłady to fikcyjne układy matematyczne, nie dane o leczeniu ani o konkretnej substancji.
