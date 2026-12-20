# Lekcja 4.1. Wspólna składowa a niepewność różnicy

**Cel:** Na dwóch fikcyjnych odczytach obliczysz niepewność standardową różnicy i wskażesz, kiedy wspólne przesunięcie może się odjąć.

Uzupełnienie [modułu 4.1](../course.md) i [lekcji o niepewności standardowej i rozszerzonej](4_1_lekcja_niepewnosc_standardowa_a_rozszerzona.md). Liczby są umowne i nie opisują pacjenta ani progu klinicznego.

## Teoria

Wyobraź sobie dwa odczyty z tej samej linijki, której zero jest przesunięte. Jeżeli oba odczyty zyskują dokładnie ten sam składnik, odejmowanie usuwa go z różnicy. Nie usuwa jednak innych składników, np. niezależnego rozrzutu przy każdym odczycie. Wspólna nazwa testu ani ten sam sprzęt nie wystarczą, aby założyć, że błędy są wspólne w tym samym stopniu.

Dla różnicy d = B − A wariancja w modelu pomiaru to **u²(d) = u²(A) + u²(B) − 2 × cov(A, B)**. Jej pierwiastek to niepewność standardowa u(d). Kowariancja opisuje wspólny kierunek wahań: dodatnia zmniejsza niepewność różnicy względem modelu z zerową kowariancją; ujemna ją zwiększa. Niepewność jest wyrażana w jednostce odczytu, a wariancja i kowariancja w jej kwadracie.

## Przykład rozwiązany

Fikcyjne odczyty to A = 10 i B = 15. Każdy ma wspólną, identyczną składową o niepewności standardowej 2 i własną, niezależną składową o niepewności 1. W tym modelu u²(A) = u²(B) = 5, a cov(A, B) = 4. Różnica to **5**, a jej niepewność to √(5 + 5 − 8) = **około 1,41**. Gdyby zignorować wspólną składową i przyjąć kowariancję zero, wyszłoby około 3,16.

## Zrób samodzielnie

W drugim przykładzie A = 40, B = 48, u(A) = 3, u(B) = 4. Rozważ kolejno kowariancję 0, +6 i −6 (w jednostkach do kwadratu).

1. Oblicz różnicę i jej niepewność standardową we wszystkich trzech modelach.
2. Czy zmiana kowariancji zmienia samą różnicę? Czy informacja „odczyty wykonano tym samym aparatem” pozwala wybrać jeden z modeli?

## Odpowiedź i uzasadnienie

1. Różnica zawsze wynosi **8**. Dla kowariancji 0 niepewność to √25 = **5**; dla +6 to √13 ≈ **3,61**; dla −6 to √37 ≈ **6,08**.
2. **Nie** w obu przypadkach. Obliczyliśmy różne miary niepewności tego samego wyniku. Do wyboru modelu potrzebna jest wiedza o tym, które składowe są wspólne, w jakim stopniu i z jakim znakiem. Bez tego nie utożsamiamy danych z pomiarem niezależnym ani z całkowitym znoszeniem się błędu. Sama różnica nie rozstrzyga o rozpoznaniu.

**Źródło:** [NIST Technical Note 1297, dodatek A: prawo przenoszenia niepewności, równanie A-3](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty).
