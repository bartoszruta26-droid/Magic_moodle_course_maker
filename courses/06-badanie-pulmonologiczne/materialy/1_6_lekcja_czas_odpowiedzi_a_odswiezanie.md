# 1.6. Szybkie odświeżanie ekranu a czas ustalenia wskazania

Moduł 1 · Sprzęt i materiały diagnostyczne · 10 minut  
[Wróć do programu](../course.md) · [Dryf a stałe odchylenie](1_6_lekcja_dryf_a_stale_odchylenie.md)

**Cel:** rozpoznasz w fikcyjnych danych różnicę między pierwszym odczytem w zadanym paśmie a wskazaniem, które się w nim ustaliło.

## Teoria

Ekran może aktualizować się często, nawet gdy pomiar jeszcze dochodzi do nowej wartości. Czas odpowiedzi na skok to czas od nagłej zmiany sygnału wejściowego do ustalenia wskazania w określonym paśmie wokół wartości końcowej. Samo pierwsze wejście w pasmo nie wystarcza: wartość może jeszcze chwilę później je opuścić. Przy zapisach nieciągłych możesz wskazać pierwszy **zaobserwowany** odczyt spełniający przyjętą regułę, ale nie odtworzysz pełnego przebiegu między odczytami.

## Przykład rozwiązany

Po skoku w chwili 0 s docelowa wartość wynosi 10,0 j., a umowne pasmo to od **9,8 do 10,2 j.**. Ekran pokazuje 9,9 j. po 1 s, 10,4 j. po 2 s, 10,1 j. po 3 s, a potem 10,0 j. w dwóch następnych zapisach. Pierwsze wejście w pasmo jest po **1 s**, lecz początek obserwowanego stabilnego odcinka jest po **3 s**.

## Zrób samodzielnie

W obu symulacjach wyświetlacz odczytano raz na sekundę; skok wejścia był w 0 s, a pasmo to `[9,8; 10,2]` j. Karta kończy się po pięciu sekundach.

| Czas (s) | A (j.) | B (j.) |
|---:|---:|---:|
| 1 | 9,7 | 9,9 |
| 2 | 9,8 | 10,3 |
| 3 | 10,1 | 10,2 |
| 4 | 10,0 | 10,2 |
| 5 | 10,0 | 10,1 |

1. Podaj dla A i B pierwszy odczyt w paśmie oraz początek odcinka, który nie opuszcza pasma do końca tabeli. Granice wliczaj do pasma.
2. Czy częstotliwość odświeżania wyjaśnia różnicę między A i B? Czy z tej tabeli wynika, że między dwiema zapisanymi chwilami nic się nie działo?

**Odpowiedź:** A: **2 s i 2 s**. B: **1 s i 3 s**, bo po 2 s odczyt B wyszedł ponad pasmo. Odstęp między odczytami jest ten sam, a zachowanie w czasie różne. Nie można też wykluczyć krótkich zmian między zapisanymi chwilami.

Ćwiczenie nie określa tolerancji dla żadnego urządzenia medycznego. Źródło: [JCGM VIM, 4.23: czas odpowiedzi na skok](https://jcgm.bipm.org/vim/en/4.23.html).
