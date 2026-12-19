# 4.1. Zadanie: liczba wierszy a liczba niezależnych odczytów

**Cel:** obliczysz składnik niepewności średniej wynikający z rozrzutu powtórzeń i rozpoznasz, kiedy kopie w eksporcie go nie zmniejszają.

## Teoria

Dla niezależnych odczytów w tych samych warunkach można oszacować składnik niepewności standardowej średniej jako **s / √n**. Litera **s** oznacza odchylenie standardowe pojedynczych odczytów, a **n** liczbę niezależnych obserwacji. Kopia istniejącego zapisu nie jest nową obserwacją. To jeden składnik niepewności, nie cała ocena metody.

## Rozwiązany przykład

Cztery niezależne odczyty wzorca mają **s = 8 jednostek**. Składnik niepewności średniej wynosi 8/√4 = **4 jednostki**. Gdy każdy wiersz dostanie kopię z tym samym identyfikatorem pomiaru, eksport ma osiem wierszy, ale nadal istnieją tylko cztery odczyty. Rachunek pozostaje taki sam.

## Zadanie (8 pkt)

W fikcyjnym modelu A, B i C dotyczą jednego wzorca szkoleniowego mierzonego w tych samych warunkach. Podane **s = 12 jednostek** dotyczy niezależnych odczytów każdej serii.

| Karta | Wiersze w eksporcie | Co potwierdzono o pomiarach |
| --- | ---: | --- |
| A | 9 | Dziewięć niezależnych odczytów. |
| B | 36 | Dziewięć niezależnych odczytów; każdy występuje cztery razy jako dokładna kopia. |
| C | 36 | Trzydzieści sześć niezależnych odczytów. |
| D | 36 | Tylko liczba wierszy; brak identyfikatorów i informacji o niezależności oraz o s. |

1. Podaj n oraz oblicz składnik niepewności dla A, B i C. **3 pkt**
2. Które dwie karty dają taki sam wynik i dlaczego? Porównaj B z C mimo tej samej liczby wierszy. **2 pkt**
3. Wyjaśnij, dlaczego wyniku nie można przypisać karcie D. Wymień, co trzeba ustalić, i napisz, czy mniejszy składnik rozrzutu automatycznie rozstrzyga o całej niepewności metody. **3 pkt**

[Źródło: NIST TN 1297, dodatek A.4](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty)
