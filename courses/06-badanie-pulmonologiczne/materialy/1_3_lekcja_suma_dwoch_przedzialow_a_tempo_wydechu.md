# Lekcja 1.3. Gdy dwa przedziały opróżniają się w różnym tempie

**Cel:** Zsumujesz pozostałą objętość dwóch fikcyjnych przedziałów i sprawdzisz, czy całość traci tę samą część objętości w równych odstępach czasu.

Uzupełnienie [modułu 1.3](../course.md) i [lekcji o stałej czasowej](1_3_lekcja_stala_czasowa_a_koncowa_objetosc.md). To papierowy model bez danych pacjenta i bez instrukcji obsługi sprzętu.

## Teoria

W prostym liniowym modelu pojedynczego przedziału przy stałych oporze i podatności pozostała do oddania objętość maleje wykładniczo. Można to opisać przez czas połowicznego zaniku: po każdym okresie połowicznego zaniku zostaje połowa wartości z początku tego okresu. Okres połowicznego zaniku nie jest równy stałej czasowej; przy jednej stałej czasowej pozostaje około 37% początkowej nadwyżki.

Jeżeli dwa niezależne przedziały mają różne tempa zaniku, ich suma nie musi zachowywać się jak pojedynczy przedział. Szybszy składnik wcześniej staje się mały, a wolniejszy ma z czasem coraz większy udział w pozostałej sumie.

## Przykład rozwiązany

Przedziały A i B zaczynają z nadwyżką 8 jednostek każdy. W A nadwyżka maleje o połowę co 1 s, w B co 2 s.

| Czas | A | B | Suma |
|---|---:|---:|---:|
| 0 s | 8 | 8 | 16 |
| 2 s | 2 | 4 | 6 |
| 4 s | 0,5 | 2 | 2,5 |

W pierwszym dwusekundowym okresie pozostaje **6/16 = 37,5%**. W następnym pozostaje **2,5/6 ≈ 41,7%** wartości z początku tego okresu. Długość obu okresów jest taka sama, ale udział pozostałej objętości się zmienia.

## Zrób samodzielnie

W nowym modelu A i B zaczynają z nadwyżkami 4 i 12 jednostek; okresy połowicznego zaniku nie zmieniły się.

1. Oblicz zawartość obu przedziałów i sumę po 2 s i po 4 s.
2. Jaka część sumy zostaje w pierwszych 2 s, a jaka w kolejnych 2 s?
3. Czy z pomiaru samej sumy po 4 s wiesz, ile jednostek pozostało w każdym przedziale, jeśli nie znasz początkowego podziału, tempa ani wcześniejszych pomiarów?

## Odpowiedź i uzasadnienie

1. Po 2 s A ma **1**, a B **6**, razem **7**. Po 4 s A ma **0,25**, a B **3**, razem **3,25**.
2. Najpierw zostaje **7/16 = 43,75%**, a potem **3,25/7 ≈ 46,4%**. Wolniejszy przedział dostarcza coraz większą część pozostałej objętości.
3. **Nie.** Jedna suma nie mówi, jak rozkłada się pomiędzy dwie składowe. Model pomaga zrozumieć ograniczenie wnioskowania, a nie odróżnia przyczyn klinicznych.

**Źródła:** [Otis i wsp., mechaniczny model rozkładu wentylacji](https://doi.org/10.1152/jappl.1956.8.4.427) oraz [Locchi, Chelucci i Zin, pomiary i modele biernego wydechu](https://pubmed.ncbi.nlm.nih.gov/12905047/).
