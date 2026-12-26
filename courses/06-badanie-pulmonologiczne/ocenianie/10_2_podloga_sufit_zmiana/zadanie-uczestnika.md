# 10.2. 🧩 Zadanie oceniane: granice skali, podłoga i sufit papierowego wyniku

**Powiązanie programowe:** moduł 10, temat 10.2 „Ocena funkcjonalna przed rehabilitacją”. Kompetencja pomocnicza: zrozumienie, w jaki sposób konstrukcja narzędzia opisowego ogranicza obserwowalność różnic oraz zmian. W tej lekcji wszystkie dane dotyczą wymyślonych plansz z liczbą symbolicznych żetonów, nie ludzi, ćwiczeń ruchowych, testów wydolności, rozpoznania ani rehabilitacji. Nie wykonujemy żadnych rzeczywistych prób fizycznych lub badań. Nie stosujemy rzeczywistych skal klinicznych, wartości, progów, wyników, pomiarów albo decyzji dotyczących leczenia. Model służy analizie matematycznej i komunikacji o granicach wyniku.

**Czas pracy:** 145 minut, z czego 105 minut samodzielnych zadań, 40 minut teorii i pracy z infografiką. Materiały: papier, ołówek, opcjonalnie kalkulator. Przekaż rozwiązania w formie tekstowej lub tabelarycznej. Oddzielny klucz zawiera rubrykę 12 punktów. Bank 12 pytań GIFT służy sprawdzeniu pojęć; nie importowano do Moodle.

## 🎯 Cel dydaktyczny

Uczestnik odróżnia wynik widoczny od wartości modelu, ustala zbiór możliwości ukryty za wynikiem brzegowym, rozpoznaje skupienie na podłodze/suficie, odróżnia brak zmiany wyniku od braku zmiany wartości, wyjaśnia, kiedy zmiana formatu skali uniemożliwia porównanie liczb oraz projektuje uczciwy zapis zakresu narzędzia. Pytanie „czy coś się zmieniło?” może mieć różne odpowiedzi w zależności od tego, co uznajemy za obserwację. Zadania uczą logicznych granic opisu, nie metod oceny pacjenta.

COSMIN w metodologii badań narzędzi opisowych rozróżnia to, **co** chcemy opisać, od tego, **jak** zostanie to przedstawione. Wskazuje także na interpretację rozkładów i skupień przy brzegach skali jako odrębne aspekty oceny narzędzia. Opisane w źródłach zastosowania kliniczne nie są częścią niniejszego zadania. Uczymy się wyłącznie na modelu papierowym, w którym liczba symboli jest jawnie określona, a zasada punktowania jest z góry zadana.

Wymyślona plansza może posiadać X żetonów, gdzie X jest nieujemną liczbą całkowitą. Karta typu S przedstawia rezultat od 0 do 4, obliczany w prosty sposób: S=X dla X≤4, S=4 dla X>4. Nie oznacza to, że plansza z wynikiem 4 ma dokładnie 4 żetony. W obrębie modelu może mieć 4 lub więcej. Karta typu T przedstawia X w przedziale od 2 do 6 po przesunięciu podstawy: T=0 dla X≤2, T=X−2 dla 2<X<6, T=4 dla X≥6. Skale mają tę samą liczbę kategorii wynikowych, ale opisują inne fragmenty zakresu X. Nie są rzeczywistymi narzędziami oceny człowieka.

| X – liczba żetonów | S | T |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 1 | 0 |
| 2 | 2 | 0 |
| 3 | 3 | 1 |
| 4 | 4 | 2 |
| 5 | 4 | 3 |
| 6 | 4 | 4 |
| 7 | 4 | 4 |
| 8 | 4 | 4 |

Sufit ogranicza możliwość rozpoznawania większych wartości; podłoga ogranicza różnicowanie mniejszych. Wynik skrajny jest konkretną kategorią modelu, a nie automatycznym błędem. Sam pojedynczy wynik 4 nie dowodzi efektu sufitowego w rozkładzie całej grupy, lecz wskazuje, że skala nie rozdziela wartości wyższych. Gdy wiele odmiennych kart skupia się przy brzegu skali, można opisać zjawisko skupienia i utratę różnic. Nie stosujemy żadnego procentowego progu określającego „dobry” lub „zły” wynik; w zadaniu liczymy skupienia opisowo. Analiza narzędzia w rzeczywistych badaniach wymaga osobnych dowodów, a brak skupienia nie dowodzi sam przez się wystarczającej trafności.

Różnica wyniku S przed i po może wynosić zero przy rzeczywistym wzroście X w papierowym modelu. Różnica wyniku może także wynikać z zastosowania innej wersji skali, nawet jeśli X się nie zmieniło. Dlatego nie wolno utożsamiać zmiany wartości z różnicą punktów bez ustalenia zasad. Przekształcenie wyniku do procentu maksymalnej punktacji zmienia sposób zapisu, ale nie odtwarza informacji utraconej w wyniku. 4/4 to maksymalna kategoria skali, a nie dowód osiągnięcia maksymalnej możliwej wartości poza jej zakresem.

### 🔎 Rozwiązany przykład

Plansza P ma X=4, plansza Q ma X=7. W skali S obie otrzymują 4, choć Q ma trzy żetony więcej. W skali T otrzymują odpowiednio 2 i 4. To pokazuje, że druga skala w tym ustawieniu rozdziela tę parę. Nie oznacza, że zawsze różnicuje lepiej: plansze X=0 i X=1 mają w S wartości 0 i 1, lecz w T obie mają zero. Zakres narzędzia decyduje o tym, gdzie staje się przydatne do rozróżniania różnych danych.

Dwie dalsze karty: R początkowo X=4, później X=6; Z początkowo X=5, później X=5. W skali S obie mają rezultat 4→4, lecz w pierwszej zmieniła się liczba żetonów, w drugiej nie. W skali T R ma 2→4, Z ma 3→3. Przykładowa poprawna notatka brzmi: „Skala S pokazuje brak zmiany punktów, nie przesądza o braku zmiany wartości X. Dodatkowe dane w zadaniu wykazują, że R zmieniła liczbę żetonów, a Z nie. Nie jest to wniosek o człowieku lub rzeczywistej funkcji.”

![Cztery warstwy: skala, podłoga, sufit, zmiana](../../assets/10_2_podloga_sufit_zmiana.svg)

Autorska infografika. [H5P cztery warstwy granic skali](../../h5p/10_2_cztery_warstwy_granic_skali.h5p), rzeczywisty pakiet treści statycznie zweryfikowany; nie importowano ani nie uruchamiano w Moodle.

```mermaid
flowchart TD
 A[Określ wartość modelu i regułę skali] --> B[Wyznacz kategorię wyniku]
 B --> C{Czy wynik leży przy brzegu?}
 C -->|Tak| D[Opisz możliwe wartości ukryte za wynikiem]
 C -->|Nie| E[Sprawdź zakres i rozróżnialność]
 D --> F[Porównaj wyłącznie zgodne reguły]
 E --> F
 F --> G[Zapisz ograniczony wniosek]
```

Alternatywa: najpierw ustalamy regułę i wartość modelu, potem wynik; przy brzegach analizujemy utratę rozróżnienia, porównujemy tylko zgodne warunki i ograniczamy wnioski do danych.

## 📝 Zadanie 1. Dwie skale i rozkład punktów (20 min)

Osiem fikcyjnych plansz zawiera następujące liczby żetonów: 

| plansza | X |
|---|---:|
| A1 | 0 |
| A2 | 1 |
| A3 | 2 |
| A4 | 3 |
| A5 | 4 |
| A6 | 5 |
| A7 | 6 |
| A8 | 8 |

A. Oblicz wynik każdej planszy w S i T. Przygotuj tabelę liczebności pięciu kategorii (0,1,2,3,4) dla każdej skali. Zapisz sumę liczebności, żeby nie zgubić żadnej planszy. Liczebności ilustrują rozkład sztucznego zbioru, nie populację ludzi.
B. Wskaż, które karty poza pierwszą osiągają podłogę w skali T i które poza A5 osiągają sufit w S. Porównaj liczebność na obu brzegach. Nie nazywaj skrajnych kategorii „złymi” lub „dobrymi”; opisz utratę rozróżnienia.
C. Wybierz dwie karty różniące się X, lecz mające ten sam wynik w S, oraz dwie karty różniące się X, lecz z tym samym wynikiem w T. Sprawdź, czy druga skala rozdziela każdą wskazaną parę. Czy istnieje para, której nie rozdziela żadna z obu skal?
D. Przedstaw tabelę liczebności tekstowo lub w postaci słupków, przy czym osie mają przedstawiać kategorie wyniku i liczbę plansz, nie wartość zdrowotną. Dodaj podpis, który wskazuje, gdzie skupienie wynika z reguły ograniczenia. Nie używaj koloru jako jedynego sposobu odczytu różnych skal.

## 📝 Zadanie 2. Zmiana rzeczywista w modelu i zmiana wyniku (25 min)

Pięć plansz obserwowano w dwóch umownych stanach, bez żadnego eksperymentu na osobach. Wyznaczono X0 i X1 (liczby żetonów, nie parametry kliniczne).

| plansza | X0 | X1 |
|---|---:|---:|
| B1 | 4 | 7 |
| B2 | 6 | 4 |
| B3 | 0 | 2 |
| B4 | 2 | 5 |
| B5 | 5 | 5 |

1. Oblicz ΔX, S0,S1,ΔS oraz T0,T1,ΔT. Zachowaj znak różnicy i nie zastępuj go wartością bezwzględną.
2. Wskaż te same pary obserwacji, w których ΔS=0 przy niezerowym ΔX. Czy ΔT pokaże różnicę w każdym z tych przypadków? Uzasadnij na konkretnych wartościach.
3. Znajdź parę, w której ΔT=0 przy niezerowym ΔX, a skala S pokazuje zmianę. Opisz, czego dotyczy stwierdzenie „brak zmiany”, jeśli mamy jedynie punkty T. 
4. Wybierz dwie plansze z tym samym ΔS=0, lecz przeciwnym znakiem ΔX. Przygotuj wyjaśnienie, dlaczego na podstawie samej różnicy S nie można przypisać kierunku zmiany.
5. Oblicz średnią ΔX, średnią ΔS i średnią ΔT dla pięciu plansz. Nie utożsamiaj tych średnich, ponieważ różnica po ograniczeniu nie musi odpowiadać różnicy wartości źródłowej. Powiedz, jak skala może zmienić opis rozkładu zmian. Nie odnosi się to do efektu terapii.

## 📝 Zadanie 3. Wersja skali i nieodwracalność (20 min)

Archiwum zawiera trzy pary kart. Pierwszy zapis z każdej pary jest odczytem S, drugi odczytem T. Nie podano pełnej wartości X:

| para | zapis S | zapis T |
|---|---:|---:|
| C1 | 4 | 3 |
| C2 | 2 | 0 |
| C3 | 4 | 4 |

A. Załóż najpierw, że dla każdej pary obie etykiety dotyczą tej samej niezmienionej planszy, a X mieści się w umownym zakresie 0–10. Wyznacz zbiór możliwych wartości X dla każdej etykiety osobno, a następnie ich część wspólną.
B. Ustal, w której parze udało się odtworzyć pojedynczą wartość X, w której pozostaje niepewność. Nie wyznaczaj średniej zbioru jako „prawdziwej” wartości, jeśli brak dodatkowej informacji.
C. Załóż teraz, że pierwsza etykieta jest wcześniejsza, druga późniejsza i istnieje możliwość zmiany X. Dla C2 podaj dwie historie zgodne z etykietami: jedną bez zmiany X i drugą ze zmianą. Dla C3 podaj dwa różne kierunki zmiany X, które pozostawiłyby oba wyniki skrajne. Odróżnij historię obiektu od zmiany sposobu opisu.
D. Redaktor przeliczył S i T do procentów maksymalnej wartości 4. Czy ten wspólny sposób zapisu wyrównuje reguły? Przelicz C1 i wyjaśnij, dlaczego 100% S i 75% T mogą opisywać tę samą planszę bez żadnej zmiany X. 
E. Przygotuj kartę metadanych zawierającą nazwę skali, wersję, zakres, definicję granic, moment zapisu i informację o tym, czy obie etykiety opisują ten sam stan. Nie dodawaj danych osobowych lub realnych charakterystyk klinicznych.

## 📝 Zadanie 4. Wybór formatu do pytania o plansze (20 min)

W archiwum klubu planszowego istnieją dwa zestawy papierowe zawierające dane X, nie ludzi. Zestaw P: X=0,1,2,3. Zestaw Q: X=4,5,6,7. Pytanie A brzmi: „Czy da się rozróżnić kolejność plansz w P za pomocą punktów?”. Pytanie B analogicznie dotyczy Q. Pytanie C: „Czy cztery karty Q mogą przy niezmienionym wzorze S zachować cztery odrębne wyniki?”.

A. Oblicz wyniki każdej karty w S i T. Wskaż, czy można odczytać wszystkie cztery poziomy X w każdym zbiorze. 
B. Policz liczbę różnych kategorii rezultatu, które są obserwowane w każdym połączeniu zbiór–skala. Dla P w T wyjaśnij, co dzieje się z trzema najniższymi kartami, a dla Q w S – z wszystkimi czterema kartami. 
C. Wyjaśnij, dlaczego twierdzenie „T jest zawsze bardziej szczegółowa” jest fałszywe w papierowym modelu. Zamiast rankingu skali przygotuj opis „T rozróżnia ... przy ...; S rozróżnia ... przy ...”.
D. Zaproponuj trzecią wymyśloną skalę U=X dla 0≤X≤7, U=7 dla X>7. Porównaj wyniki dla obu zestawów, a następnie dla zbioru X=7,8,9,10. Wskaż, że rozszerzenie skali przesuwa, lecz nie usuwa ograniczenia brzegowego. Nie jest to propozycja zmiany rzeczywistego narzędzia klinicznego.
E. Ułóż dwu- lub trzyzdaniową notatkę, która odróżni rozróżnialność na danym zakresie od walidacji całego narzędzia i od porównywania osób.

## 📝 Zadanie 5. Równe średnie, odmienne rozkłady (20 min)

Trzy zestawy pięciu kart posiadają następujące wartości X:
- D1: 0,1,2,3,4.
- D2: 2,2,2,2,2.
- D3: 0,0,2,5,8.

Oblicz średnią wyniku S w każdym zestawie i liczbę kart na podłodze i suficie. Następnie oblicz te same wskaźniki dla T. Czy równa średnia S dla dwóch lub więcej zestawów oznacza ten sam rozkład? Czy oznacza identyczne średnie X? Przygotuj tabelę rozkładu dla wszystkich trzech S, zaznacz różnicę przy brzegach. Wyjaśnij, dlaczego średnia sama nie rozstrzyga kwestii skupienia. Własnymi słowami napisz notatkę odbiorcy: „Wynik punktowy to ograniczona reprezentacja modelu; przy brzegach i po zmianie wersji potrzebna jest ostrożna interpretacja w granicach zakresu i danych.” Nie proponuj rzeczywistych klinicznych progów, sposobów badania lub działania wobec pacjenta.

## 📚 Źródła i multimedia

- COSMIN, [Manual Version 2.0](https://www.cosmin.nl/wp-content/uploads/COSMIN-manual-V2_final.pdf), EN, publikacja katalogowa ok. 2025, metodologiczne rozróżnienie konstruktu, narzędzia i interpretowalności; nie wykorzystujemy realnych przykładów lub kryteriów klinicznych.
- COSMIN, [I'm deciding what to measure](https://www.cosmin.nl/finding-right-tool/deciding-outcome-measure/), EN, data nieustalona; definicja zakresu konstruktu.
- PsychExamReview, [Skewness: Floor & Ceiling Effects](https://www.youtube.com/watch?v=4AIxGwBjKI0), EN, 20.09.2023, niezależny film dydaktyczny; pojęcia skupienia przy brzegach, nie wytyczna medyczna.
- Khan Academy, [Tabele częstości i wykresy kropkowe](https://pl.khanacademy.org/math/pre-algebra/pre-algebra-math-reasoning/pre-algebra-frequency-dot-plot/v/frequency-tables-and-dot-plots), PL, data nieustalona, film: prezentacja rozkładu.
- Khan Academy India, [Histogram with class marks](https://en.khanacademy.org/math/class-8-tg/xc1c312da8d7d0ce2%3Afrequency-distribution-tables-and-graphs/xc1c312da8d7d0ce2%3Ahistogram-and-interpretation-of-histogram/v/histogram-with-class-marks), Indie, EN metadane, data nieustalona, film: grupowanie zakresów.
- Khan Academy, [Interpreting a histogram](https://www.khanacademy.org/math/statistics-probability/displaying-describing-data/quantitative-data-graphs/v/interpreting-histograms), EN, data nieustalona, film: interpretacja rozkładu. W naszej pracy kategorie dyskretne prezentujemy w tabeli lub słupkach, nie jako dane ciągłe.

Metadane sprawdzono 26.12.2026. Nie odtworzono filmów; wyłącznie publiczne odsyłacze, licencje i regionalna dostępność niepotwierdzone. Nie skopiowano cudzych wykresów, nagrań ani muzyki. Własna grafika i animacja bez dźwięku.
