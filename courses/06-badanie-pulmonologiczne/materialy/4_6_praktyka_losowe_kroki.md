# 🧭 4.6. Pracownia formująca — losowe kroki, położenie i rozrzut

**Powiązanie z kursem:** moduł 4, temat 4.6 „Ocena zdolności dyfuzyjnej płuc”; ćwiczymy wyłącznie pojęcie dyfuzji jako zjawiska fizycznego wymagającego poprawnego opisu modelu, nie sposób wykonania ani interpretacji rzeczywistego badania. **Tryb:** samodzielna praktyka formująca, nieoceniana. **Czas orientacyjny:** 140 minut (25 minut wprowadzenia i przykładu, 115 minut praktyki). Potrzebne są tylko kartka, ołówek i ewentualnie kalkulator. Wszystkie pozycje, zbiory i jednostki są fikcyjnymi symbolami gry matematycznej, nie parametrami fizjologicznymi. Nie modyfikuj sposobu oddychania, nie wykonuj doświadczeń na sobie lub innych osobach. Z pracowni nie wynikają wnioski o stanie zdrowia, wartości odcięcia, wskazania do badań ani wybór postępowania.

## 🎯 Cele

Po ukończeniu ćwiczeń uczestnik umie:
- odróżnić drogę przebytą, podpisane przesunięcie, odległość od początku oraz rozkład położeń;
- rozrysować wszystkie równoprawdopodobne krótkie sekwencje kroków i policzyć częstości możliwych zakończeń;
- obliczyć średnią i średni kwadrat przesunięcia, wyjaśnić znaczenie symetrii i rozrzutu;
- odróżnić rozrzut przy niezależnych krokach od wyniku przy krokach zależnych;
- wskazać, jak konwencja obsługi brzegu i utrata historii wpływa na odczyt modelu;
- opracować ograniczony do gry opis, w którym założenia są równie jawne jak wartości.

## 📖 Wprowadzenie

Losowy ruch pojedynczej cząstki i statystyczny rozkład położeń wielu poruszających się cząstek to dwa poziomy opisu. Dyfuzja wiąże się z nieregularnym ruchem i zmianą rozkładu cząstek w przestrzeni. Dla zrozumienia tego pojęcia często wykorzystuje się spacer losowy: model na osi, w którym kolejne kroki o ustalonej długości mają dwa możliwe kierunki. Model opisuje pewne cechy losowego ruchu, lecz nie odzwierciedla całej fizyki gazu, budowy układu oddechowego, właściwości biologicznych ani metod ich pomiaru. Pracownia pozostaje na poziomie tej analogii matematycznej.

Przyjmijmy, że plansza jest nieskończoną osią z całkowitymi numerami pól, a znacznik startuje w zerze. R oznacza krok +1, L krok −1. Symbol n to liczba kroków, x końcowe położenie względem zera. Każdy krok ma długość jednej jednostki planszy, a wszystkie kroki następują w kolejności z listy. Gdy kroki są niezależne i symetryczne, każda sekwencja n liter jest tak samo prawdopodobna jak inna sekwencja tej samej długości. Przykładowo RLL jest równoprawdopodobna z LRR. Nie oznacza to, że wszystkie końcowe pozycje mają jednakową częstość. Kilka różnych historii może kończyć się na tym samym polu.

Przemieszczenie x zachowuje znak, natomiast odległość od punktu startu ma wartość bezwzględną |x|. Droga przebyta to suma długości kroków. W modelu o jednostkowych krokach bez szczególnej reguły brzegowej droga wynosi n, lecz pozycja końcowa zależy od kierunków. Średnia pozycja wielu równoprawdopodobnych historii może być zerowa, chociaż ich położenia się różnią. W takim przypadku użyteczną dodatkową charakterystyką jest średni kwadrat przesunięcia. Kwadrat usuwa znak i mocniej uwzględnia odległe pozycje. Przy równych prawdopodobieństwach liczymy go, dodając kwadraty pozycji i dzieląc przez liczbę historii. Gdy prawdopodobieństwa nie są równe, należy odpowiednio zważyć kwadraty. Nie używamy tej wartości jako wyniku klinicznego — służy wyłącznie do porównania rozkładów na osi.

Właściwość średniego kwadratu w modelu niezależnych symetrycznych kroków wynika z założeń o kierunkach, nie ze znaku pojedynczej trasy. Gdy kierunki kolejnych kroków są uzależnione od wcześniejszego kierunku, rozkład może wyglądać zupełnie inaczej. Podobnie zmiana stanu początkowego lub brzegu planszy wpływa na to, jakie historie są dostępne. Dlatego nie wolno dopisywać reguł po obejrzeniu pojedynczego wyniku bez jawnego zaznaczenia zmiany modelu.

## 🔍 Przykład rozwiązany krok po kroku

Dwa niezależne symetryczne kroki. Każda historia jest równie prawdopodobna. 

| Historia | Ścieżka (pola) | Położenie końcowe x | Odległość od początku | Droga | x² |
|---|---|---:|---:|---:|---:|
| LL | 0, −1, −2 | −2 | 2 | 2 | 4 |
| LR | 0, −1, 0 | 0 | 0 | 2 | 0 |
| RL | 0, 1, 0 | 0 | 0 | 2 | 0 |
| RR | 0, 1, 2 | 2 | 2 | 2 | 4 |

Krok 1 — zachowujemy historie. LL, LR, RL i RR to cztery różne porządki kroków. LR oraz RL kończą się w zerze, lecz przebiegają przez różne pola.

Krok 2 — tworzymy rozkład. Z czterech historii jedna kończy się w −2, dwie w 0 i jedna w +2. Prawdopodobieństwa w tej grze wynoszą odpowiednio 1/4, 2/4, 1/4. Pozycja końcowa zero ma dwa razy większą częstość niż każda skrajna pozycja, ponieważ można do niej trafić dwiema historiami. Nie dlatego, że któryś kierunek ruchu jest preferowany.

Krok 3 — obliczamy średnie. Średnia x wynosi (−2+0+0+2)/4=0. Średnia |x| to (2+0+0+2)/4=1, a średni kwadrat x² wynosi (4+0+0+4)/4=2. Droga jest równa 2 dla wszystkich historii. Cztery wartości mówią o różnych właściwościach, dlatego w podpisie wykresu należy wskazać, którą z nich podaje się na osi pionowej.

Krok 4 — wyciągamy ograniczony wniosek. Symetrii położeń nie wolno mylić z zatrzymaniem ruchu wszystkich znaczników. W LR i RL znacznik przeszedł dwa kroki, choć wrócił do zera. Jeśli opis zawiera jedynie pozycję końcową, nie przesądza o historii.

```mermaid
flowchart TD
    O["Start: x=0"] --> L["L: x=-1"]
    O --> R["R: x=1"]
    L --> LL["LL: x=-2"]
    L --> LR["LR: x=0"]
    R --> RL["RL: x=0"]
    R --> RR["RR: x=2"]
    LL --> H["Rozkład: 1 / 2 / 1"]
    LR --> H
    RL --> H
    RR --> H
```

Alternatywa: z punktu 0 jedno odgałęzienie prowadzi do −1, drugie do +1. Po kolejnym rozgałęzieniu cztery ścieżki kończą się na trzech możliwych pozycjach −2, 0, 0, +2. [Infografika](4_6_praktyka_losowe_kroki.svg) pokazuje cztery kolejne poziomy; [H5P](../h5p/4_6_praktyka_losowe_kroki.h5p) pozwala eksplorować etapy, sprawdzić odpowiedzi i obejrzeć krótką animację.

## 🧩 Pracownia 1. Trzy kroki — liczymy rozkład (20 min)

1. Rozrysuj drzewo wszystkich historii o długości trzech, zaczynając od pola 0. Zapisz identyfikatory trzech kolejnych liter. Sprawdź, czy każda historia została wymieniona dokładnie raz.
2. Dla każdej historii oblicz położenie po pierwszym kroku, po drugim, po trzecim, drogę całkowitą i odległość od startu. Utwórz histogram końcowych położeń, na osi poziomej umieszczając tylko możliwe pozycje. 
3. Oblicz średnią pozycję, średnią odległość i średni kwadrat przesunięcia. Obok każdej liczby zaznacz jednostkę — jednostka planszy albo jej kwadrat — i napisz, czy na koniec trzy kroki mogą dać zero.
4. Redaktor opisał histogram jako „cztery jednakowo prawdopodobne wyniki”. Wykaż błąd na dwóch konkretnych pozycjach. Zaproponuj zdanie, które rozróżnia liczbę historii od liczby unikalnych zakończeń.

## 🧩 Pracownia 2. Cztery kroki — poszerzanie rozkładu (25 min)

1. Zamiast rysować 16 osobnych ścieżek, wykorzystaj rozkład trzykrokowy z pracowni 1. Z każdego pola przepisz jego liczebność na dwa sąsiednie pola w osobnej tabeli pomocniczej. Dodaj liczebności trafiające do tego samego pola. Wyjaśnij, dlaczego operacja podwaja liczbę historii, lecz nadal istnieje tylko jeden start.
2. Ustal wszystkie końcowe pola po czterech krokach i ich liczebności. Zweryfikuj symetrię listy oraz sumę wszystkich wpisów. Narysuj histogram z osiami opisanymi liczbą historii, nie procentem.
3. Porównaj średni kwadrat przesunięcia dla dwóch, trzech i czterech kroków. Co dzieje się ze średnią pozycji? Porównaj również średnią odległość po trzech i czterech krokach: czy musi rosnąć z każdym dodatkowym krokiem w każdej definicji rozrzutu?
4. Opracuj kontrprzykład dla sformułowania „cztery kroki oznaczają końcową odległość cztery”. Użyj co najmniej dwóch konkretnych czteroliterowych historii. Zapamiętaj, że końcowa pozycja nie zawiera kompletnego zapisu przebiegu.

## 🧩 Pracownia 3. Zależne kierunki (25 min)

Rozpatrz trzy odrębne gry czterokrokowe. W A kierunek każdego kroku jest niezależnie symetryczny. W B pierwszy kierunek jest symetryczny, a pozostałe trzy zawsze go powtarzają. W C pierwszy kierunek jest symetryczny, kolejne zawsze zmieniają znak względem poprzedniego. Żadna gra nie udaje rzeczywistych właściwości cząstki.

1. Wypisz wszystkie możliwe historie B i C. Zaznacz prawdopodobieństwo każdej historii we właściwej grze. Oblicz średnią pozycji, średnią |x| oraz średni kwadrat x dla obu gier.
2. Przygotuj tabelę porównawczą A,B,C zawierającą liczbę historii, oczekiwaną pozycję końcową, średni kwadrat przesunięcia, średnią drogę. Zaznacz, że stosowanie częstotliwości równoprawdopodobnych historii ma sens w ramach określonej gry, nie razem bez dodatkowej definicji mieszanki.
3. Przeczytaj zdanie: „Ponieważ średnia pozycja wynosi zero we wszystkich grach, wszystkie mają ten sam rozrzut”. Odpowiedz przy użyciu dwóch obliczonych liczb i wyjaśnij, jak zależność między krokami zmieniła wynik.
4. Zapisz osobno, co w tych grach zachowano wspólne (punkt startu, liczba kroków, jednostka, pierwszy kierunek), a co zmieniono (reguła wyznaczania następnego kierunku). Uzasadnij, dlaczego nie wolno podać wyniku jednej gry jako wyniku innej tylko dlatego, że ich średnie są takie same.

## 🧩 Pracownia 4. Pierwsze osiągnięcie pola a zakończenie (25 min)

W grze A przygotuj listę ośmiu historii trzy­krokowych. Obserwator zapisuje dodatkowo, czy po drodze pojawiło się pole +2 co najmniej raz. Samo osiągnięcie +2 nie przerywa gry; ostatni krok obowiązuje nadal.

1. Podaj identyfikatory historii, które kiedykolwiek osiągnęły +2, oraz pozycje ich zakończeń. Oblicz częstość pierwszego osiągnięcia +2 w całym zbiorze trzykrokowym. 
2. Porównaj te historie ze zbiorem zakończeń na +2. Czy po trzech krokach da się zakończyć dokładnie na +2? Dlaczego mimo to można osiągnąć to pole wcześniej?
3. W odrębnym modelu B* plansza ma brzeg na +2. Po pierwszym osiągnięciu tej pozycji znacznik jest zatrzymany do końca trzeciej fazy, natomiast nierozstrzygnięte przyszłe litery nadal są przewidziane w pełnym drzewie historii. Policz rozkład zakończeń B*; jawnie zaznacz, które pozycje zmieniły się w stosunku do A i które litery straciły wpływ na pozycję.
4. Ułóż dwa podpisy pod rysunkiem: jeden dla pytania o zdarzenie po drodze, drugi dla pytania o końcowe położenie przy opisanej regule brzegu. Nie zamieniaj jednego pytania na drugie.

## 🧩 Pracownia 5. Początek, zapis i ograniczenie wnioskowania (20 min)

Fikcyjna wystawa prezentuje końcowe pola czterech kart: −2, 0, 0, +2. Opis nie podaje ich punktów startowych ani liczby kroków. Jedna osoba przypuszcza, że to pełny zbiór dwukrokowej gry A. Druga przypuszcza, że wszystkie znaczniki nie wykonały żadnego ruchu i startowały już w tych polach.

1. Porównaj dwa wyjaśnienia tego samego histogramu. Podaj hipotetyczne historie dla pierwszej wersji oraz pozycje początkowe dla drugiej. 
2. Dla obu wersji oblicz średni kwadrat końcowego położenia względem zera. Oblicz także średni kwadrat przesunięcia względem właściwego startu każdej karty. Wyjaśnij, dlaczego wybór punktu odniesienia zmienia znaczenie wyniku.
3. Opracuj mały schemat raportu z polami ID, start, reguła gry, n, końcowe pole, status historii (pełna/nieznana). Wpisz po jednej karcie z obu wersji. Napisz, które pola pozwalają odróżnić wyjaśnienia.
4. Przygotuj zdanie podsumowujące różnicę między teoretycznym modelem ruchu a obserwacją końca. Nie używaj rzeczywistych nazw badań i parametrów ani nie wyciągaj wniosków o czyimkolwiek zdrowiu. Twoja notatka ma jasno wskazać, że istnieją alternatywne wyjaśnienia zgodne z tym samym wykresem.

## 📚 Źródła i materiały uzupełniające

- [OpenStax College Physics, 2e, §12.7](https://openstax.org/books/college-physics-2e/pages/12-7-molecular-transport-phenomena-diffusion-osmosis-and-related-processes), Rice University, EN, podręcznik CC BY 4.0, model rozchodzenia w przestrzeni.
- [MIT OpenCourseWare, Introduction to Random Walks and Diffusion (18.366)](https://ocw.mit.edu/courses/18-366-random-walks-and-diffusion-fall-2006/521d5db639ed6c8761c96fa6d1627fca_lec01.pdf#page=4), 2006, EN, wykład matematyczny o statystycznym rozrzucie.
- [ZPE (PL), Cząsteczkowa budowa materii](https://zpe.gov.pl/a/przeczytaj/DAG34PTN8), polski materiał edukacyjny o ruchach Browna i dyfuzji.

Media — zweryfikowane publiczne metadane 26.12.2026, bez odtwarzania i bez kopiowania nagrań:
1. [MIT OCW, Diffusion and Fick’s Law](https://ocw.mit.edu/courses/res-tll-004-stem-concept-videos-fall-2013/resources/diffusion-and-ficks-law/), USA, EN, 2013, wykład z rozróżnieniem ruchu regularnego i losowego; licencja konkretnego nagrania niepotwierdzona.
2. [ZPE, Animacja „Na czym polegają ruchy Browna?”](https://zpe.gov.pl/a/animacja/Dz07FYdkW), PL, Politechnika Warszawska, Wydział Fizyki, CC BY 4.0 według PDF źródłowego https://zpe.gov.pl/pdf/PSMUIzQFL; jedynie link, bez zapożyczania animacji; data niepotwierdzona.
3. [NPTEL-NOC IITM, From the random walk to the diffusion equation](https://www.youtube.com/watch?v=KU3AO20cnZw), Indie, EN, 11.10.2022; materiał o związku modelu dyskretnego z ciągłym, licencja ponownego użycia nagrania niepotwierdzona.
