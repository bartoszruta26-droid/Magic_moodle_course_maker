# 5.7 — Zadanie oceniane: wybór pojedynczych pól i agregacja bloków

> 🎓 Zadanie pisemne, przeznaczone do recenzji prowadzącego. Rozwija krytyczne rozumienie reprezentacji informacji, związane z ograniczeniami metod obrazowania wskazanymi w temacie 5.7. Wszystkie paski, liczby i reguły dotyczą fikcyjnych papierowych makiet wystawy, nie obrazów medycznych. Nie wykonujemy żadnego badania, nie pozyskujemy sygnału, nie ustawiamy urządzeń i nie interpretujemy wyników klinicznych. Liczby są umownymi punktami na kartkach, nie rzeczywistymi parametrami. 

## 🎯 Efekt kształcenia

Uczestnik rozróżnia pominięcie części pól od zastąpienia grupy pól jednym podsumowaniem. Potrafi przewidzieć rezultat obu operacji, rozpoznać, kiedy różne wzory prowadzą do identycznego skrótu, wykorzystać dodatkowy niezależny skrót do zawężenia możliwości oraz uczciwie opisać granice odtwarzania oryginału. Oddzielnie rozpoznaje wpływ położenia bloku, sposobu podziału i braku informacji. Sprawdza rachunek z innym sposobem zapisu, zachowując pozycję symbolu i jego pochodzenie. 

Celem nie jest szkolenie obsługi aparatury. W szczególności nie stosujemy matematycznego modelu do skanowania ciała, doboru parametrów obrazowania, rozpoznania zmian, interpretacji obrazów pacjentów ani optymalizacji rzeczywistych badań. To samodzielna aktywność oceniana z ogólnego czytania reprezentacji danych, a nie potwierdzenie kompetencji zawodowych.

## 📋 Instrukcja

Pracuj na kartce, rozwiązując pięć stacji. Przygotuj tabelę pozycji p od 1 do 8 lub 12 zgodnie z zadaniem. Zapisuj dokładnie, które elementy pozostają w skrócie i które informacje zostają zastąpione inną wielkością. Dla każdej stacji przedstaw obliczenia oraz krótkie uzasadnienie. Możesz używać opisu tekstowego zamiast rysunku. Zasady punktacji: 40 punktów, po 8 na stację, po 2 na każde z czterech poleceń. Jest to dydaktyczny projekt oceniania, bez narzuconej granicy zaliczenia i bez importu do Moodle. Osobny bank 12 pytań GIFT służy prowadzącemu; nie jest częścią dzisiejszego zadania pisemnego, chyba że prowadzący postanowi inaczej. Pakiet H5P jest pomocą formującą, nie systemem oceny.

## 🧩 Teoria: co przechowuje skrót?

Papierowy pasek ma kolejne pola p=1,2,…,n. W każdym zapisana jest nieujemna liczba punktów. Pracownia nie może przechować pełnego paska na małej wystawie, dlatego rozważa dwa skróty.

**Wybór W**: zachowuje liczbę występującą na ustalonej pozycji każdego bloku, np. pierwszą z każdej pary. Dla pary (a,b) zapis wynosi a. Wartość b nie została obliczona ani przyjęta jako zero. Po prostu nie jest znana z tej reprezentacji. Wybór może mieć inną ustaloną pozycję startową. Sama liczba pól wyjściowych nie mówi jeszcze, który zestaw pozycji odczytano.

**Agregacja S**: zastępuje każde dwa kolejne pola ich sumą a+b. W zachowanej wartości uczestniczą obie liczby, jednak nie znamy ich indywidualnie. Średnia M=(a+b)/2 jest kolejnym rodzajem agregacji. Jeśli wszystkie bloki są pełne i mają po dwa pola, można przeliczyć sumę na średnią oraz odwrotnie. Gdy ostatni blok ma tylko jedno pole, potrzebna jest informacja o jego liczbie składników. W tym zadaniu nie zamieniamy „brak wartości” w zero ani nie uśredniamy nieznanej liczby składników. 

Dwa paski mogą dać identyczne W, ale różne S. Inne dwa mogą mieć identyczne S, ale różne W. Czasem obie reprezentacje razem umożliwiają odtworzenie pary, pod warunkiem że są dokładnie opisane i odnoszą się do tej samej wersji paska i tych samych bloków. Na przykład jeśli W=a oraz S=a+b, to b=S−W. Nie wynika z tego, że wszystkie pary skrótów umożliwiają odtworzenie źródła. Gdy zamiast a i sumy mamy dwie sumy tego samego bloku, otrzymujemy tylko jedną niezależną informację.

Istotny jest również sposób grupowania pól. Suma całego paska może pozostać taka sama po zmianie granic bloków, lecz lokalne sumy mogą się zmienić. Średnia pełnych bloków może zachowywać inne własności niż średnia bloków o różnych liczebnościach. Zależności te wynikają z arytmetyki modelu. Zjawisko odmiennego wyglądu reprezentacji po ograniczeniu zachowanych informacji ma także ogólny kontekst w nauce o próbkowaniu; nie przenosimy tutaj praw próbkowania sygnałów ciągłych ani parametrów z modeli fizycznych do praktyki medycznej.

| Skrót | Dla pary (a,b) | Zachowuje | Traci |
|---|---|---|---|
| W1 | a | pierwsze pole | wartość drugiego |
| W2 | b | drugie pole | wartość pierwszego |
| S | a+b | sumę | rozkład wewnątrz |
| M | (a+b)/2 | średnią pełnej pary | rozkład wewnątrz |
| W1 oraz S | a i a+b | obie wartości przy tych samych blokach | kontekst spoza danych |

## 🗺️ Infografika

![Pasek 2,6,4,0: W1 wynosi 2,4, S wynosi 8,4, odtworzone drugie pola to 6 i 0.](../../materialy/5_7_wybor_i_agregacja.svg)

```mermaid
flowchart TD
 A["📄 Pasek: 2,6,4,0"] --> B["Pary: (2,6), (4,0)"]
 B --> C["W1: 2,4"]
 B --> D["S: 8,4"]
 C --> E["Druga wartość S minus W1"]
 D --> E
 E --> F["Odtworzenie tylko przy zgodnych blokach"]
```
Alternatywa: źródło ma cztery pola podzielone na dwie pary. Wybór pierwszego pola daje 2 i 4. Suma par daje 8 i 4. Odjęcie wybranego pierwszego pola od sumy odpowiedniej pary daje 6 i 0. Dzięki zgodnej identyfikacji par odzyskujemy wszystkie cztery liczby.

## ✍️ Przykład rozwiązany (poza punktacją)

Pasek P ma wartości 2,6,4,0,1,7,3,5. W wersji skrótu W1 zachowujemy pozycje 1,3,5,7, w wersji W2 pozycje 2,4,6,8. S sumuje sąsiednie pary począwszy od pozycji 1. 

| Para | W1 | W2 | S | M |
|---|---:|---:|---:|---:|
| (2,6) | 2 | 6 | 8 | 4 |
| (4,0) | 4 | 0 | 4 | 2 |
| (1,7) | 1 | 7 | 8 | 4 |
| (3,5) | 3 | 5 | 8 | 4 |

Suma źródła to 28, tak samo suma wszystkich S. Suma wartości W1 to 10 i nie jest sumą całego źródła. Z W1 oraz S da się odtworzyć W2: 8−2=6, 4−4=0, 8−1=7, 8−3=5. Jeżeli pozostały jedynie S, pierwszą parę mógłby tworzyć również zapis (1,7), (0,8) lub (4,4). Dlatego suma 8 nie identyfikuje pary. Połączenie informacji wymaga zgodności identyfikatorów źródła i granic bloków; nie wystarcza zbieżność liczby kolumn.

## 🛠️ Stacja 1. Dwie operacje na jednej planszy

Pasek A ma osiem pól: 3,1,7,5,2,6,4,0. Pasek B ma: 3,4,7,0,2,2,4,8. Grupujemy od pozycji 1 w pary pełne.

1. Zapisz W1, W2 i S dla obu pasków, podpisując ich pozycje lub bloki. Oblicz również M.
2. Podaj sumę źródła każdego paska oraz sumę wszystkich W1 i wszystkich S. Wskaż, która z operacji zachowuje sumę źródła, a która nie musi jej zachować.
3. Porównaj oba W1 oraz oba S. Zapisz dwa zdania o tym, czego można i czego nie można wnioskować o całym pasku na podstawie zgodności jednego skrótu.
4. Odzyskaj B z jego W1 i S. Wskaż warunek, bez którego to odtworzenie nie byłoby uzasadnione. Sprawdź równoważność wyniku z podanym źródłem.

## 🧮 Stacja 2. Ta sama suma, inny układ

Paski C=1,7,2,6,3,5,4,4 i D=4,4,5,3,6,2,7,1 zawierają osiem liczb. Pracownia opisuje je jako „identyczne”, ponieważ podsumowanie daje cztery ósemki. Przyjmij pary od pozycji 1.

1. Policz S, M oraz W1 dla obu pasków. Sprawdź, czy zgodność podsumowania obejmuje też W1.
2. Oblicz sumy źródeł i różnice C−D na każdej pozycji. Pokaż, że różnice pozycyjne mogą być niezerowe mimo zerowej różnicy sum.
3. Zbuduj trzeci pasek E spełniający warunek S=8,8,8,8, inny od C i D, ale przyjmujący tę samą wartość na pozycji 1 co C. Zapisz wszystkie osiem pozycji; każda wartość ma być nieujemną liczbą całkowitą.
4. Rozważ sytuację, w której mamy tylko S oraz informację, że wszystkie pary zawierają po dwie identyczne liczby. Czy wtedy odtworzenie jest jednoznaczne? Podaj wynik i wyraźnie zaznacz nowe założenie.

## 🧭 Stacja 3. Zmienione granice i końcowy blok

Pasek F ma dziewięć pól: 1,3,2,6,4,8,5,7,9. Pierwszy podział zaczyna się od pozycji 1, tworzy cztery pełne pary oraz ostatni blok jednoelementowy. Drugi zapis rozpoczyna pełne pary od pozycji 2, pozostawiając pozycję 1 osobnym blokiem. W obu wariantach wszystkie pola pozostają w podziale.

1. Wypisz oba podziały jako listę bloków, a następnie S każdego bloku. Sprawdź, czy suma bloków jest taka sama.
2. Oblicz M poszczególnych bloków, przyjmując rzeczywistą liczbę składników w każdym. Wskaż, jak zmieniła się liczba elementów w pierwszym i ostatnim bloku.
3. Oblicz zwykłą średnią wartości M dla pierwszego podziału oraz średnią wszystkich dziewięciu pól źródłowych. Wyjaśnij różnicę arytmetyczną bez przypisywania jej błędowi źródła.
4. Pokaż prawidłowe odtworzenie średniej całego paska na podstawie M oraz liczebności bloków. Zapisz wzór słowami lub symbolami. Wymień wymagane dane opisowe.

## 🔄 Stacja 4. Czy dwie reprezentacje rzeczywiście wystarczą?

Archiwum ma wyłącznie wyniki W1=(4,1,3,2) oraz S=(9,5,8,8), pochodzące według opisu z jednej wersji paska G. Zapis W1 oznacza pierwsze pola pełnych par zaczynających się od pozycji 1. Drugi wpis S ma te same identyfikatory bloków. Osobna karta zawiera wyłącznie M=(4,5; 2,5; 4; 4), gdzie średniki rozdzielają cztery wartości, a przecinki wewnątrz wartości są dziesiętne.

1. Odtwórz drugie pola i w konsekwencji pełny pasek G. Sprawdź sumy każdej pary oraz sumę całego paska.
2. Czy S i M bez W1 umożliwiłyby identyczne odtworzenie? Wytłumacz przyczynę, tworząc alternatywną pierwszą parę o tej samej sumie i średniej.
3. Rozważ inny wariant, w którym S ma nieopisane granice i może pochodzić z drugiego podziału. Czy odejmowanie zachowanych W1 nadal pozwala odtworzyć źródło? Odpowiedz warunkowo, bez odtwarzania brakującej informacji.
4. Redaktor zgłasza wpis W1 pierwszej pary równy 11 przy S=9; wartości mają być nieujemne. Oblicz wynik algebraiczny drugiego pola i wyjaśnij, dlaczego nie wolno uznać go za prawidłową wartość źródła. Zaproponuj, co wymaga potwierdzenia w zapisie.

## 🧾 Stacja 5. Projekt własnego skrótu

Zadanie końcowe: stwórz dwa różne paski po 12 pól, podzielone na bloki po 3, z wartościami całkowitymi od 0 do 9 (wyłącznie umowne liczby wystawowe). Obydwa mają mieć tę samą sumę w każdym z czterech odpowiadających sobie bloków, lecz różnić się nie tylko wyglądem koloru, ale co najmniej jedną liczbą wewnątrz każdego bloku.

1. Podaj oba paski z wyraźnymi granicami bloków. Oblicz S i W1 (pierwsze pole każdego bloku) dla obu.
2. Stwórz osobny kontrprzykład dla bloku trójelementowego, w którym S i W1 są identyczne, lecz pozostałe dwa pola się różnią. Wyjaśnij, dlaczego odtwarzanie ze stacji 4 przestaje działać.
3. Zaproponuj dodatkową informację, która razem z S i W1 pozwala odtworzyć trzy liczby. Pokaż rachunek na swoim kontrprzykładzie i nazwij założenia.
4. Napisz podsumowanie, w którym oddzielisz reprezentację oryginalną, skróty, możliwość odtworzenia oraz to, czego model nie opisuje. Nie porównuj tych liczb z żadnymi rzeczywistymi wartościami lub progami medycznymi.

## 🎮 Pomoc formująca i źródła

[H5P: wybór i agregacja](../../h5p/5_7_wybor_i_agregacja.h5p) przedstawia cztery odsłony paska 2,6,4,0, cztery punkty odkrywania, autorski GIF oraz trzy pytania z feedbackiem. Alternatywa statyczna jest w przykładzie nad stacjami. Zawartość sprawdzona statycznie; nie zaimportowano ani nie potwierdzono renderu w Moodle.

- [MIT Vision Book, Image Sampling and Aliasing](https://visionbook.mit.edu/sampling_and_aliasing.html) — EN, wprowadzenie do związku reprezentacji i utraty informacji. Nie przenosimy parametrów technicznych ani twierdzeń o sygnałach ciągłych na nasze paski.
- [University of Delaware, SamplingTheoremAliasing](https://www.eecis.udel.edu/~boncelet/ipynb/SamplingTheoremAliasing.html) — EN, ilustracja ogólnej możliwości identycznych skrótów różnych danych; model papierowy jest autorski.
- [MIT OCW, Lecture 21: Sampling](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-21-sampling/) — EN, 2011, wykład, kontekst ogólnego próbkowania, link.
- [MIT OCW, Demonstration 1: Sampling](https://www.youtube.com/watch?v=zBJMh-m9b1E) — EN, 2011, demonstracja; licencję materiału sprawdzić przed ponownym użyciem.
- [MIT OCW, Demonstration 2: Sampling](https://www.youtube.com/watch?v=OQNR099y8mM) — EN, 2011, druga demonstracja; licencja konkretnego pliku niepotwierdzona.
- [MoodleDocs: GIFT format](https://docs.moodle.org/503/en/GIFT) — dokumentacja formatu odrębnego zestawu pytań prowadzącego.

Metadane zweryfikowano 27.12.2026, nagrań nie odtwarzano. Nie kopiowano treści ani multimediów. Nie znaleziono w tym przebiegu równie trafnych i zweryfikowanych zasobów w pozostałych językach, dlatego nie dodano losowych odsyłaczy. Nie są to materiały kliniczne. 
