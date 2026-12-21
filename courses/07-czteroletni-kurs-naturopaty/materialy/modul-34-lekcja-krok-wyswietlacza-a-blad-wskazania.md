# Moduł 34, semestr III. Więcej cyfr nie oznacza mniejszego błędu

**Cel:** odróżnisz krok wyświetlacza od różnicy względem wartości odniesienia i pokażesz, co można stracić przez zaokrąglenie.

## Teoria

Rozdzielczość wyświetlacza opisuje, jak bliskie wskazania można na nim odróżnić. Ekran pokazujący kolejne wartości co 0,1 jednostki ma w tym ćwiczeniu krok 0,1. To nie znaczy, że każdy pomiar różni się od wartości odniesienia najwyżej o 0,1. Czujnik może mieć przesunięcie zanim liczba zostanie zaokrąglona. Dwa różne sygnały też mogą dostać ten sam napis na ekranie. W ćwiczeniu zaokrąglamy do najbliższego kroku i omijamy dokładne remisy.

## Przykład rozwiązany

W fikcyjnym modelu sygnały **12,44** i **12,46** różnią się tylko o 0,02. Po zaokrągleniu do 0,1 ekran pokazuje **12,4** i **12,5**, czyli różnicę 0,1. Ekran nie zwiększył różnicy w mierzonym zjawisku; wartości leżały po przeciwnych stronach granicy zaokrąglenia.

## Zadanie samodzielne

1. Jak ekran o kroku 0,1 pokaże **18,96** oraz **19,04**? Czy taki zapis dowodzi, że sygnały wejściowe były równe?
2. Fikcyjny wzorzec ma wartość **20,00**. Ekran A z krokiem 0,01 pokazuje **20,04**, a ekran B z krokiem 0,1 pokazuje **19,7**. Oblicz dla każdego różnicę „wskazanie minus wzorzec”. Który wynik jest bliższy wzorcowi w tej konkretnej próbie?
3. Czy z jednej próby możesz wnioskować, że dokładniejszy ekran zawsze oznacza dokładniejszy przyrząd?

## Odpowiedź i uzasadnienie

Obie pierwsze wartości zostaną pokazane jako **19,0** mimo różnicy wejściowej 0,08. A daje **+0,04**, B **−0,30**; w tym punkcie bliższe wzorcowi jest A. Jedna próba nie rozdziela zaokrąglenia, systematycznego przesunięcia ani zmienności wskazań. Nie uogólniaj wyniku na inne punkty, powtórzenia ani przyrządy. To pomiary laboratoryjne w jednostkach umownych, nie interpretacja zdrowotna.

Źródła pojęć: [JCGM VIM, 4.15: rozdzielczość wyświetlacza](https://jcgm.bipm.org/vim/en/4.15.html) oraz [2.13: dokładność pomiaru](https://jcgm.bipm.org/vim/en/2.13.html).
