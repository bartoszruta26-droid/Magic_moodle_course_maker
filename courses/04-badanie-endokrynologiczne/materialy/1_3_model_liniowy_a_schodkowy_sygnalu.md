# 1.3. Dwa sposoby połączenia odczytów, dwa wyniki po czasie

**Cel:** rozpoznawać, czy średnia po czasie wynika z pomiaru na całym odcinku, czy z założonego sposobu uzupełnienia luk.

## Teoria

W papierowej makiecie sygnału regulacyjnego odczyty punktowe można połączyć na różne sposoby. Model liniowy rysuje prosty odcinek od jednej wartości do następnej; średnia na nim jest średnią dwóch końców. Model schodkowy utrzymuje poprzednią wartość aż do następnego odczytu. Oba dopasowują się do punktów, ale opisują inne przebiegi. Do średniej po całym czasie każdy odcinek wnosi swoją średnią pomnożoną przez czas trwania.

## Rozwiązany przykład

W minutach 0 i 2 fikcyjny sygnał ma wartości 2 i 6. W modelu liniowym średnia od 0 do 2 wynosi (2 + 6)/2 = 4. W modelu schodkowym przez odcinek przed minutą 2 utrzymuje się 2, więc średnia wynosi 2. Pojedynczy punkt o wartości 6 na końcu nie dodaje odcinka o dodatniej długości. Same dwa odczyty nie wskazują, który model jest właściwy.

## Ćwiczenie samodzielne

Zapisano wartości 0 w minucie 0, 6 w minucie 1 i 3 w minucie 3. Oblicz średnią po czasie od minuty 0 do 3 dla obu modeli. Co zmienia dodatkowy wiarygodny odczyt 4,5 w minucie 2, jeśli sprawdzamy pierwotne modele, bez ich ponownego dopasowywania? Czy ten punkt dowodzi przebiegu liniowego na całym odcinku?

## Odpowiedź i uzasadnienie

Liniowo: pierwsza minuta ma średnią 3, a następne dwie minuty średnią 4,5. Średnia całości to (1 × 3 + 2 × 4,5)/3 = 4. Schodkowo: przez pierwszą minutę wartość wynosi 0, a przez następne dwie 6, więc (1 × 0 + 2 × 6)/3 = 4. Wyniki po czasie są w tym przykładzie równe, mimo różnego przebiegu. Odczyt 4,5 w minucie 2 zgadza się z pierwotnym modelem liniowym, a nie z pierwotnym schodkowym (który przewiduje 6). Nie potwierdza wszystkich wartości między próbkami; inne przebiegi także mogą przechodzić przez cztery punkty.

Źródło: [OpenStax, Calculus Volume 1, średnia funkcji na przedziale](https://openstax.org/books/calculus-volume-1/pages/5-key-terms). Makieta nie opisuje rzeczywistych stężeń, diagnozy ani leczenia.
