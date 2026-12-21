# 1.6. Przerwa w rejestracji nie oznacza zerowego przepływu

**Cel:** policzyć przedział możliwej zmiany objętości, gdy przez znany czas nie było odczytu, ale model podaje granice przepływu.

## Teoria

Znane fragmenty wykresu przepływu można przeliczyć na objętość. Jeśli w pewnym oknie nie zapisano sygnału, nie ma podstawy do wstawienia zera jako wyniku. Gdy wiadomo, że przez całą przerwę przepływ był między q_min a q_max, zmiana objętości w tym oknie jest pomiędzy q_min × czas a q_max × czas. To granice z założenia modelu, a nie odtworzony przebieg.

## Rozwiązany przykład

W fikcyjnym modelu znane części dają łącznie +0,50 L. Jest przerwa 0,4 s, a przepływ w niej mieści się między −0,5 a +1,0 L/s. Przerwa może wnieść od −0,20 do +0,40 L, więc pełny bilans wynosi od +0,30 do +0,90 L. Można wskazać dodatni kierunek netto, ale nie jedną liczbę.

## Zadanie samodzielne

Znane odcinki modelowego sygnału dają netto +0,10 L. Nie zapisano 0,5 s. W tym czasie przepływ mógł wynosić od −0,40 do +0,20 L/s. Policz granice zmiany objętości w przerwie i dla całości. Czy da się wskazać kierunek netto? Co dodatkowo zakładasz, wpisując za przerwę zero?

## Odpowiedź i uzasadnienie

Przerwa wnosi od −0,20 do +0,10 L. Cały bilans mieści się od −0,10 do +0,20 L, więc kierunek pozostaje nieznany. Wstawiając zero, narzucamy zerowy bilans przerwy bez danych, co daje pozornie pewne +0,10 L. Granice dotyczą jedynie szkolnego modelu. Nie są wynikiem pomiaru u człowieka.
