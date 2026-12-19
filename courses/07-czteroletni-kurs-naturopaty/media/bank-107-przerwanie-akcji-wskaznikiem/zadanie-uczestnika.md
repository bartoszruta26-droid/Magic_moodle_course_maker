# Moduł 107. Zadanie: czy można przerwać przypadkowe kliknięcie?

**Cel:** rozróżnisz wykonanie czynności w chwili naciśnięcia, możliwość jej anulowania oraz automatyczne cofnięcie po zwolnieniu przycisku myszy.

## Teoria

WCAG 2.2, kryterium 2.5.2, dotyczy funkcji obsługiwanej pojedynczym wskaźnikiem. Chroni przed przypadkową aktywacją. Jednym sposobem jest nie wykonywać funkcji w chwili naciśnięcia. Inne możliwości to zakończenie działania przy zwolnieniu z możliwością przerwania lub cofnięcia albo automatyczne odwrócenie efektu naciśnięcia przy zwolnieniu. Wykonanie całej czynności od razu może być uzasadnione, tylko jeżeli natychmiastowe działanie jest istotą funkcji, np. przy emulacji klawisza.

## Przykład rozwiązany

Przycisk „Następna karta” zmienia stronę dopiero wtedy, gdy uczestnik zwolni przycisk myszy na kontrolce. Jeśli po naciśnięciu przesunie wskaźnik poza kontrolkę i tam zwolni, strona się nie zmieni. Samo naciśnięcie nie wykonuje funkcji, a w tym przykładzie da się też przerwać zamiar przed jej wykonaniem.

## Zadanie samodzielne (8 pkt)

Oceń tylko kryterium 2.5.2. Wszystkie sytuacje są fikcyjne.

- **A:** „Usuń znacznik” usuwa go już przy naciśnięciu. Zwolnienie nic nie cofa, nie można przerwać ani odzyskać znacznika. Natychmiastowe usunięcie nie jest potrzebne.
- **B:** „Przytrzymaj, aby podejrzeć” otwiera okno przy naciśnięciu; zwolnienie zawsze je zamyka i przywraca poprzedni stan.
- **C:** Przy naciśnięciu chwytasz kartę, a przeniesienie zapisuje się przy zwolnieniu w innym polu. Wrócenie i puszczenie w polu początkowym nie zmienia kolejności.
- **D:** Edukacyjna klawiatura ekranowa odwzorowuje fizyczne klawisze, więc znak ma pojawić się już w momencie nacisku. W ćwiczeniu sprawdzasz tylko rolę nacisku w tej emulacji.

1. Dla A–D podaj, czy kontrolka spełnia 2.5.2 i dlaczego. **4 pkt**
2. Popraw A. Napisz, kiedy znacznik powinien zostać usunięty i jak uczestnik może zrezygnować przed usunięciem. **2 pkt**
3. Opisz dwie próby na poprawionej kontrolce: jedną przerywającą czynność i jedną ją wykonującą. Podaj oczekiwany stan znacznika. **2 pkt**

[Źródło: W3C, WCAG 2.2, kryterium 2.5.2](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation)
