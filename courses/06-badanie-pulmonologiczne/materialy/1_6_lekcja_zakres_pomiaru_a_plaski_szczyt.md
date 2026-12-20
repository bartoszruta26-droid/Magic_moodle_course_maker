# 1.6. Zakres pomiarowy a płaski szczyt na wykresie

**Cel:** rozpoznasz w fikcyjnej karcie pomiaru różnicę między najwyższą możliwą wartością na ekranie a zakresem, dla którego podano niepewność.

## Teoria

**Zakres wskazań** dotyczy wartości możliwych do pokazania. **Zakres pomiarowy** opisuje wartości, które system może zmierzyć z określoną niepewnością i w określonych warunkach. Nie muszą być jednakowe. W modelu obcinającym sygnał wartości większe od górnego limitu są zapisywane jako ta sama liczba. Płaski szczyt na tym limicie może więc wynikać z obcięcia albo z rzeczywiście stałej wartości. Sam zrzut wykresu nie rozwiązuje tej niejednoznaczności.

## Rozwiązany przykład

Fikcyjny tor przepływu pokazuje do 6,0 L/s, lecz niepewność określono dla 0–5,0 L/s. Model zapisuje wszystko powyżej 6,0 L/s jako 6,0 L/s. Dwa różne sygnały wejściowe: **5,5 → 6,0 → 6,0** i **5,5 → 6,4 → 7,1** dają to samo wskazanie **5,5 → 6,0 → 6,0 L/s**. Z samego wskazania nie odtworzymy szczytu. Nawet wskazanie 5,5 L/s, choć nie jest obcięte w tym modelu, leży poza zakresem opisanej niepewności.

## Zrób samodzielnie

W drugim modelu zakres pomiarowy kończy się na 4,0 L/s, a obcięcie wskazań pojawia się powyżej 5,0 L/s. Zapis to 3,8 → 4,7 → 5,0 → 5,0 L/s.

1. Które wskazanie mieści się w deklarowanym zakresie pomiarowym?
2. Czy 4,7 L/s jest już obcięte? Czy ma zadeklarowaną niepewność?
3. Podaj dwa różne ciągi wejściowe, które mogły dać końcowe dwa wskazania. Napisz jedno zdanie, które uczciwie opisuje te dane.

### Odpowiedź i uzasadnienie

1. **3,8 L/s**, przy zachowaniu pozostałych określonych warunków.
2. **Nie ma obcięcia w modelu, lecz nie ma też deklaracji niepewności** dla 4,7 L/s, bo to więcej niż 4,0.
3. Na przykład **5,0 → 5,0** i **5,1 → 5,8 L/s**. Opis: „Dwa ostatnie wskazania leżą na limicie zapisu; rzeczywistej wartości szczytowej nie można z nich jednoznacznie ustalić”.

To zadanie dotyczy syntetycznego toru i nie jest instrukcją obsługi aparatu ani oceny osoby badanej. Źródła pojęć: JCGM VIM [4.3](https://jcgm.bipm.org/vim/en/4.3.html) i [4.7](https://jcgm.bipm.org/vim/en/4.7.html).
