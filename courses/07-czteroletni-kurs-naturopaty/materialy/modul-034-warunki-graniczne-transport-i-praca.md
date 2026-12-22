# Moduł 34. Warunki transportu nie są zakresem poprawnej pracy

**Cel:** dobierzesz właściwy zakres do etapu pracy z fikcyjnym miernikiem i rozpoznasz, kiedy wyniku nie można potwierdzić na podstawie samego wskazania.

## Teoria

Warunki znamionowe pracy opisują, kiedy podczas pomiaru przyrząd ma działać zgodnie z przeznaczeniem. Warunek graniczny opisuje, co przyrząd powinien przetrwać bez uszkodzenia lub pogorszenia deklarowanych właściwości, gdy później wróci do właściwych warunków pracy. Granice transportu, przechowywania i pracy mogą się różnić. Z tego, że przyrząd ma wytrzymać transport w określonej temperaturze, nie wynika, że w tej temperaturze można nim mierzyć. [VIM 4.9: znamionowe warunki pracy](https://jcgm.bipm.org/vim/en/4.9.html) · [VIM 4.10: warunki graniczne](https://jcgm.bipm.org/vim/en/4.10.html).

## Przykład rozwiązany

Fikcyjna instrukcja podaje: pomiar od 15 do 30 °C, transport w opakowaniu i przy wyłączonym zasilaniu od −10 do 45 °C. Przejazd w 40 °C spełnia podany warunek temperatury transportu. Wskazanie uzyskane zaraz po rozpakowaniu w 40 °C jest jednak poza warunkami znamionowymi. Odczyt w 22 °C po przygotowaniu zgodnie z instrukcją spełnia warunek temperatury pomiaru, ale nie jest to potwierdzenie wszystkich innych warunków ani dokładności.

## Ćwiczenie samodzielne

Dla drugiego fikcyjnego miernika instrukcja podaje: transport −5 do 45 °C w opakowaniu, magazynowanie 0 do 35 °C, pomiar 18 do 28 °C. Załóż spełnienie pozostałych wymagań dla danego etapu.

| Zdarzenie | Temperatura |
| --- | ---: |
| A. Przewóz w opakowaniu | −3 °C |
| B. Noc w magazynie | −3 °C |
| C. Odczyt po rozpakowaniu | 34 °C |
| D. Odczyt po przygotowaniu | 24 °C |

1. Oceń warunek temperatury dla A–D według właściwego zakresu.
2. C i D dają to samo wskazanie. Czy wolno uznać C za wykonany w warunkach znamionowych albo stwierdzić, że noc w magazynie na pewno nie wpłynęła na przyrząd?
3. Zapisz krótki wniosek do fikcyjnego protokołu, oddzielając stwierdzenie o temperaturze od sprawdzenia przyrządu.

## Odpowiedź i uzasadnienie

1. **A: spełniony. B: niespełniony. C: niespełniony. D: spełniony.** Do każdego zdarzenia stosujemy inną część instrukcji zgodnie z jego etapem, a nie najszerszy dostępny zakres.
2. **Nie w obu przypadkach.** Zgodność dwóch wskazań nie zmienia temperatury C i nie dowodzi zachowania właściwości przyrządu po zdarzeniu B. Nie dowodzi też, że przyrząd został uszkodzony.
3. Przykład: „D mieści się w znamionowym zakresie temperatury pomiaru. Odnotowano wcześniejsze przekroczenie warunków magazynowania; skutku dla przyrządu nie potwierdzono”. W fikcyjnym zadaniu decyzja o wykorzystaniu odczytu wymaga odrębnej kontroli zgodnej z instrukcją, nie porównania dwóch liczb.

Wyłącznie fikcyjne dane i instrukcja, bez pomiarów klinicznych. [Program kursu](../course.md).
