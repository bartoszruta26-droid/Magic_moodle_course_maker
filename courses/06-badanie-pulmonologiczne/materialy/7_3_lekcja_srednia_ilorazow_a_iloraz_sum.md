# 7.3. Dwa lokalne ilorazy V/Q nie wystarczą do obliczenia ilorazu sum

**Cel:** obliczysz stosunek całkowitej wentylacji do całkowitej perfuzji w modelu i odróżnisz go od zwykłej średniej dwóch lokalnych stosunków.

## Teoria

Wentylacja V to dopływ powietrza, perfuzja Q to przepływ krwi. Na papierze traktujemy je jako dwie wielkości mierzone w tej samej jednostce objętości na czas. W każdym polu obliczamy V/Q. Dla całego modelu najpierw dodajemy V ze wszystkich pól, osobno dodajemy Q, a potem dzielimy sumy. Jeśli w każdym polu Q jest dodatnie, można otrzymać ten sam wynik, ważąc lokalne ilorazy ich udziałami w łącznej perfuzji. Zwykła średnia daje obu polom tę samą wagę, nawet jeśli przepływa przez nie różna ilość.

## Rozwiązany przykład

Pole A ma V = 2 i Q = 4, a pole B ma V = 2 i Q = 1. Lokalne ilorazy to 0,5 oraz 2; ich zwykła średnia to 1,25. Iloraz całego modelu to (2 + 2)/(4 + 1) = 0,8. Pole A wnosi cztery piąte przepływu, więc wynik całkowity jest bliższy lokalnemu 0,5.

## Ćwiczenie samodzielne

W dwóch fikcyjnych mapach podano poniższe liczby.

| Mapa | Pole A: V, Q | Pole B: V, Q |
| --- | --- | --- |
| M | 1, 2 | 4, 2 |
| N | 1, 2 | 12, 6 |

1. Oblicz lokalne ilorazy i zwykłą średnią w M i N.
2. Oblicz iloraz sum dla M i N. Powiedz, kiedy i dlaczego pokrywa się on ze zwykłą średnią.
3. Na trzeciej mapie zachowano tylko dwa lokalne ilorazy, 0,5 i 2, bez wartości Q ani sum. Czy można z nich odtworzyć łączny iloraz?

## Odpowiedź i uzasadnienie

1. Obie mapy mają 0,5 i 2, więc zwykła średnia obu to 1,25.
2. M: 5/4 = 1,25, bo oba pola mają jednakowy Q. N: 13/8 = 1,625, bo pole B o wyższym ilorazie wnosi trzy czwarte Q. Lokalne ilorazy są takie same, lecz ich udziały w sumie różne.
3. Nie. Konieczny jest rozkład przepływu Q lub podanie obu sum. Same lokalne ilorazy nie wskazują wag.

Ani iloraz sum, ani średnia lokalnych ilorazów nie opisują same przez się wymiany gazowej ani nie ustalają rozpoznania. Wszystkie liczby są umowne i pochodzą z papierowego modelu.

Źródło pojęć: [NCBI Bookshelf, Physiology, Pulmonary Ventilation and Perfusion](https://www.ncbi.nlm.nih.gov/books/NBK539907/).
