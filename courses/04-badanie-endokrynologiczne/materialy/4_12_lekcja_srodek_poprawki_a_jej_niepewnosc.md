# 4.12. Środek przedziału poprawki a jej niepewność

**Cel:** z dolnej i górnej granicy poprawki obliczysz oddzielnie wartość dodawaną do odczytu i standardową niepewność tej poprawki.

## Teoria

W tym ćwiczeniu poprawka to liczba, którą **dodajemy** do odczytu. Gdy wiadomo tylko, że poprawka leży między dwiema granicami, i przyjmujemy jednakową wiarygodność wartości wewnątrz tego zakresu, można użyć modelu jednostajnego (prostokątnego). Oszacowanie poprawki to środek przedziału, **(dolna + górna)/2**. Jej niepewność standardowa to połowa szerokości podzielona przez √3, czyli **(górna − dolna)/(2√3)**. Przedział niesymetryczny względem zera może zmienić wynik, a jednocześnie wnosi niepewność. Nie wybieraj rozkładu jednostajnego automatycznie, jeśli są dostępne lepsze dane.

## Rozwiązany przykład

W fikcyjnym pomiarze odczytano 50 j.u. Poprawka ma granice −2 i +4 j.u. Środek to **+1 j.u.**, więc odczyt po poprawce wynosi **51 j.u.** Połowa szerokości to 3 j.u.; standardowa niepewność od samej poprawki wynosi **3/√3 ≈ 1,73 j.u.** Nie jest to całkowita niepewność pomiaru.

## Zadanie

Drugi fikcyjny odczyt to 80 j.u. Granice poprawki wynoszą −5 i +1 j.u. Podaj oszacowanie poprawki, poprawiony odczyt i standardową niepewność tej składowej. Porównaj z przykładem.

## Odpowiedź i uzasadnienie

Poprawka to (−5 + 1)/2 = **−2 j.u.**, a po dodaniu odczyt to **78 j.u.** Szerokość nadal wynosi 6 j.u., więc standardowa niepewność poprawki pozostaje **1,73 j.u.** Inny środek zmienia odczyt, ale jednakowa szerokość w tym samym modelu daje tę samą niepewność składowej. Przykład nie służy diagnozie ani ustalaniu poprawki w rzeczywistym laboratorium.

Źródło: [NIST TN 1297, ocena niepewności typu B](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-4-type-b-evaluation-standard-uncertainty).
