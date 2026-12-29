# 13.5. Ocena wiarygodności badań — znak i wielkość oszacowania

> Zakres niekliniczny: warsztat krytycznej lektury pojęć statystycznych. Wszystkie liczby odnoszą się do wymyślonych kart żetonów, nie do osób, badań, wyników laboratoryjnych ani metod leczniczych. Nie jest to instrukcja projektowania badań ani interpretacji wyników klinicznych. Przed wykorzystaniem w rzeczywistym nauczaniu wymagana recenzja specjalisty.

## 🎯 Cele

Po zakończeniu czytelnik rozróżnia pomyłkę kierunku od wyolbrzymienia wielkości; identyfikuje, który zbiór stanowi mianownik dla ustalonego udziału; rozpoznaje wpływ zastanej selekcji na opis fikcyjnej tablicy. Potrafi też wyjaśnić, dlaczego znajomość wyniku i jego znaku nie wystarcza do wyznaczenia błędu bez przyjętego punktu odniesienia. Nie projektuje rzeczywistych badań ani nie wnioskuje o skuteczności jakiejkolwiek interwencji.

## Dwie odrębne osie

Gelman i Carlin w artykule z 2014 r. zwrócili uwagę na dwie różne konsekwencje niepewności oszacowania. Pierwszą jest możliwość błędnego znaku, drugą przesadna wielkość oszacowania. Dwie te właściwości dotyczą relacji względem założonej wartości odniesienia. W artykule są rozpatrywane w kontekście oszacowań spełniających określony warunek selekcji. Niniejszy model nie odwzorowuje tego warunku statystycznego: korzysta wyłącznie z nadanych z góry znaczników kart. Pokazuje logikę warunkowania, nie metodę obliczania mocy badania.

Oś S dotyczy kierunku. W papierowej galerii przyjmujemy umownie wartość wzorca r równą +2. Karta x = −3 ma przeciwny znak, chociaż jej wartość bezwzględna nie jest szczególnie duża. Karta x = +6 ma właściwy znak, lecz pokazuje trzy razy większy moduł. Znajomość jednej osi nie rozstrzyga drugiej. Karta −6 jednocześnie zmienia kierunek i powiększa moduł. Karta +2 jest identyczna z umownym wzorcem pod względem obu osi. Można wykorzystać ten prosty język do opisu relacji liczb bez przypisywania im klinicznego znaczenia.

W modelu r jest stałą podaną w zadaniu, a nie odgadniętą wartością na podstawie tych samych kart. Udział znaków przeciwnych w danym niepustym zbiorze liczony jest jako liczba kart o znaku przeciwnym dzielona przez liczebność tego zbioru. Moduły można opisać przez iloraz |x|/|r|. Gdy r nie jest zerem i wszystkie karty są jednakowo ważone, średnia tych ilorazów jest opisem danej tablicy. Iloraz poniżej jedności oznacza mniejszy moduł, nie wyolbrzymienie. Zero jako obserwacja nie posiada znaku dodatniego ani ujemnego; w ćwiczeniu oznaczamy je oddzielnie. Zerowy wzorzec nie daje podstaw do wyznaczenia opisanego ilorazu.

| Symbol | Znaczenie w tym ćwiczeniu | Co nie wynika samo z oznaczenia |
|---|---|---|
| r | ustalony umowny wzorzec niezerowy | prawdziwość empiryczna |
| x | liczba na karcie | prawidłowy kierunek |
| Z | znacznik obecności w wystawie | wiarygodność karty |
| S | przeciwny znak względem r | duży moduł |
| M | iloraz modułów względem r | zgodność znaku |

![Cztery pola: wzorzec, kierunek, moduł, wybór kart](mapa.svg)

~~~mermaid
flowchart TD
 A["📌 Jawny r"] --> B["↔️ Porównanie znaku"]
 A --> C["📏 Porównanie modułu"]
 D["🏷️ Znacznik Z nadany w zadaniu"] --> E["Zbiór wystawiony"]
 B --> F["Opis S w znanym zbiorze"]
 C --> G["Opis M w znanym zbiorze"]
 E --> F
 E --> G
~~~

Alternatywa: najpierw podano r. Każdą kartę można porównać w dwóch niezależnych wymiarach: znak oraz moduł. Znacznik Z mówi, do jakiej części zastanego katalogu należy karta. Opisy S i M podajemy wraz z nazwą tej części. Ani ilustracja, ani liczby nie opisują rzeczywistej procedury naukowej.

## Warunki i granice

Selekcja może zmienić oba opisy, jeden z nich albo żaden. To nie jest twierdzenie o tym, że każda forma filtrowania zwiększa błąd. W ćwiczeniu mamy pełny katalog i znamy znacznik wszystkich kart; w realnej publikacji takie dane mogą nie być dostępne. Nie wolno więc zastępować wartości nieznanej wynikiem z przykładu. Sama wielkość oszacowania nie jest miarą jakości całego badania. Również właściwy znak nie dowodzi niezależności obserwacji, odpowiedniego doboru porównania ani poprawności raportowania.

W ustalonym modelu rozróżniamy średnią modułów od modułu średniej. Dodatnie i ujemne karty mogą się znosić przy sumowaniu, lecz ich moduły nie znikają. Jest to własność operacji matematycznych, a nie ocena przydatności wyniku.

Źródła i ograniczenia: [Gelman i Carlin, Beyond Power Calculations, 2014](https://doi.org/10.1177/1745691614551642), [Columbia University, Gelman, Hill i Yajima – slajdy dotyczące wielokrotnych porównań](https://sites.stat.columbia.edu/gelman/presentations/multiple_minitalk2.pdf). Własne liczby, własna grafika, żaden przykład z artykułu nie jest przeniesiony do ćwiczenia. Materiał skupia się na rozumieniu dwóch odrębnych osi błędu, nie na doborze progu, populacji, aparatury lub modelu klinicznego.

- [Praktyka: sześć stacji](praktyka.md)
- [Klucz i samoocena](prowadzacy.md)
- [Multimedia oraz interaktywna mapa H5P](media.md)
