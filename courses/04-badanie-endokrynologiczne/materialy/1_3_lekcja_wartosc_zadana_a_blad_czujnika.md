# 1.3. Wartość zadana, wskazanie i rzeczywisty stan układu

**Cel:** na papierowym modelu ujemnego sprzężenia zwrotnego odróżnisz zmianę celu od stałego błędu pomiaru.

## Teoria

W modelu ujemnego sprzężenia zwrotnego regulator porównuje wskazanie czujnika z wartością zadaną. Jeśli czujnik zawyża odczyt, regulator może zmniejszać rzeczywistą wartość aż do momentu, w którym wskazanie zrówna się z celem. Zgodność wskazania z nastawą nie gwarantuje więc zgodności rzeczywistej wartości z nastawą. To uproszczona analogia do rozdzielenia czujnika, celu i odpowiedzi, nie założenie o konkretnym hormonie.

## Przykład rozwiązany

W fikcyjnym modelu regulator dąży do wskazania 20, a czujnik dodaje stale 3 jednostki. Po ustabilizowaniu czujnik pokazuje 20, ale rzeczywista wartość to **17**. W innym modelu nastawa wynosi 17, a czujnik mierzy bez błędu. Rzeczywista wartość również wynosi **17**, lecz wskazanie i nastawa wynoszą 17. Ten sam rzeczywisty poziom nie mówi sam, czy zmienił się cel, czy zmienił się pomiar w pętli.

## Ćwiczenie samodzielne

W stabilnym stanie trzy makiety mają pary (wartość zadana; stały błąd czujnika): A (24; +4), B (20; 0), C (24; −2). Policz wskazanie czujnika i rzeczywistą wartość. Wskaż parę z takim samym odczytem, ale innym stanem, oraz parę z tym samym stanem, ale innym odczytem.

## Odpowiedź i uzasadnienie

Po ustabilizowaniu wskazania to **24, 20, 24**, bo w tym modelu dążą do nastawy. Rzeczywiste wartości to **20, 20, 26**: odejmujemy podpisany błąd od wskazania. A i C mają tę samą wartość wskazywaną przy różnym stanie; A i B mają ten sam stan przy różnych wskazaniach. Aby wyjaśnić niezgodność, potrzebujesz niezależnego pomiaru lub informacji o nastawie i błędzie czujnika. Nie interpretujemy w ten sposób prawdziwych wyników hormonalnych.

Źródło pojęcia ujemnego sprzężenia: [OpenStax, Anatomy and Physiology 2e, Homeostasis](https://openstax.org/books/anatomy-and-physiology-2e/pages/1-5-homeostasis). Liczby i przykłady są umowne.
