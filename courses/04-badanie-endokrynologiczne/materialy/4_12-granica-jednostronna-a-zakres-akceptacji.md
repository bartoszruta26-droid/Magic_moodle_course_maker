# 4.12. Górna granica statystyczna nie sprawdza dolnej granicy akceptacji

**Cel:** zestawić zakres akceptacji z jednostronnym lub dwustronnym przedziałem tolerancji, bez obiecywania zgodności wszystkich przyszłych wyników.

## Teoria
Jednostronna górna granica tolerancji odpowiada na pytanie, jaki udział rozkładu znajduje się poniżej granicy przy zadanej ufności. Nie daje osobnego wniosku o dolnym ogonie. Dwustronny przedział tolerancji obejmuje z ustaloną ufnością co najmniej zadany udział wyników między dwiema granicami, przy założeniach przyjętej metody. Zakres akceptacji określa wymaganie, a nie pochodzi automatycznie z rozkładu odczytów.

## Przykład rozwiązany
Niekliniczny czujnik ma zakres akceptacji 30–50 j.u. W fikcyjnym raporcie górna granica tolerancji wynosi 48 j.u. z pokryciem co najmniej 90% przy ufności 95%. Ponieważ 48 ≤ 50, ten wynik wspiera deklarację, że co najmniej 90% odczytów nie przekracza 50 j.u. Nie wspiera sam w sobie deklaracji, że 90% mieści się w 30–50: część odczytów może być poniżej 30. Nie chodzi też o gwarancję dla pojedynczej przyszłej obserwacji.

## Zadanie
Dla dwóch innych fikcyjnych czujników z tym samym zakresem akceptacji raport podaje dwustronne przedziały tolerancji o pokryciu co najmniej 90% przy ufności 95%: A ma 32–47 j.u., a B ma 28–46 j.u. Który raport wspiera deklarację, że co najmniej 90% odczytów mieści się w 30–50 j.u.? Czy w drugim przypadku dowiedziono, że udział jest mniejszy niż 90%?

## Odpowiedź i uzasadnienie
Tylko raport A wspiera taką deklarację przy założeniach metody: cały przedział 32–47 zawiera się w 30–50, więc odczyty objęte jego pokryciem nie wychodzą poza wymaganie. Dla B część przedziału jest poza wymaganą dolną granicą, dlatego ten przedział nie pozwala obiecać pokrycia 90% wewnątrz zakresu. Nie mówi jednak, jak dużo wyników leży między 28 a 30, więc nie dowodzi też, że zakresu nie spełnia 90% odczytów.

Wartości są fikcyjne. To nie zakres kliniczny, rozpoznanie ani kwalifikacja próbki. [NIST: jednostronne i dwustronne przedziały tolerancji a wymagania techniczne](https://itl.nist.gov/div898/handbook/prc/section2/prc263.htm).
