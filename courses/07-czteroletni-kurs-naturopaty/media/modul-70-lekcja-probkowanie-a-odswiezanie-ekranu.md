# Moduł 70. Nowa klatka ekranu nie oznacza nowej próbki

[Wróć do programu](../course.md) · Rok III · około 15 minut  
Powiązana lekcja: [Próbka a średnia ruchoma](modul-70-lekcja-probka-a-srednia-ruchoma.md).

## Cel

Z fikcyjnego dziennika odróżnisz rytm próbkowania od rytmu odświeżania ekranu i wyliczysz wiek pokazanej próbki.

## Teoria

Urządzenie może pobierać próbki w jednym rytmie, aplikacja dostawać powiadomienia w drugim, a ekran rysować wykres w trzecim. Odświeżenie ekranu może powtórzyć poprzedni punkt albo pokazać tylko najnowszy z kilku odczytów. Dlatego liczba klatek nie jest liczbą nowych próbek. Do policzenia odczytów szukaj identyfikatorów próbek lub osobnego dziennika rejestracji.

W ćwiczeniu oba czasy pochodzą z tego samego zegara. **Wiek próbki w chwili wyświetlenia = czas klatki − czas próbki**. Jeżeli zegary nie są uzgodnione albo nie zapisano czasu próbki, nie podstawiaj przypuszczalnej wartości.

## Rozwiązany przykład

| Czas klatki | Identyfikator próbki | Czas próbki | Wiek |
|---:|---|---:|---:|
| 40 ms | P4 | 30 ms | 10 ms |
| 80 ms | P8 | 70 ms | 10 ms |
| 120 ms | P8 | 70 ms | 50 ms |

Ekran narysował trzy klatki, lecz pokazał tylko **dwie odrębne próbki**. Trzecia klatka powtarza P8. Wiemy, że pokazywany punkt miał 50 ms, ale bez rejestru nie wiemy, czy nie wykonano nowego pomiaru, czy jedynie nie dotarł on do wykresu.

## Zadanie do samodzielnego wykonania

| Czas klatki | Identyfikator próbki | Czas próbki |
|---:|---|---:|
| 100 ms | A | 90 ms |
| 140 ms | A | 90 ms |
| 180 ms | B | 170 ms |
| 220 ms | C | nie podano |

1. Ile klatek i ile różnych identyfikatorów pokazano? Która klatka powtarza próbkę?
2. Oblicz wiek w pierwszych trzech wierszach. Czy da się go policzyć w czwartym?
3. Czy z czterech klatek można ustalić częstotliwość rejestracji urządzenia? Wyjaśnij, jakiego dodatkowego zapisu potrzebujesz.

## Odpowiedź i uzasadnienie

1. **Cztery klatki, trzy identyfikatory**. Drugi wiersz powtarza A.
2. **10 ms, 50 ms i 10 ms**. Dla C brakuje czasu próbki, więc nie da się ustalić jej wieku.
3. Nie. Czasy klatek opisują ekran. Do ustalenia częstotliwości rejestracji potrzebny jest ciąg rzeczywistych czasów próbkowania lub informacja o ustawieniu wraz z dowodem jego zastosowania. Samo opóźnienie wyniku nie wskazuje etapu, na którym powstało.

Źródło: [W3C, Generic Sensor API: rozróżnienie częstotliwości próbkowania i raportowania](https://w3c.github.io/sensors/). Dziennik ekranu jest wyłącznie modelem dydaktycznym, nie oceną urządzenia ani pacjenta.
