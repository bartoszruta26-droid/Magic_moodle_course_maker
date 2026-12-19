# 12.8. Więcej uczestników nie zawsze oznacza większą wagę

**Cel:** obliczysz wagę wyniku w prostym modelu efektu wspólnego i odróżnisz precyzję wyniku od liczebności badania. Wszystkie dane i skale są fikcyjne. Maksimum: **8 pkt**.

## Teoria

W metodzie odwrotnej wariancji waga wyniku to `w = 1/SE²`, gdzie SE to błąd standardowy oszacowanego efektu, a nie odchylenie standardowe pojedynczych obserwacji. Wynik zbiorczy to suma iloczynów efektów i wag podzielona przez sumę wag. Większa próba często daje precyzyjniejszy wynik, ale w tym rachunku wagi nie przypisuje się bezpośrednio według liczby uczestników.

## Rozwiązany przykład

Dwa fikcyjne badania na tej samej skali szacują efekt na 2 pkt (SE = 1) i 6 pkt (SE = 2). Wagi wynoszą 1 i 0,25. Średnia ważona to `(2 × 1 + 6 × 0,25)/(1 + 0,25) = 2,8 pkt`. Wynik jest bliżej 2 niż 6, bo pierwszy pomiar efektu ma mniejszy błąd standardowy.

## Zadanie

Ćwicz wyłącznie rachunek na dwóch fikcyjnych, niezależnych badaniach porównujących tę samą różnicę punktową. Załóż dla ćwiczenia model jednego wspólnego efektu.

| Badanie | Liczba uczestników | Oszacowany efekt | SE efektu |
| --- | ---: | ---: | ---: |
| A | 50 | 8 pkt | 1 pkt |
| B | 100 | 3 pkt | 2 pkt |

1. Co w tym modelu wyznacza wagę? Dlaczego nie wystarczy kolumna liczebności? **2 pkt**
2. Oblicz wagi, średnią ważoną oraz zwykłą średnią z dwóch efektów. **4 pkt**
3. Wyjaśnij różnicę między wynikami i podaj jedną rzecz, której sama większa waga nie potwierdza. **2 pkt**

Źródło: [Cochrane Handbook, §10.3.1: metoda odwrotnej wariancji](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10).
