# 12.8. Benjamini–Hochberg: znajdź ostatni spełniony próg

**Cel:** zastosuj procedurę Benjamini–Hochberga do fikcyjnej rodziny niezależnych testów i odróżnij ją od procedury Holma. Maksymalnie 8 punktów.

## Teoria

FDR to oczekiwany udział fałszywych odrzuceń wśród wszystkich odrzuceń, z udziałem zero, gdy niczego nie odrzucono. W tym ćwiczeniu przyjmujemy niezależne, prawidłowe testy. Dla poziomu q uporządkuj m wartości p rosnąco; na pozycji i próg wynosi **(i/m) × q**. Znajdź największą pozycję k, gdzie p nie przekracza progu. Odrzuć hipotezy o pozycjach od 1 do k; jeśli nie ma takiej pozycji, nie odrzucaj żadnej. Nie zatrzymuj się przy pierwszym przekroczeniu progu, jak w metodzie Holma.

## Rozwiązany przykład

Dla p = 0,014; 0,020; 0,040; 0,080 przy q = 0,05 progi to 0,0125; 0,025; 0,0375; 0,05. Największa pasująca pozycja to **2**. Odrzucamy dwie pierwsze hipotezy, choć pierwsza wartość p porównana osobno z progiem 0,0125 byłaby za duża.

## Zadanie

W fikcyjnym projekcie oceny pięciu ćwiczeń z odczytu danych oddechowych wyniki niezależnych testów to: A=0,055, B=0,018, C=0,080, D=0,027, E=0,012. Przy q=0,05 podaj kolejność i progi, wskaż odrzucone hipotezy i wyjaśnij, dlaczego nie wolno powiedzieć, że każda odrzucona hipoteza ma 5% szans na bycie prawdziwą.

Źródło: [Benjamini i Hochberg (1995), oryginalna publikacja](https://www.stat.cmu.edu/~ryantibs/journalclub/benjamini_1995.pdf).
