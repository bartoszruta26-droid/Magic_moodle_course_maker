# 1.3. Nasycenie usuwania: większa szybkość, mniejszy klirens

## Cel
Po lekcji odróżnisz szybkość usuwania substancji od klirensu i obliczysz obie wielkości w prostym modelu nasycenia.

## Teoria
Szybkość usuwania R mówi, ile substancji znika w jednostce czasu. Klirens CL definiujemy tu jako R/C, gdzie C to dodatnie stężenie. Jednostką klirensu jest objętość na czas, ale nie jest to ilość substancji ani objętość płynu rzeczywiście usuniętego.

Jeśli droga usuwania może się nasycić, prosty model ma postać R = Rₘₐₓ × C/(K + C). Parametr K jest stężeniem, przy którym szybkość wynosi połowę maksymalnej. Po podzieleniu przez C otrzymujemy CL = Rₘₐₓ/(K + C). Gdy w tym modelu C rośnie, szybkość usuwania rośnie w kierunku granicy, lecz klirens maleje. To nie jest sprzeczność: licznik i iloraz opisują różne rzeczy.

## Rozwiązany przykład
Fikcyjny model ma Rₘₐₓ = 60 jednostek na minutę i K = 2 jednostki na litr. Dla C = 2 jednostki/L szybkość wynosi 30 jednostek/min, a klirens 15 L/min. Dla C = 4 jednostki/L szybkość rośnie do 40 jednostek/min, zaś klirens maleje do 10 L/min. Dwukrotnie większe stężenie nie daje dwukrotnie szybszego usuwania.

## Ćwiczenie samodzielne
Drugi symulator ma Rₘₐₓ = 48 jednostek/min i K = 3 jednostki/L. Oblicz R i CL dla C = 3 oraz C = 9 jednostek/L. Ktoś twierdzi, że skoro klirens spadł, w tej samej minucie usuwanych jest mniej jednostek. Czy liczby to potwierdzają?

## Odpowiedź i uzasadnienie
Przy C = 3: **R = 24 jednostki/min**, **CL = 8 L/min**. Przy C = 9: **R = 36 jednostek/min**, **CL = 4 L/min**. W modelu chwilowa szybkość usuwania wzrosła z 24 do 36 mimo dwukrotnego spadku klirensu. Wynik nie dowodzi, że jakikolwiek konkretny hormon w organizmie podlega dokładnie temu modelowi.

Źródło przykładu matematycznego nasycenia: [Wagner i wsp., model kinetyki eliminacji Michaelisa–Mentena](https://pubmed.ncbi.nlm.nih.gov/4020623/). Podane liczby są fikcyjne i nie służą do wyznaczania dawek ani zaleceń klinicznych.
