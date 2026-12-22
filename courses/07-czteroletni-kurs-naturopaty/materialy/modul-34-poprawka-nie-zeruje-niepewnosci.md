# Moduł 34. Poprawka zmienia liczbę, lecz nie usuwa niepewności

**Cel:** dobierzesz znak poprawki do oszacowanego przesunięcia i oddzielisz wynik po poprawce od jego niepewności.

## Teoria

Według VIM poprawka kompensuje oszacowany efekt systematyczny. Może być dodawaną liczbą, mnożnikiem lub wynikać z tabeli. Tutaj przyjmujemy wyłącznie model ze stałym przesunięciem: jeśli wskazanie jest systematycznie zawyżone o 2, dodajemy poprawkę −2. Poprawka oparta na oszacowaniu nie daje pewności, że wynik jest bezbłędny. Sama poprawka nie jest też adiustacją: w tym modelu zmieniamy zapis obliczonego wyniku, nie przyrząd.

## Rozwiązany przykład

Papierowa karta podaje wskazanie 22 jednostki i oszacowane zawyżenie o 2. Po dodaniu −2 wynik wynosi **20**. Z tego działania nie wynika niepewność równa zero. Ocena niepewności powinna nadal uwzględnić, że przesunięcie tylko oszacowano, oraz inne istotne składowe pomiaru.

## Zadanie

Karta A ma wskazanie 29 i oszacowane zaniżenie o 1 w swoim zakresie. Karta B ma wskazanie 32 i oszacowane zawyżenie o 2 w swoim zakresie. Podaj oba wyniki po poprawce. Czy ich równość dowodzi, że dokładność lub niepewność też są równe? Na nowej karcie C znamy wskazanie 29, ale nie znamy warunków: czy wolno automatycznie użyć poprawki z A?

## Odpowiedź i uzasadnienie

A: **29 + 1 = 30**. B: **32 − 2 = 30**. Równość liczb po poprawce nie mówi, jak dobrze oszacowano oba przesunięcia ani jaki był rozrzut. Nie zakładamy równej ani zerowej niepewności. A nie daje poprawki dla C bez potwierdzenia, że można ją stosować w tych warunkach i tym zakresie.

Źródła: JCGM VIM [2.53: poprawka](https://jcgm.bipm.org/vim/en/2.53.html) i [2.26: niepewność pomiaru](https://jcgm.bipm.org/vim/en/2.26.html). Liczby są fikcyjne; to nie procedura laboratoryjna.
