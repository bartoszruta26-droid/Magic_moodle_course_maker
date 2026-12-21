# 1.6. Poprawne zero a różna skala w dwóch kierunkach

**Cel:** rozpoznasz w tabeli, kiedy niezerowy bilans objętości wynika z różnej skali odczytu kierunków, mimo że czujnik przy braku przepływu pokazuje zero. Ćwiczenie dotyczy fikcyjnego sygnału, nie badania pacjenta ani instrukcji regulowania aparatury.

## Teoria

Przepływ wyrażamy w L/s. Znak określa kierunek względem umownej strzałki. Dla stałego przepływu objętość ze znakiem to odczyt przepływu pomnożony przez czas; dla całego przebiegu sumujemy takie odcinki. Zero przy zerowym przepływie sprawdza **punkt zerowy**, ale nie pokazuje, czy o ile dodatnie i ujemne odczyty rosną na jednostkę rzeczywistego przepływu.

W modelu A czujnik odczytuje 110% dodatniego przepływu i 95% ujemnego, zachowując znak. Gdy równe objętości płyną w przeciwnych kierunkach, wartość prawdziwa sumy jest zerowa, lecz odczytana suma na ogół nie jest. Nie należy jej mylić z sumą objętości bez znaków, która liczy ruch w obu kierunkach.

## Rozwiązany przykład

| Odcinek | Przepływ wzorcowy | Czas | Objętość ze znakiem | Odczytana objętość |
|---|---:|---:|---:|---:|
| 1 | +2 L/s | 2 s | +4 L | +4,4 L |
| 2 | −1 L/s | 4 s | −4 L | −3,8 L |

Suma wzorcowa wynosi 0 L, suma odczytana +0,6 L. Dodatnia suma odczytu nie dowodzi rzeczywistego przesunięcia objętości. W tej symulacji wynika ze znanej różnicy skali kierunków, a nie z błędu zerowania.

## Zadanie

Model B podaje 90% dodatniego i 105% ujemnego przepływu. Najpierw wzorzec pokazuje +1 L/s przez 3 s, potem −1,5 L/s przez 2 s. W przerwie przy zerowym przepływie odczyt był równy zero.

1. Oblicz wzorcową i odczytaną sumę objętości ze znakiem.
2. Wyjaśnij, dlaczego samo ponowne sprawdzenie zera nie rozstrzyga, czy skala jest jednakowa w obu kierunkach.

## Odpowiedź i uzasadnienie

1. Wzorcowo: +3 L − 3 L = 0 L. Odczyt: +2,70 L − 3,15 L = **−0,45 L**. Taki znak powstał w modelu dlatego, że dodatni przepływ zaniżono co do wartości, a ujemny zawyżono co do modułu.
2. Oba współczynniki pomnożone przez zero dają zero. W tej fikcyjnej próbie porównanie wymaga znanego przepływu różnego od zera w każdym kierunku. Nie przenosimy podanych współczynników na rzeczywisty sprzęt.

Źródło pojęcia pola ze znakiem: [OpenStax, Calculus Volume 1, §5.2](https://openstax.org/books/calculus-volume-1/pages/5-key-concepts). Skale i odczyty są syntetyczne.
