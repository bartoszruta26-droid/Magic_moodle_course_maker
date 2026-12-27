# 2.1 — Zysk informacji i oczekiwana niepewność po podziale

> Samodzielne nieoceniane ćwiczenie formujące, związane z metodologicznym rozumieniem wartości informacji w module 2.1. Wszystkie dane to abstrakcyjne papierowe karty z oznaczeniami katalogu fikcyjnej wystawy. Nie są to dane medyczne, przypadki, osoby, rzeczywiste pytania wywiadu, procedury czy wskazówki do decyzji klinicznych. Nie projektujemy rzeczywistych badań ani systemów selekcji ludzi. Celem jest wyłącznie matematyczna interpretacja jawnych zasad podziału.

## 🎯 Oczekiwana redukcja niepewności

Zbiór ośmiu papierowych kart A–H jest w całości znany na podstawie katalogu. Ukryty jest tylko identyfikator jednej wylosowanej karty. W modelu początkowym każda karta ma jednakowe prawdopodobieństwo 1/8; to założenie gry, nie uzyskany wynik obserwacji. Odsłonięcie pytania o jawnie oznaczoną cechę karty dzieli zbiór możliwości na dwa lub więcej podzbiorów. Jeżeli odpowiedź jest prawdziwa w ramach gry i bezbłędna, po jej poznaniu pozostają tylko możliwości zgodne z odpowiedzią.

Entropia Shannona dla skończonego rozkładu prawdopodobieństwa jest dana wzorem H(X) = −Σ p(x) log₂ p(x), w bitach. Przy rozkładzie jednostajnym n identyfikatorów H(X) = log₂ n. Jeżeli znamy wynik podziału Q, niepewność pozostała w każdej gałęzi podziału może być inna. Średnia oczekiwana niepewność po poznaniu Q jest średnią ważoną prawdopodobieństwami gałęzi: H(X|Q) = Σ p(q) H(X|Q=q). Zysk informacji I(X;Q) = H(X) − H(X|Q). Jest to pojęcie oczekiwanej matematycznej redukcji niepewności, nie miara psychologicznej wartości komunikatu ani klinicznej przydatności pytania.

Zadanie różni się od obliczania samej miary różnorodności zbioru. Interesuje nas zmiana niepewności o wybranym celu po ujawnieniu innej zmiennej. Nie projektujemy kodu prefiksowego, nie kompresujemy zapisu ani nie optymalizujemy procedury diagnostycznej. Istotna jest różnica między zyskiem dla jednego wyniku a jego wartością oczekiwaną przed poznaniem wyniku.

W pierwszym wariancie celem X jest poznanie **identyfikatora** karty. W kolejnych wariantach celem może być poznanie **kategorii K**. Ustalenie celu zmienia znaczenie informacji. Podział na dwie równe grupy identyfikatorów może dostarczyć jednego bitu o identyfikatorze, ale niekoniecznie jednego bitu o kategorii. Z tego powodu przed każdym obliczeniem zapisujemy, o jakiej zmiennej mówimy.

| n równoprawdopodobnych możliwości | log₂ n (bit) |
|---:|---:|
| 1 | 0 |
| 2 | 1 |
| 3 | 1,585 |
| 4 | 2 |
| 5 | 2,322 |
| 6 | 2,585 |
| 7 | 2,807 |
| 8 | 3 |

Dla rozkładu dwóch kategorii użyj pomocniczej tablicy h(p) = −p log₂ p − (1−p) log₂(1−p). Przy p równym 0 lub 1 przyjmujemy h(p)=0; składnik 0 log₂ 0 ma graniczną wartość zero.

| p | 0 | 1/8 | 1/4 | 1/3 | 1/2 | 2/3 | 3/4 | 7/8 | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| h(p), bit | 0 | 0,544 | 0,811 | 0,918 | 1 | 0,918 | 0,811 | 0,544 | 0 |

## 📘 Rozwiązany przykład

Katalog A zawiera osiem równoprawdopodobnych kart. Początkowa niepewność identyfikatora wynosi 3 bity. Rozważamy dwa z góry opisane podziały, nie wykonujemy żadnego rzeczywistego odpytywania.

Q1 rozdziela karty A–D oraz E–H, dając dwie równoliczne klasy. W obu po odpowiedzi pozostają 4 możliwości, czyli 2 bity. Oczekiwana niepewność pozostała = 4/8 × 2 + 4/8 × 2 = 2 bity. Zysk informacji = 3 − 2 = 1 bit.

Q2 wyróżnia kartę A i pozostałe siedem kart. Jeżeli trafimy na A, pozostała niepewność wyniesie zero. Jeżeli trafimy na pozostałe siedem, niepewność wyniesie log₂7 ≈ 2,807 bitu. Średnia oczekiwana = 1/8 × 0 + 7/8 × 2,807 ≈ 2,456. Zysk wynosi około 0,544 bitu. Poznanie odpowiedzi, że chodzi o A, daje pełne trzy bity w tym konkretnym przypadku, lecz jest to rzadki wynik. Nie można przed ujawnieniem odpowiedzi przypisać trzech bitów Q2 jako jego oczekiwanej wartości.

| Podział | Rozmiary gałęzi | Wagi | Niepewność po podziale | Zysk |
|---|---|---|---|---|
| Q1 | 4 i 4 | 1/2, 1/2 | 2 | 1 |
| Q2 | 1 i 7 | 1/8, 7/8 | 2,456 | 0,544 |

Liczby przybliżone zaokrąglamy na końcu. Ten wybór dotyczy jedynie zadanej gry, równych prawdopodobieństw identyfikatorów oraz poprawnych odpowiedzi. Nie istnieje tu kryterium leczenia, ryzyka ani przydatności pytań dla człowieka.

```mermaid
flowchart TD
A["8 równoprawdopodobnych ID: H=3"] --> B["Q1: 4 / 4"]
A --> C["Q2: 1 / 7"]
B --> D["H po: 2; zysk 1"]
C --> E["H po: 2,456; zysk 0,544"]
D --> F["Porównanie oczekiwane"]
E --> F
F --> G["📝 Tylko fikcyjny katalog"]
```

Alternatywa tekstowa: z ośmiu identyfikatorów i entropii 3 bity przechodzimy przez dwa możliwe podziały. W równym podziale oczekiwana niepewność pozostaje 2 bity, w nierównym około 2,456. Odejmowanie od 3 daje odpowiednio 1 i 0,544 bitu.

## 📝 Sześć stacji

Potrzebujesz wyłącznie kartki, tekstu oraz tablic z logarytmami. Kalkulator nie jest konieczny; wartości przybliżone z tabeli wystarczą. Zapisuj za każdym razem zmienną celu, przyjęty rozkład prawdopodobieństw, wagi gałęzi, oczekiwaną niepewność po podziale i ograniczenie wniosku. Nie zgaduj prawdopodobieństw, jeżeli nie zostały jawnie podane.

### Stacja 1. Trzy podziały tego samego katalogu

Katalog B zawiera osiem równoprawdopodobnych identyfikatorów. Q3 dzieli je na A,B oraz C–H. Q4 dzieli je na A–C oraz D–H. Q5 daje wszystkim kartom ten sam znak, czyli nie usuwa żadnej z ośmiu możliwości.

1. Oblicz początkową niepewność identyfikatora oraz entropię pozostającą w gałęziach dla Q3 i Q4.
2. Oblicz średnią ważoną entropii po podziale i zysk dla obu. Użyj wagi 2/8, 6/8 lub 3/8, 5/8; nie obliczaj nieważonej średniej dwóch logarytmów.
3. Dla Q5 określ, ile możliwości pozostaje po odpowiedzi i jaki jest zysk. Wyjaśnij różnicę między wiadomością zawierającą symbol a wiadomością rozdzielającą możliwości.
4. Porównaj Q3 i Q4 z przykładem Q1 i Q2, uzasadniając kolejność jeszcze przed poznaniem wyniku. Nie wyciągaj wniosków o innych zastosowaniach.

### Stacja 2. Ten sam rozmiar, inny cel

Każda z ośmiu kart ma kategorię K: A–D należą do S, E–H do T. Podział Q6 daje gałęzie A–D i E–H. Podział Q7 daje gałęzie A,B,E,F oraz C,D,G,H. Oba dzielą identyfikatory równo.

1. Jeżeli celem jest identyfikator, oblicz H(X) i zysk dla Q6/Q7.
2. Jeżeli celem jest kategoria K, oblicz początkową entropię K, entropię kategorii w każdej gałęzi i oczekiwaną niepewność po podziale.
3. Wyjaśnij, dlaczego jeden podział może być bardziej informacyjny od drugiego dla K, choć dla X oba dostarczają tyle samo informacji. Nie utożsamiaj liczby kart z liczbą kategorii.
4. Dopisz poprawkę do stwierdzenia "Zrównoważone pytanie zawsze daje jeden bit, niezależnie od celu".

### Stacja 3. Nierówne prawdopodobieństwa

Katalog C ma cztery identyfikatory A,B,C,D o prawdopodobieństwach odpowiednio 1/2, 1/4, 1/8, 1/8. Podział R1: A kontra B,C,D. Podział R2: A,B kontra C,D. Nie korzystamy z równych liczebności jako zastępczych wag, ponieważ rozkład jest jawnie nierówny.

1. Oblicz H(X) z wzoru sumy. Wykorzystaj −log₂(1/2)=1, −log₂(1/4)=2 i −log₂(1/8)=3.
2. Oblicz prawdopodobieństwa obu gałęzi R1 i R2. Ponieważ są to deterministyczne podziały ID, ich zysk jest równy entropii odpowiedzi, h(p).
3. Oblicz przybliżone zyski z tablicy h(p) i niepewność po podziale przez odejmowanie od H(X).
4. Oceń twierdzenie "R2 ma większy zysk, bo dzieli cztery karty na dwie i dwie". Wyjaśnij, dlaczego istotne są masy prawdopodobieństwa, nie same rozmiary.

### Stacja 4. Nierówna kategoria i cel warunkowy

W katalogu D osiem równoprawdopodobnych kart obejmuje sześć kart kategorii S i dwie karty kategorii T. Gałąź U zawiera cztery karty S; gałąź V zawiera dwie S i dwie T. Rozważamy tylko cel K, kategorię wybranej karty.

1. Ustal początkową entropię K korzystając z udziału T=1/4.
2. Ustal rozkład K oddzielnie w U i V, oblicz entropie i wagi gałęzi oraz ich oczekiwaną entropię.
3. Znajdź zysk dotyczący kategorii K. Porównaj go z jednym bitem dotyczącym identyfikatora, jaki daje równy podział 4/4.
4. Wskaż, jak zmieniłby się wniosek, gdyby dokument zdradzał tylko liczebności U i V, ale nie ich skład kategorii.

### Stacja 5. Rzadki wynik i średnia oczekiwana

W katalogu E osiem równoprawdopodobnych ID rozdzielono na jedną kartę wyróżnioną i pozostałe siedem. Jeden fikcyjny protokół przedstawia tylko wynik, w którym ujawniono wyróżnioną kartę. Drugi przedstawia równy podział 4/4 i jego pełne zestawienie.

1. Oblicz redukcję niepewności dla konkretnego wyniku wyróżnionej karty oraz redukcję w gałęzi siedmiu pozostałych.
2. Oblicz oczekiwany zysk przy użyciu wag. Nie używaj pojedynczego spektakularnego wyniku jako średniej.
3. Porównaj z równym podziałem. Uzasadnij, jak obie wypowiedzi mogą być jednocześnie prawdziwe: wyróżniony wynik daje trzy bity, a jego podział oczekiwany daje mniej niż jeden.
4. Zredaguj poprawiony protokół, w którym osobno opiszesz zysk konkretnego wyniku oraz wartość oczekiwaną.

### Stacja 6. Brakująca reguła w raporcie

Katalog F zawiera osiem znanych identyfikatorów. Podano, że cecha Q dzieli je na 4 i 4; celem jest poznanie kategorii K. Wiadomo, że w całym katalogu są cztery S i cztery T, lecz brak składu każdej gałęzi. Autor raportu przypisuje cesze Q jeden bit o K.

1. Oblicz początkową entropię kategorii K. Wskaż, czego brakuje do obliczenia warunkowej entropii.
2. Narysuj dwa hipotetyczne podziały zgodne z liczebnościami: gałęzie czyste (4S,4T) oraz gałęzie mieszane (2S2T,2S2T). Oblicz zysk K dla każdego.
3. Napisz, dlaczego te dwa kontrprzykłady obalają pewność raportu bez znajomości rzeczywistego składu gałęzi.
4. Zaproponuj neutralne zdanie o tym, co wiadomo i czego nie ustalono. Nie obiecuj, że którykolwiek zysk rzeczywiście wystąpi.

## 📚 Źródła i materiały uzupełniające

- C.E. Shannon, 1948, [A Mathematical Theory of Communication, wydruk w Harvard Mathematics](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), [DOI](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), EN. Źródło matematyczne, wykorzystywane do pojęć, nie kopiujemy tekstu.
- [Shannon Entropy, materiał dydaktyczny D. Ueltschi](https://www.ueltschi.org/teaching/chapShannon.pdf), EN. Definicje i ograniczenia skończonego rozkładu.
- [MIT OpenCourseWare, 1. Overview: information and entropy](https://www.youtube.com/watch?v=BtaVq2g17G0), George Verghese, 18.03.2014, USA/EN; opis podaje CC BY-NC-SA, ale nie kopiujemy treści.
- [NPTEL-NOC IITM, #33 Entropy and Information Gain](https://www.youtube.com/watch?v=ekVoko3u_wo), 28.01.2022, Indie/tamilski według opisu kursu; odniesienie do matematycznego zysku.
- [Decision Trees: Entropy, Information Gain, York University](https://www.youtube.com/watch?v=GD1fLku7od8), Monadonna, 21.02.2026, EN; nagranie wykładu według opisu, nie źródło pierwotne.

Publiczne metadane odnośników sprawdzono 27.12.2026. Pełnego odtwarzania i napisów nie weryfikowano, nie kopiujemy treści chronionych ani obrazów. Ćwiczenie jest samodzielne i nie wymaga dostępu do nagrań.

## 🎨 Wizualne ćwiczenie

[Autorska infografika SVG](2_1_praktyka_zysk_informacji_podzial.svg), [pakiet H5P](../h5p/2_1_praktyka_zysk_informacji_podzial.h5p): cztery punkty mapy, cztery etapy, jednorazowa animacja, dwa pytania formujące i dostępna alternatywa tekstowa. Format sprawdzono statycznie, nie importowano ani nie potwierdzono renderu w Moodle. [Klucz i rubryka samooceny](2_1_praktyka_zysk_informacji_podzial_klucz.md), [12 pytań samosprawdzenia](2_1_praktyka_zysk_informacji_podzial_samosprawdzenie.gift), nie jest to bank egzaminacyjny.
