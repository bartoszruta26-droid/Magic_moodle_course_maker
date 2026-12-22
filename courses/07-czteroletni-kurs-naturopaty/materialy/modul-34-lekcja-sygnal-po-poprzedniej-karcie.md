# Moduł 34. Tło czy ślad po poprzednim odczycie?

**Cel:** z dwóch fikcyjnych sekwencji odczytów rozpoznaj, czy dodatkowy sygnał pojawia się szczególnie po wysokim odczycie, i opisz, czego to jeszcze nie dowodzi.

## Teoria

Stałe tło dawałoby zbliżony odczyt kart pustych niezależnie od poprzedniej karty. Efekt przeniesienia (carry-over) oznacza natomiast, że ślad z poprzedniej pozycji może zmienić kolejny odczyt. W papierowej makiecie wyobraź sobie czytnik, który może zapamiętać część poprzedniego sygnału. Porównanie wskazań tego samego rodzaju pustej karty w różnych miejscach pozwala zauważyć zależność od kolejności. Sama obserwacja nie mówi, jaki mechanizm w rzeczywistości za nią odpowiada.

## Rozwiązany przykład

W modelu A pusta karta przed wysokim odczytem pokazuje 2, pierwsza pusta karta po nim pokazuje 8, a kolejna pusta znów 2. Po odczycie niskim pusta karta pokazuje 2. Nadwyżka po wysokim odczycie wynosi **8 − 2 = 6 punktów** w tej próbie. Wzorzec pasuje do przejściowego śladu poprzedniej karty lepiej niż do tła równego 2, ale nie pozwala ustalić uniwersalnej poprawki dla wszystkich odczytów.

## Zadanie

Na fikcyjnej karcie kontroli są dwa zestawy:

| Zestaw | Pusta przed próbą | Pusta bezpośrednio po wysokim odczycie | Druga pusta po wysokim | Pusta bezpośrednio po niskim |
|---|---:|---:|---:|---:|
| B | 3 | 10 | 4 | 4 |
| C | 5 | 5 | 5 | 5 |

Porównaj pierwszą pustą kartę po wysokim odczycie z pustą kartą po niskim. W którym zestawie widać wzorzec zależny od poprzedniego odczytu? Czy można zalecić odejmowanie tej różnicy od wszystkich wyników?

## Odpowiedź i uzasadnienie

B: różnica wynosi **10 − 4 = 6 punktów** i maleje do poziomu 4 przy kolejnej pustej karcie. Taki wzorzec daje podstawę do sprawdzenia wpływu poprzedniej karty. C: różnica wynosi **0**; w tym zestawie widać stały odczyt tła 5, ale nie dowód braku efektu w każdej innej sytuacji. Nie odejmujemy automatycznie sześciu punktów: opisuje to jeden warunek w fikcyjnej sekwencji, nie własność wszystkich odczytów.

Źródło pojęcia: [ICH M10, sekcja 3.2.6, wersja końcowa w EMA](https://www.ema.europa.eu/en/documents/scientific-guideline/ich-guideline-m10-bioanalytical-method-validation-step-5_en.pdf). Ćwiczenie dotyczy papierowych kart, nie pracy z próbkami lub walidacji wyposażenia.
