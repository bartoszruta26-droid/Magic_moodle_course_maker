# 1.3. Tyle samo impulsów, ale nie zawsze równocześnie

**Cel:** na papierowym modelu dwóch sygnałów rozróżnisz ich indywidualną częstość od liczby okien, w których sygnały występują razem.

## Teoria

Samo stwierdzenie „każdy sygnał występuje w połowie okien” nie mówi, czy sygnały są równoczesne. W uproszczonym modelu odpowiedź zachodzi wyłącznie, gdy w tym samym oknie obecne są A i B. To reguła logiczna „A i B”: jeśli zabraknie jednego z nich, nie zapisujemy odpowiedzi. Jest to założenie o papierowym modelu regulacji, a nie twierdzenie o określonym hormonie. Gdy układ pamięta wcześniejszy sygnał, wyniki mogą być inne.

## Przykład rozwiązany

Podziel kartkę na cztery równe okna. W obu seriach wpisz A = 1, 1, 0, 0. W pierwszej serii wpisz B = 1, 1, 0, 0, a w drugiej B = 0, 0, 1, 1. Oba sygnały w obu seriach są obecne w dwóch z czterech okien. W pierwszej odpowiedź pojawia się dwa razy, w drugiej ani razu. Nie da się jej policzyć tylko ze średniej każdego sygnału.

## Ćwiczenie samodzielne

W sześciu oknach A ma wartości 1, 0, 1, 0, 1, 0. W wariancie P sygnał B ma wartości 1, 0, 0, 1, 1, 0; w wariancie Q sygnał B ma wartości 0, 1, 0, 1, 0, 1. Wypisz okna wspólnej obecności oraz liczbę odpowiedzi. Co dałaby inna reguła: „wystarczy A lub B, także wtedy, gdy są oba”?

## Odpowiedź i uzasadnienie

A i B pojawiają się po trzy razy w każdym wariancie. Przy regule „i” wariant P daje odpowiedź w oknach **1 i 5**, a Q w żadnym. Przy regule „lub” P daje odpowiedź w **czterech** oknach (1, 3, 4, 5), a Q w **sześciu**. Te same częstości wejściowe nie definiują wyniku bez wiedzy o czasie i o regule łączenia. Bez danych z rzeczywistego układu nie rozstrzygamy na tej podstawie, jak działa oś hormonalna.

Źródło reguł logicznych: [NIST SP 500-304, definicje operacji logicznych](https://www.nist.gov/system/files/documents/2016/12/13/draft_nist_sp_500_304_with_errata_rev_1.pdf#page=22). Model przedziałów jest autorskim ćwiczeniem papierowym.
