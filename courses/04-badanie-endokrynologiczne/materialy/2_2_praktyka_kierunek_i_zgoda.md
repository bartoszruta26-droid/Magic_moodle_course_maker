# 2.2 — Ćwiczenie formujące: kierunek twierdzenia a wspólny znak zgody

Nieoceniane zadanie samodzielne do [Struktury wywiadu w endokrynologii](../2_2_struktura_wywiadu_w_endokrynologii.md). Celem jest odróżnianie treści dwóch przeciwnie zorientowanych twierdzeń od wspólnej tendencji ich potwierdzania. Wykorzystujemy wyłącznie statyczne fikcyjne kartoniki opisujące katalog papierowych rysunków. Nie są to odpowiedzi ludzi, wywiady, badania ankietowe, dane psychologiczne czy kliniczne. Nie przeprowadzamy żadnego kwestionariusza ani testu na uczestnikach. Nie wnioskujemy o osobach, zdrowiu, funkcji organizmu, diagnozie, leczeniu lub kryteriach postępowania.

## 🎯 Umiejętności

- Rozpoznasz, które pary twierdzeń są rzeczywiście przeciwnie zorientowane względem tej samej cechy i przedmiotu.
- Odróżnisz zgodność z brzmieniem twierdzenia od kierunku treści po sprowadzeniu obu twierdzeń do jednej osi.
- Wykonasz proste przekształcenia pary fikcyjnych znaków z zadanej konstrukcji sumy i różnicy.
- Rozpoznasz, że równy udział dwóch kierunków jest istotnym założeniem uproszczonego rachunku, a asymetryczne brzmienie może unieważnić jego sens.
- Oddzielisz nieznane pole od neutralnego zapisu i wskażesz alternatywne konstrukcje zgodne z pojedynczym odczytem.

## 1. Treść, kierunek, zapis

W metodologii badań społecznych rozróżnia się odpowiedzi związane z treścią pytania i systematyczne sposoby korzystania z dostępnych odpowiedzi, niezależne od tej treści. Jednym z omawianych zjawisk jest skłonność do potwierdzania twierdzeń (acquiescence). Przewodnik Pew Research Center o formułowaniu pytań zwraca uwagę na różnice między formatem „zgadzam się/nie zgadzam się” a innymi formatami. Badania nad pozycjami o przeciwnym kierunku, m.in. praca opublikowana w 2022 r. w The Spanish Journal of Psychology, pokazują, że odwracanie kierunku sformułowania może samo wprowadzać trudności. Zatem nie wolno zakładać, iż wymieszanie dwóch kierunków automatycznie rozwiązuje problem, ani identyfikować stylu konkretnej osoby na podstawie kilku odpowiedzi. Nie tworzymy ani nie stosujemy narzędzia psychometrycznego.

Nasza zabawa jest inna: na papierowej karcie katalogowej K dwa geometryczne znaki mają oznaczenia L i R, a ich położenia na osi poziomej są różne. Definiujemy dwa twierdzenia w odniesieniu do tego samego rysunku:

- P: „Na rysunku K znak L znajduje się na lewo od znaku R”.
- M: „Na rysunku K znak R znajduje się na lewo od znaku L”.

W fikcyjnym modelu położenia są różne, więc kierunki opisują przeciwną relację. Żadne twierdzenie nie jest bardziej wartościowe niż drugie; znaki P i M wskazują jedynie umowny kierunek osi treści. Jeśli zmienimy rysunek, parę znaków, oś lub znaczenie odczytu, możemy otrzymać dwa różne pytania, a nie symetryczną parę. Przykładowo „L jest na lewo od R” oraz „L jest mniejszy od R” dotyczą dwóch odrębnych własności. Nie wystarczy ich przeciwstawny ton lub inna nazwa.

Dla ilustracji budujemy zadane liczby symboliczne u i v, nie skalę odpowiedzi psychologicznej. Liczby zostały zapisane dawno temu przez wymyśloną regułę drukarską, nie przez ludzi. Dodatnia liczba oznacza zgodność znaku z danym twierdzeniem w konwencji druku; u dotyczy P, v dotyczy M. Wspólny dodatni składnik c przesuwa oba zapisy w stronę dodatniego znaku druku. Składnik kierunkowy t jest natomiast dodatni dla P i ujemny dla M. Reguła:

- u = t + c,
- v = −t + c.

Przy dokładnie tej regule oraz dwóch dostępnych wartościach można wyprowadzić t = (u − v)/2 i c = (u + v)/2. Wspólny składnik c zachowuje identyczny znak względem obu twierdzeń; składnik t zmienia znak. Po sprowadzeniu M do kierunku P otrzymujemy nową parę u oraz −v. Ich średnia wynosi t właśnie dlatego, że c działa symetrycznie, t jest przeciwnie zorientowany i użyto równych wag. Nie zakładamy, że realne odpowiedzi spełniają tę prostą konstrukcję. Nie ma tu kategorii cech osób, progów ani wniosków psychologicznych.

| Co opisujemy? | W papierowym zapisie | Czego nie rozstrzyga? |
|---|---|---|
| Surowy znak | u lub v | Sam nie pozwala oddzielić t od c |
| Treść po ujednoliceniu kierunku | u i −v | Bez pary o tym samym zakresie nie jest porównaniem |
| Składnik wspólny c | Średnia u i v | Nie opisuje zachowania człowieka |
| Składnik kierunkowy t | Połowa różnicy u i v | Nie jest rzeczywistą cechą psychologiczną |

## 2. Rozwiązany przykład W

Koperta zawiera dwie liczby: u = 3 i v = 1. Obie są dodatnie, jednak nie należy uznawać na tej podstawie, że obydwa przeciwne twierdzenia są prawdziwe. To liczby wydrukowane za pomocą reguły matematycznej, a nie obserwacje geometrii rysunku.

Dodając u i v mamy 4 = 2c, więc c = 2. Odejmując v od u mamy 2 = 2t, więc t = 1. Sprawdzenie: 1 + 2 = 3 oraz −1 + 2 = 1. Ujednolicona para to (3, −1); średnia wynosi 1, czyli t. Jeżeli ktoś zsumowałby surowe liczby 3 i 1 i uznał ich średnią 2 za treść osi, pomyliłby składnik wspólny z kierunkowym.

Drugi model ma u = 3, v = −3. Wówczas t = 3, c = 0. Pierwsza liczba jest identyczna jak w poprzednim modelu, druga inna. Obie historie reguły drukarskiej mają u równe trzy, zatem z samego u nie można odtworzyć dwóch składników.

![Dwa równania: u=t+c, v=−t+c. W przykładzie 3,1 otrzymujemy t=1 i c=2.](2_2_praktyka_kierunek_i_zgoda.svg)

```mermaid
flowchart TD
 P["P: kierunek osi dodatni"] --> U["u = t + c"]
 M["M: kierunek przeciwny"] --> V["v = −t + c"]
 T["Składnik kierunkowy t"] --> U
 T --> V
 C["Składnik wspólny c"] --> U
 C --> V
 U --> R["Porównanie po ujednoliceniu kierunku"]
 V --> R
 R --> O["t: połowa różnicy; c: połowa sumy"]
```

Alternatywa: w zapisie u składnik kierunkowy jest dodatni, w v ma przeciwny znak, a c jest dodawane w obu. Odejmowanie usuwa c, dodawanie usuwa t. Jest to własność jawnie zadanego modelu drukarskiego, nie instrukcja obliczania skłonności realnych respondentów.

## 3. Stacje praktyki

Pracuj na kartce, wpisując osobno twierdzenia P/M i liczby u/v. Nie odpowiadaj na pytania jako badany uczestnik; wszystkie kartki są już wypełnione fikcyjnymi zapisami. Rozwiązując, wyjaśnij różnicę między odczytem surowym, przyjętym założeniem oraz wyprowadzoną wartością.

### A — Dwa kanały o przeciwnym kierunku

Cztery odrębne koperty mają zapis u i v:

| Koperta | u | v |
|---|---:|---:|
| A1 | 2 | −2 |
| A2 | 2 | 2 |
| A3 | −2 | 2 |
| A4 | −2 | −2 |

Wszystkie stosują dokładnie zadaną regułę symetrycznej pary.

1. Oblicz t i c dla każdej koperty, korzystając z połowy różnicy i połowy sumy. Wpisz także parę po ujednoliceniu kierunku M.
2. W których kopertach surowe liczby mają ten sam znak, a składnik kierunkowy jest zerowy? Wskaż, na czym opiera się ten wniosek w modelu.
3. Porównaj A1 i A2. Surowe u jest identyczne. Wyjaśnij, jak drugi zapis rozróżnia obie sytuacje.
4. Porównaj A2 i A4. Czy t różni się między nimi, czy różni się składnik wspólny? Nie opieraj odpowiedzi na ogólnym słowie „pozytywny”.
5. Ustal, czy odwrócenie obu surowych znaków w A1 prowadzi do A3. Wyjaśnij, co zmienia się w t i c, nie odwołując się do cech człowieka.
6. Przygotuj jednozdaniowy wniosek o ograniczeniu surowego pola u. Podaj kontrprzykład spośród czterech kopert i wskaż, w jakim zakresie dodatkowe v jest informacyjne przy regule symetrycznej.

### B — Nierówny udział obu kierunków

Koperta B ma t = 2 i c = 1. Wydrukowano trzy identyczne zapisy odpowiadające P (u = 3) oraz jeden zapis odpowiadający M (v = −1). Wydrukowane kartki nie są niezależnymi obserwacjami. Są powtórzeniami zadanej wartości. Inna koperta C ma dokładnie jedną kartę P i jedną M o tych samych liczbach.

1. Zapisz cztery surowe wartości z B, a następnie sprowadź M do kierunku P, mnożąc jej zapis przez −1. Oblicz średnią ujednoliconego zbioru.
2. Dla C oblicz średnią dwóch ujednoliconych wartości. Czy jej wynik jest równy t? Porównaj go z B.
3. Uzasadnij rachunkowo wzór dla nierównych liczności: dla nP kart P i nM kart M średnia ujednoliconego zbioru wynosi t + c × (nP − nM)/(nP + nM), o ile wszystkie kopie w każdym kierunku mają dokładnie taką samą wartość.
4. Wyobraź sobie, że koperta D zawiera jeden P i trzy M przy tych samych t i c. Oblicz jej ujednoliconą średnią. Dlaczego sama zmiana liczby kopii może zmienić wynik mimo niezmiennej reguły?
5. Oblicz średnią z dwóch odrębnie potraktowanych kierunków w każdej kopercie B, C i D. Wyjaśnij, dlaczego ważenie kierunków po równo daje t w tym modelu, ale nie jest automatycznym sposobem korekty rzeczywistych danych.
6. Podaj przykład błędnego podsumowania B, które utożsamia liczbę kartek z liczbą nowych dowodów. Następnie napisz poprawione podsumowanie, w którym powtórzenia traktowane są jawnie jako odpisy.

### C — Czy para rzeczywiście odwraca kierunek?

W kopertach znajdują się pary zdań katalogowych. Każda para dotyczy oznaczonych rysunków, nie osób.

| Para | Pierwsze zdanie | Drugie zdanie |
|---|---|---|
| C1 | K, L na lewo od R | K, R na lewo od L |
| C2 | K, L na lewo od R | K, R poniżej L |
| C3 | K wydanie 1, L na lewo od R | K wydanie 2, R na lewo od L |
| C4 | K, L ma ciemniejszy odcień od R | K, R ma jaśniejszy odcień od L |
| C5 | K, L na lewo od R | K, R na lewo od L, albo oba w tym samym punkcie |

Przy C1 i C2 załóż odrębne położenia na osiach. Dla C4 oba odcienie są różne. W C5 nie podano warunku, że położenia muszą być różne.

1. Wskaż, które pary są symetrycznie przeciwnymi kierunkami opisującymi tę samą relację. Sprawdź wspólny przedmiot, oś i zakres, nie tylko obecność słowa „lewo”.
2. C2 dotyczy dwóch osi. Czy oba jej zdania mogą być prawdziwe na jednym rysunku? Opisz możliwy układ geometryczny.
3. C3 odnosi się do dwóch wydań. Jaką dodatkową informację trzeba byłoby mieć, aby potraktować je jako przeciwne kierunki jednej relacji? Czy sam wspólny tytuł K wystarczy?
4. Rozpoznaj przypadek C4. Drugie zdanie może oznaczać to samo co pierwsze, a nie jego przeciwny kierunek. Napisz rzeczywiście odwrotny opis tego samego porównania.
5. C5: sprawdź każde z trzech możliwych położeń L względem R. Czy drugie zdanie dokładnie dopełnia pierwsze przy założeniu totalnego porządku z możliwą równością? Czy jest jednak dokładnie przeciwstawną, ścisłą relacją, z jakiej korzystaliśmy w modelu bez równości?
6. Wyjaśnij, dlaczego równe liczności kartek P i M nie rozwiązują problemu, jeśli błędnie dobrano pary znaczeniowe. Wskaż jeden konkretny przypadek C2–C5, na którym widać to ograniczenie.

### D — Niepełny odczyt i niesymetryczna reguła

Koperta Z zawiera u = 3; v jest zasłonięte. Nie znamy t i c. Przyjmij najpierw zwykły model symetryczny.

1. Zaproponuj dwie pary (t,c) zgodne z u = 3, lecz dające różne v. Oblicz v dla obu.
2. Nowy odczyt pokazuje v = 1. Oblicz t i c w zwykłym modelu. Czy nowa wartość odpowiada jednej z par z zadania 1? Wskaż także, czy dotychczasowe u zmieniło się.
3. Inna kartka mówi, że reguła M nie była symetryczna: u = t + c, v = −t + 2c. Przy odczytach u = 3, v = 1 oblicz t i c dla tej nowej konstrukcji. Nie stosuj bez sprawdzenia wcześniejszej połowy różnicy.
4. Porównaj dwa wyniki t oraz c z zadań 2 i 3. Czy identyczne obserwacje u i v rozstrzygają, którą regułę stosowano, jeśli brak kartki z opisem konstrukcji?
5. Rozważ kolejny zapis: u = 0, v nieznane. Czy „0” w znanym polu i zasłonięte pole mają to samo znaczenie? Zaproponuj zgodny model z t różnym od zera oraz zgodny model t = c = 0.
6. Zapisz notatkę o ograniczeniu wniosku: odczyt, założenie o regule, wynik warunkowy i nierozstrzygnięte. Wyjaśnij, dlaczego dodanie nowej liczby pomaga tylko w ramach określonej struktury znaczeniowej i matematycznej.

## 4. Materiały

🧩 [H5P: kierunek twierdzenia i wspólny znak](../h5p/2_2_praktyka_kierunek_i_zgoda.h5p) — cztery hotspoty, cztery przewijane fazy, autorski GIF 300 × 160 z czterema klatkami po 1,8 s bez zapętlenia, trzy pytania i alternatywa tekstowa. Zadania dostępne bez animacji. Sprawdzono strukturę statyczną, bez importu do Moodle i bez testowania renderu.

[Klucz i rubryka samooceny](2_2_praktyka_kierunek_i_zgoda_klucz.md); [12 pytań samosprawdzenia](2_2_praktyka_kierunek_i_zgoda_samosprawdzenie.gift), nie egzamin.

### Źródła i materiały multimedialne

- Pew Research Center, [Writing Survey Questions](https://www.pewresearch.org/writing-survey-questions/), EN, USA, dostęp publiczny; różnica formatów odpowiedzi.
- García-Fernández i współautorzy, 2022, [To be Direct or not: Reversing Likert Response Format Items](https://www.cambridge.org/core/journals/spanish-journal-of-psychology/article/to-be-direct-or-not-reversing-likert-response-format-items/BC74817B217087BECCC31A292D8C946E), DOI 10.1017/SJP.2022.20, EN, Hiszpania; praca pierwotna dotycząca ograniczeń mieszania kierunków, licencja artykułu CC BY-NC-ND, podajemy jedynie link i własne omówienie.
- NNgroup, [Survey Response Biases in User Research](https://www.youtube.com/watch?v=zaK4xfAqpY0), 2020-01-31, EN, USA; terminologia zniekształceń odpowiedzi.
- Research Methods and Statistics (FMG, UvA), [4.9 Response and rater bias](https://www.youtube.com/watch?v=xCKQluIU_Zs), 2016-09-11, EN, Holandia; według opisu odrębne zjawiska stylów odpowiedzi.
- ULLaudiovisual — Universidad de La Laguna, [Sesgos](https://www.youtube.com/watch?v=cJDX_ePzoBQ), 2014-07-28, ES, Hiszpania; ogólne źródła zniekształceń w metodologiach ankietowych. W opisie zgłoszona licencja CC BY-NC, nie wykorzystujemy nagrania.

Weryfikacja 27.12.2026: publiczne strony, tytuły i opisy, bez odtwarzania filmów. Dostęp w poszczególnych regionach, napisy i prawa pełnego ponownego użycia nagrań niepotwierdzone. Nie kopiujemy nagrań, muzyki, narzędzi psychometrycznych ani grafik. Diagram i przykłady są autorskie.
