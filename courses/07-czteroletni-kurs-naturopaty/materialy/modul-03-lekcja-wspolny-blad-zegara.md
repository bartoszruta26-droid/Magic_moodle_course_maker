# Moduł 3. Wspólny błąd zegara może zniknąć w różnicy

**Cel:** obliczysz odstęp czasu, odróżniając wspólne przesunięcie zegara od dwóch niezależnych niepewności.

## Teoria
W pracy z dokumentacją czas rozpoczęcia i zakończenia mogą być niepewne. Jeśli oba odczyty pochodzą z jednego zegara, który przez cały krótki pomiar ma stały nieznany błąd e, w różnicy (koniec+e)−(start+e) błąd się znosi. Nie dotyczy to zmiennego błędu, dryfu lub różnych zegarów bez synchronizacji. Dokładność pojedynczego odczytu i dokładność odstępu nie są tym samym.

## Przykład rozwiązany
Zegar A wskazuje 10:00 i 10:07, a jego nieznane stałe przesunięcie jest w granicach ±2 min. Prawdziwy odstęp to 7 min. Jeżeli to dwa niezależne zegary, każdy z błędem ±2 min, różnica może wynosić od 3 do 11 min. Granice to możliwe wartości, nie rozkład prawdopodobieństwa.

## Ćwiczenie
Na papierowych kartkach z zapisami dwóch fikcyjnych ćwiczeń zanotowano:
- P: 12:10 i 12:16, ten sam zegar, stały nieznany błąd ±3 min.
- Q: 12:10 i 12:16, dwa niezależne zegary, każdy ±3 min.
- R: 12:10 i 12:16, jeden zegar, ale odchylenie zmieniło się między odczytami o wartość z zakresu −1 do +1 min.

Oblicz odstępy lub ich granice i wskaż, w których przypadkach da się bez wątpliwości potwierdzić odstęp najwyżej 6 min. Napisz jedno zdanie, które należy dopisać do protokołu, zamiast usuwać niepewność.

## Odpowiedź i uzasadnienie
P: dokładnie 6 min, zatem spełnia warunek. Q: [0,12] min, brak pewności. R: [5,7] min, brak pewności. W Q błąd różnicy może wynosić ±6 min; w R ±1 min. W protokole zapisz źródło zegara, założenie o wspólnym lub zmiennym błędzie i wynikowy przedział, nie tylko odczyt nominalny.

Źródło ogólne: [OpenStax, College Physics 2e, 1.3](https://openstax.org/books/college-physics-2e/pages/1-3-accuracy-precision-and-significant-figures). Wzory wyprowadzone dla fikcyjnych założeń ćwiczenia, bez pomiarów klinicznych.
