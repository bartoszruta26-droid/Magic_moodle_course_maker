# 4.12. Lekcja: dwa odczyty mogą zachować lub znieść okresowe odchylenie

**Cel:** przewidzieć, jak faza drugiego odczytu wpływa na średnią dwóch wyników w modelu z sinusoidalnym odchyleniem.

## Teoria

W papierowym modelu odczyt to stała wartość X i odchylenie A·sin(φ). Jeśli drugi odczyt jest dokładnie po pełnym cyklu, faza się powtarza: oba odczyty mają takie samo odchylenie i średnia go nie zmniejsza. Jeśli jest dokładnie po pół cyklu, **sin(φ + π) = −sin(φ)**, więc w tym idealnym modelu średnia znosi tę składową. To nie jest zasada dla dowolnych dwóch pomiarów: zakładamy stałą wartość X, niezmienną amplitudę, znany okres i właściwy odstęp. Inne składowe błędu nie znikają na mocy tego rachunku.

## Przykład rozwiązany

Fikcyjna wartość to 50 jednostek. Pierwszy odczyt ma dodatnie odchylenie +3 i daje 53. Drugi po pełnym cyklu daje również 53; średnia to **53**, nie 50. Drugi po pół cyklu daje 47; średnia (53 + 47)/2 to **50**. To druga para, o przeciwnych fazach, znosi tę określoną składową.

## Zadanie do samodzielnego wykonania

W nowej karcie X = 80 jednostek. Pierwszy odczyt ma odchylenie −4. Oblicz średnią pary, jeśli drugi odczyt nastąpi po pełnym cyklu, oraz jeśli nastąpi po pół cyklu. Następnie przyjmij, że drugi odczyt miał przeciwny znak, ale odchylenie +3 zamiast +4. Co wynosi średnia i dlaczego nie wraca do X?

## Odpowiedź i uzasadnienie

- Po pełnym cyklu: (76 + 76)/2 = **76**.
- Po pół cyklu i przy niezmiennej amplitudzie: (76 + 84)/2 = **80**.
- Jeśli odchylenia to −4 i +3, średnia = (76 + 83)/2 = **79,5**. Przeciwny znak nie wystarcza: potrzebne są równe wartości bezwzględne. Dodatkowo wspólna stała poprawka przesunęłaby oba odczyty i nie zostałaby zniesiona przez zmianę fazy.

Model sinusoidalnego odchylenia: [JCGM 101:2008, §6.4.6](https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf). Przykłady to rachunek na fikcyjnych danych, a nie procedura wykonywania oznaczeń.
