# Moduł 34. Strefa nieczułości nie jest krokiem wyświetlacza

**Cel:** w modelu pomiaru wyznacz z próby w obu kierunkach szerokość strefy nieczułości i oddziel ją od rozdzielczości wyświetlacza.

## Teoria

Rozdzielczość wyświetlacza dotyczy najdrobniejszej rozróżnialnej różnicy między jego wskazaniami. Strefa nieczułości dotyczy natomiast **wejścia**: dla pewnego przedziału zmian w obu kierunkach nie widać wykrywalnej zmiany wskazania. W tej makiecie podano znane, dokładne granice przedziału; przy rzeczywistej próbie o skończonym kroku nie należy mylić ostatnich zbadanych punktów z dokładną granicą.

## Rozwiązany przykład

Papierowy model pokazuje kolejne liczby co 0,1 jednostki. Przy tej samej procedurze wskazanie pozostaje takie samo dla wszystkich wartości wejścia od 19,7 do 20,3 włącznie; tuż poniżej i powyżej reaguje. W tym modelu szerokość strefy wynosi 20,3 − 19,7 = 0,6 jednostki wejścia. Rozdzielczość ekranu to 0,1 jednostki wskazania. Identyczny odczyt na ekranie w dwóch punktach przedziału nie dowodzi identycznego wejścia.

## Zadanie

Druga makieta wyświetla różnice co 0,05 jednostki. W obu kierunkach nie reaguje na zmiany wejścia wewnątrz ustalonego przedziału od 9,8 do 10,4 włącznie. Podaj szerokość strefy i krok wskazania. Czy z identycznego odczytu przy wejściach 9,9 i 10,3 wynika, że wejście nie zmieniło się? Czy z tej próby wynika, że strefa jest symetryczna wokół wartości 10?

## Odpowiedź i uzasadnienie

Szerokość to 10,4 − 9,8 = **0,6 jednostki wejścia**. Krok wskazania to **0,05 jednostki odczytu**. Oba wejścia mieszczą się w strefie, ale różnią się o 0,4; ekran tego nie pokazuje. Względem 10 dolna granica jest odległa o 0,2, górna o 0,4, więc względem tej wartości przedział nie jest symetryczny.

Źródła: [JCGM VIM 4.15: rozdzielczość wyświetlacza](https://jcgm.bipm.org/vim/en/4.15.html), [JCGM VIM 4.17: strefa nieczułości](https://jcgm.bipm.org/vim/en/4.17.html). Przykłady są modelowe i nie podają kryteriów dla rzeczywistych urządzeń.
