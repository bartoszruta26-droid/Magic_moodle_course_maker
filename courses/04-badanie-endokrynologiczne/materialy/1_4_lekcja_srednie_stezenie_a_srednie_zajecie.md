# 1.4. Średnie stężenie a średni udział zajętych receptorów

**Cel:** sprawdzisz na papierowych kartach, kiedy obliczenie zajęcia receptorów ze średniego stężenia daje inny wynik niż uśrednienie zajęć obliczonych osobno.

## Teoria

W prostym modelu równowagi dla jednego rodzaju miejsc wiązania udział zajętych receptorów to **L/(L + Kd)**. **L** oznacza stężenie wolnego sygnału, a **Kd** jego stężenie dające połowę zajętych miejsc w tym modelu. Zależność nie jest linią prostą: ten sam przyrost stężenia daje inną zmianę zajęcia zależnie od punktu startu. Dlatego nie wolno zamieniać kolejności „oblicz, potem uśrednij” i „uśrednij, potem oblicz” bez sprawdzenia.

Tu każdy odczyt jest osobną kartą równowagi o tej samej wadze. Używamy umownych jednostek i **Kd = 2**. Nie modelujemy szybkości zmian ani odpowiedzi tkanek.

## Rozwiązany przykład

Na dwóch kartach stężenia wynoszą **0** i **4**. Zajęcie wynosi **0/2 = 0** dla pierwszej i **4/6 = 2/3** dla drugiej, więc średnie zajęcie to **1/3**. Średnie stężenie wynosi **2**; po podstawieniu go do wzoru otrzymalibyśmy **1/2**, czyli inny wynik.

## Ćwiczenie samodzielne

- **Para A:** L = 1 oraz L = 7.
- **Para B:** L = 4 oraz L = 4.
- **Karta C:** podano średnie L = 4, bez pojedynczych wartości.

1. Dla A i B oblicz średnie L oraz średnie zajęcie, licząc najpierw obie karty osobno.
2. Czy na podstawie C da się ustalić średnie zajęcie? Uzasadnij odpowiedź parami A i B.
3. Czy z samego średniego zajęcia można podać wielkość odpowiedzi komórki?

## Odpowiedź i uzasadnienie

1. Obie pary mają średnie **L = 4**. W A zajęcia wynoszą **1/3** i **7/9**, więc średnia to **5/9**, około **55,6%**. W B oba zajęcia wynoszą **4/6 = 2/3**, średnio około **66,7%**.
2. **Nie.** A i B są zgodne z tym samym średnim L, ale dają różne średnie zajęcia. Potrzebne są osobne stężenia i wagi kart albo równoważny opis ich rozkładu.
3. **Nie.** Wzór opisuje wiązanie w modelu, a nie sposób, w jaki komórka przekłada zajęcie receptora na odpowiedź.

- [Program kursu: moduł 1.4](../course.md)
- [Buchwald, model równowagi wiązania, równanie 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5464340/)
