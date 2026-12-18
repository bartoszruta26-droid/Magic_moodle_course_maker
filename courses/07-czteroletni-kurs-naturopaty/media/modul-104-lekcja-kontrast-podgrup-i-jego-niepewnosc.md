# Moduł 104. Dwie podgrupy: jak policzyć niepewność różnicy efektów

**Cel:** obliczysz różnicę dwóch niezależnych oszacowań efektu i jej przybliżony przedział ufności.

## Teoria

Dwa pytania wymagają dwóch porównań. „Czy oszacowanie efektu w podgrupie A różni się od zera?” nie jest tym samym co „Czy efekt różni się między A i B?”. W drugim pytaniu liczymy **kontrast**: oszacowanie A minus oszacowanie B. Przedział dla tego kontrastu opiera się na niepewności obu oszacowań, a nie na zestawieniu etykiet „istotne” i „nieistotne”.

W tym papierowym ćwiczeniu oszacowania są niezależne, mierzone w tej samej skali, a przybliżenie normalne jest założeniem modelu. Jeśli SE oznacza błąd standardowy oszacowania, to błąd standardowy różnicy wynosi √(SE_A² + SE_B²). Przybliżony przedział 95% to kontrast ± 1,96 × błąd standardowy różnicy. Jeśli obie podgrupy korzystają z tych samych uczestników albo ze wspólnej grupy porównawczej, nie wolno po prostu przyjąć niezależności: do wariancji różnicy wchodzi też kowariancja.

## Rozwiązany przykład

W fikcyjnym zadaniu na punkty oszacowanie efektu A wynosi +4 (SE = 1), a B również +4 (SE = 3). Indywidualny przedział A to około [2,04; 5,96], a B około [−1,88; 9,88]. Tylko ten drugi obejmuje zero, ale oba oszacowania punktowe są identyczne.

Kontrast A − B wynosi 0. Jego błąd standardowy to √(1² + 3²) ≈ 3,16. Otrzymujemy przedział około **[−6,20; 6,20]**. To nie dowód równości efektów. Przedział pokazuje, że dane nie rozstrzygają nawet znaku różnicy.

## Ćwiczenie

Fikcyjna podgrupa C: +7 pkt (SE = 1). Fikcyjna niezależna podgrupa D: +3 pkt (SE = 2). Obie używają tej samej skali, punktu końcowego i sposobu oszacowania.

1. Oblicz kontrast C − D i jego błąd standardowy.
2. Oblicz przybliżony przedział 95%, zaokrąglając dopiero końce do dwóch miejsc.
3. Napisz jedno zdanie o tym, czego można się dowiedzieć o znaku różnicy. Co zmieniłoby się w sposobie liczenia, gdyby C i D korzystały ze wspólnych danych grupy porównawczej?

## Klucz i uzasadnienie

1. Kontrast to **+4 pkt**. Błąd standardowy: √(1² + 2²) = √5 ≈ **2,24 pkt**.
2. Dokładniej: 4 ± 1,96 × √5 daje około **[−0,38; 8,38] pkt**.
3. Punktowe oszacowanie wskazuje większy efekt w C, ale przedział obejmuje zero i niewielkie wartości ujemne, więc kierunek różnicy nie jest rozstrzygnięty. Przy wspólnych danych trzeba uwzględnić zależność między oszacowaniami, np. użyć modelu, który wyznacza kontrast i jego błąd z odpowiednią kowariancją. Fikcyjne liczby nie mówią nic o skuteczności rzeczywistej interwencji.

Materiał rozwija [kartę odczytu podgrup](1_7_karta_odczytu_podgrup.csv): z rozpoznania właściwego pytania przechodzi do policzenia kontrastu. Źródło zasady porównywania podgrup: [Cochrane Handbook, rozdział 10, punkt 10.11.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10#section-10-11-3). Wzór w lekcji jest uproszczeniem dla dwóch niezależnych oszacowań, nie procedurą dla każdej metaanalizy.

[Program: rok IV, semestr VIII, moduł 104](../course.md#rok-iv--semestr-viii).
