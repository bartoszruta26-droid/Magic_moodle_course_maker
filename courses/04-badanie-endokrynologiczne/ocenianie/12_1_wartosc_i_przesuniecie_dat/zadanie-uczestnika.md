# 12.1 • 📘 Zadanie oceniane: dwie reguły wartości kart i przesunięcie dat

**Powiązanie programowe:** [12.1 Wprowadzenie do wpływu stylu życia na układ hormonalny](../../12_1_wprowadzenie_do_wplywu_stylu_zycia_na_uklad_hormonalny.md), jedynie w zakresie metodologicznego rozumowania o porównywaniu różnych scenariuszy w czasie. To odrębne zadanie matematyczne na fikcyjnych papierowych kartach wystawy. Nie opisuje zachowań, preferencji, stanu zdrowia lub decyzji rzeczywistych osób, nie jest modelem klinicznym i nie służy do oceniania samokontroli. Nie wykonujemy badań, nie wprowadzamy oddziaływań, nie podejmujemy decyzji dotyczących leczenia, diety, aktywności, uzależnień ani finansów. Punkty oraz daty są abstrakcyjne, nie są pieniędzmi, dawkami, czasem fizjologicznym, realnymi planami czy wynikiem pomiaru.

## 1. Cel i organizacja

Po rozwiązaniu czterech stacji potrafisz obliczyć wartości dwóch kart według jawnie podanego współczynnika, odróżnić wartość karty od jej liczby punktów, sprawdzić, czy porządek dwóch opcji zmienia się przy przesunięciu wspólnego punktu oceny, i rozpoznać ograniczenia niepełnego zapisu. Wykażesz na przykładzie, że dwie reguły zgodne przy jednym odstępie nie muszą dawać tej samej wartości przy następnym. Nauczysz się rozróżniać zmianę układu opcji, zmianę współczynnika i przeliczenie według stałej reguły przy innym punkcie odniesienia.

Zadanie przeznaczone jest do pracy na papierze. Każdy punkt stacji ma jedno zasadnicze kryterium, łącznie 24 pkt według [oddzielnego klucza](klucz-prowadzacego.md). To nie jest skala służąca do pomiaru osoby; oceniamy wyłącznie rozwiązanie konkretnej, jawnie zdefiniowanej łamigłówki. Możesz używać ułamków zwykłych albo przybliżeń dziesiętnych. Tam, gdzie dwie liczby są blisko siebie, pokaż porównanie bez zaokrąglania i opisz, czy rozpoznajesz równość, większą czy mniejszą wartość. Zapisuj wersję reguły i punkt oceny przy każdym wyniku. Nie wolno zmieniać parametrów tylko po to, aby uzyskać oczekiwaną odpowiedź.

## 2. Teoria: liczba punktów i wartość zależna od odstępu

Karta X ma nadrukowaną liczbę punktów x oraz indeks udostępnienia T, np. 10 punktów w etapie 2. Punkt oceny t nie jest indeksem udostępnienia. W przykładach t oraz T są nieujemnymi liczbami całkowitymi, a t nie może być większe od T. Odstęp d wynosi T−t. Nadrukowana liczba x pozostaje stała, ale według umownej reguły gry przeliczona wartość V zależy od odstępu: V=x·D(d). Porównujemy dwie opcje, nie sumujemy ich; obie karty nie są zamienne na pieniądze, a punkty nie ulegają fizycznemu zanikowi. Nie zachodzi żadne rzeczywiste wydanie zasobu.

Wybieramy dwie jawne funkcje:

| Reguła | Współczynnik | Parametr dydaktyczny |
|---|---|---|
| E, wykładnicza | D_E(d)=δ^d | δ=4/5 |
| H, hiperboliczna | D_H(d)=1/(1+kd) | k=1/4 |

W obu regułach D(0)=1, więc przy d=0 przeliczona wartość jest równa nadrukowanym punktom. Obie mają D(1)=4/5, ale dalsze odstępy ujawniają różnicę. D_E(2)=16/25=0,64, natomiast D_H(2)=2/3≈0,6667. D_E(3)=64/125=0,512, D_H(3)=4/7≈0,5714. Same funkcje są przykładami matematycznymi; parametry zostały wymyślone na potrzeby zadania. Nie wywodzimy ich z badań na ludziach.

W regule E każde zwiększenie odstępu o jedną jednostkę mnoży współczynnik przez tę samą liczbę 4/5. W H współczynnik także maleje, ale iloraz D_H(d+1)/D_H(d) zależy od d. Ważne: mówimy o stosunku dwóch umownych wartości w tym samym momencie oceny, nie o procentowym ubytku prawdziwego zasobu. Jeśli wybieramy pomiędzy kartą wcześniejszą x w T oraz kartą późniejszą y w T+g, g>0, stosunek wartości późniejszej do wcześniejszej wynosi:

E: V_y/V_x=(y/x)·δ^g.

H: V_y/V_x=(y/x)·(1+kd)/(1+k(d+g)).

W E wspólny odstęp d skraca się w ilorazie, ponieważ δ^d występuje w liczniku i mianowniku. Przy zachowaniu stałych x, y, g oraz δ, zmiana d nie zmienia porządku. W H iloraz zależy od d. Dla g>0 i k>0 wraz ze wzrostem wspólnego odstępu iloraz współczynników zbliża się do jedności. Nie oznacza to, że każda para kart musi zmienić porządek, lecz że istnieją takie pary, dla których zmienia się on przy innym punkcie oceny mimo niezmiennej reguły.

Nie należy utożsamiać wykładniczej postaci funkcji z "zawsze ta sama wartość": wartości bezwzględne obu kart zmieniają się, ale względny porządek utrzymuje się w podanym modelu. Również w regule H nie każde przeliczenie prowadzi do zmiany porządku. Wniosek jest warunkowy: dotyczy dwóch dodatnich liczb punktów i jawnych reguł, przy niezmienionych indeksach opcji, bez dodatkowego kryterium i bez innych kart. Jeżeli zmieniono samą regułę, nie wolno interpretować różnicy jako skutku przesunięcia dat przy tej samej regule.

## 3. Rozwiązany przykład W

Karta P ma 10 punktów w etapie 2, karta Q 12 punktów w etapie 3. Punkt oceny t może być 0 lub 2. Obie opcje oraz parametry pozostają stałe.

| Reguła | t | odstępy P,Q | V_P | V_Q | większa wartość |
|---|---:|---|---:|---:|---|
| E | 0 | 2,3 | 6,4 | 6,144 | P |
| E | 2 | 0,1 | 10 | 9,6 | P |
| H | 0 | 2,3 | 20/3≈6,667 | 48/7≈6,857 | Q |
| H | 2 | 0,1 | 10 | 9,6 | P |

W H przy t=0 porównujemy ułamki 20/3 i 48/7: iloczyny krzyżowe 20·7=140 oraz 48·3=144. Zatem Q ma nieznacznie większą wartość. Przy t=2 reguła H nadal ma ten sam parametr, ale P już nie ma odstępu, Q zaś ma odstęp 1. P ma 10, Q 9,6; porządek się odwraca. To czysto matematyczny skutek tego, jak gra przelicza wartości przy różnych punktach odniesienia. Nie oznacza ani błędu, ani zmiany psychicznej osoby.

Dla E w t=0 iloraz Q/P wynosi 12/10·4/5=24/25. W t=2 ten sam iloraz pozostaje 24/25. Zwiększenie wartości obu kart nie znaczy, że stały się równe. Dla H w t=0 iloraz wynosi 12/10·6/7=36/35, a w t=2 wynosi 24/25. W obu przypadkach nadrukowane 10 i 12 pozostają identyczne.

![Dwie reguły i te same karty P i Q przy t0 oraz t2: E zachowuje P przed Q; H zmienia Q przed P na P przed Q.](../../materialy/12_1_wartosc_i_przesuniecie_dat.svg)

```mermaid
flowchart TD
    A["Stałe nadruki x,y oraz indeksy T,U"] --> B["Punkt oceny t"]
    B --> C["Oblicz dwa odstępy"]
    C --> E["E: stały iloraz dla stałej różnicy"]
    C --> H["H: iloraz zależy od wspólnego odstępu"]
    E --> Z["Porównaj wartości"]
    H --> Z
    Z --> R["Sprawdź, czy zmieniła się reguła, czy punkt oceny"]
```
Alternatywa: najpierw ustalamy obie karty, następnie punkt oceny i dwa odstępy. Każdą wartość obliczamy według tej samej jawnej reguły. W E przy stałej różnicy odstępów stosunek wartości jest niezależny od ich wspólnego przesunięcia; w H zależy od tego przesunięcia. Porównujemy wartości i wskazujemy przyczynę zmiany bez wnioskowania o osobie.

## 4. Stacja A — tabela współczynników i porządek kart

Przyjmij reguły E i H jak w teorii. Karty A i B mają po 20 punktów. A ma indeks 3, B indeks 5. Punkt oceny t=1, a następnie t=3. Nie zmieniaj żadnych nadruków ani indeksów.

1. Sporządź tabelę D_E(d) i D_H(d) dla d od 0 do 4, używając ułamków albo co najmniej czterech cyfr po przecinku. Zaznacz, gdzie wartości reguł są równe. Jeżeli porównujesz przybliżenia, wyjaśnij, dlaczego samo zaokrąglenie może ukryć różnicę.
2. Dla t=1 wskaż odstępy kart A, B i ich różnicę. Oblicz w E obie wartości. Jeśli używasz tabeli, odnotuj, które współczynniki przypisałeś poszczególnym kartom. Zachowaj nadruki równe 20.
3. Dla tego samego t=1 oblicz wartości w H. Porównaj E i H dla A oraz osobno dla B, a następnie porównaj A do B w ramach jednej reguły. Wyjaśnij, dlaczego są to dwa różne rodzaje porównań.
4. Przesuń punkt oceny do t=3. Oblicz obie wartości według obu reguł. Sprawdź, czy porządek się zmienia. Zapisz, że porządek może być niezmienny również w H, mimo zmiany ilorazu między kartami.
5. Oblicz ilorazy V_B/V_A dla E i dla H przy obu punktach oceny. Wskaż parę równych ilorazów w E i dwie różne liczby w H. Nie dodawaj wartości kart. Zapisz, dlaczego przy równych nadrukach w obu regułach karta o mniejszym odstępie ma większą wartość.
6. Wyjaśnij w dwóch zdaniach, czym różni się wzrost przeliczonej wartości A przy przesunięciu punktu oceny od zmiany liczby 20 nadrukowanej na karcie. Następnie zapisz, dlaczego t=4 nie wolno bezpośrednio uwzględnić w porównaniu obu kart według zadanych reguł dziedziny.

## 5. Stacja B — warunek odwrócenia porządku

Karta C ma 10 punktów w etapie 8, D ma 11 punktów w etapie 9. Porównuj te same karty dla t=0, t=2 i t=8. Przy d=8,6,0 różnica odstępów pozostaje 1. Pracuj bez zmiany współczynników.

1. Wylicz w E iloraz V_D/V_C bez wyznaczania wszystkich wartości bezwzględnych. Zapisz, dlaczego przy tej samej różnicy odstępów porządek E nie zależy od t. Czy D ma większą wartość wyłącznie dlatego, że na nadruku 11 jest większe od 10?
2. W H dla t=0 oblicz wartości C i D i porównaj ułamki. Nie wnioskuj z samego faktu, że współczynnik D jest mniejszy niż współczynnik C, ponieważ liczby punktów są różne.
3. Dla t=2 oblicz dokładnie V_C oraz V_D i sprawdź, czy zachodzi równość. Nie używaj arbitralnej zasady rozstrzygania remisu. Jeśli wartości są równe, wypisz obie równorzędne możliwości.
4. Dla t=8 oblicz wartości H. Porównaj porządek z t=0 i t=2. Wskaż, czy zmieniła się reguła lub karta, czy tylko punkt oceny.
5. Ustal granicę dla d — odstępu wcześniejszej C — przy której V_D>V_C w H. Wyprowadź nierówność od (11/10)·(1+d/4)/(1+(d+1)/4)>1, przemnóż przez dodatnie mianowniki. Zaznacz, że jest to granica w umownej grze, nie próg fizjologiczny, psychologiczny czy diagnostyczny.
6. Porównaj przypadek W (10 i 12) z B (10 i 11) w H dla tego samego d. Zapisz, dlaczego większa liczba punktów późniejszej karty zmienia warunek porządku. Wskaż konkretny wspólny odstęp d=2, dla którego W ma inną relację niż B.

## 6. Stacja C — jaka zmiana odpowiada za zmianę porządku?

W fikcyjnym katalogu prowadzący łamigłówkę otrzymał cztery zapisy, opisane w tabeli. Każda para jest porównywana samodzielnie.

| Wersja | P: x,T | Q: y,U | t | funkcja |
|---|---|---|---:|---|
| C1 | 10,2 | 12,3 | 0 | H |
| C2 | 10,2 | 12,3 | 2 | H |
| C3 | 10,2 | 12,3 | 0 | E |
| C4 | 10,4 | 12,5 | 2 | H |

W C1 i C2 te same karty i funkcja mają różne punkty oceny. W C3 te same karty i punkt oceny mają inną regułę. W C4 zmieniono indeksy kart razem z punktem oceny, zachowując odstępy C1. Nie przyjmuj, że ta sama relacja porządku zawsze oznacza identyczne okoliczności.

1. Porównaj C1 i C2. Na podstawie W zapisz kierunek każdej relacji i wynik ilorazu. Wskaż pojedyncze zmienione pole tabeli; wszystkie pozostałe zachowano. Wniosek ogranicz do abstrakcyjnego modelu.
2. Porównaj C1 i C3. Wypisz relacje i wskaż, dlaczego zmiana porządku nie jest skutkiem przestawienia dat. W tym przypadku zmienioną przesłanką jest jawna funkcja.
3. Oblicz odstępy w C4. Ustal, czy są identyczne z C1, a następnie porównaj obie wartości. Wyjaśnij różnicę pomiędzy przesunięciem punktu oceny bez przesuwania kart a jednoczesnym przesunięciem wszystkich indeksów o tę samą wartość.
4. Rozważ nową wersję C5: P=10,T=2, Q=13,U=3, t=2, funkcja H. Oblicz wartości. Porównaj C2 i C5, wskaż zmienione pole. Nie przypisuj zmiany samej funkcji lub manipulacji indeksem, jeżeli zmienił się nadruk.
5. Zapisz przykład dwóch różnych wersji dających identyczny porządek, ale różne wartości. Skorzystaj z C1–C5 lub stacji A. Uzasadnij, dlaczego zapis samego znaku większości nie wystarcza do odzyskania funkcji, nadruków ani punktu oceny.
6. Sporządź uporządkowaną kartę wyjaśnienia: "wersja", "stałe pola", "zmienione pole", "odstępy", "wartości", "porządek". Wypełnij dla C1 i C3. Wnioski mają być czytelne dla osoby, która nie widzi Twoich obliczeń pomocniczych, ale nie powinny zawierać ocen prawdziwego zachowania lub intencji.

## 7. Stacja D — niepełny zapis i ograniczenie wnioskowania

Nowa karta F ma 15 punktów w etapie 1, karta G 18,5 punktu w etapie 2. W archiwum papierowej gry są dwa wpisy. D1: t=1, większa wartość F, funkcja nieznana spośród E i H. D2: t=0, większa wartość G, funkcja nieznana spośród tych samych dwóch. Nie zakładaj, że wpisy odnoszą się do jednej reguły, dopóki nie przeanalizujesz obu możliwości. Wszystkie nadruki i indeksy są podane.

1. Dla D1 oblicz wartości F i G w E i w H. Zapisz wszystkie reguły zgodne z zapisem. Rozróżnij "obie pasują" od "żadna nie pasuje" oraz od "jedna została określona".
2. Dla D2 oblicz wartości F i G w E i H. Porównaj dokładnie, zwłaszcza w H. Jeżeli zapis jest zgodny tylko z jedną regułą, wyjaśnij, z którą. Nie dopisuj żadnego nowego parametru.
3. Rozważ wspólną deklarację "w D1 i D2 użyto tej samej niezmiennej reguły spośród E,H". Wskaż, czy istnieje funkcja zgodna z oboma wpisami. Jak zmienia się zakres wnioskowania w porównaniu do samego D1?
4. Rozważ inny wpis D3: t=0, F ma wartość 12, G ma wartość nieznaną, funkcja nieznana. Ustal, czy znajomość wartości tylko F rozróżnia E i H. Uzasadnij, odwołując się do odstępu i właściwości D(1).
5. Gdy w D3 odzyskujemy pełną wartość G=37/3 (bez zaokrąglania), sprawdź zgodność z E i H. Następnie rozważ zapis G zaokrąglony do liczby całkowitej 12 i określ, czy nadal rozróżnia reguły. Zastosuj zwykłe zaokrąglanie do najbliższej liczby całkowitej.
6. Napisz końcowe rozróżnienie: obserwacja wartości jednej karty przy odstępie 1, porównanie pary oraz pełny zapis dwóch wartości przy konkretnym t. Wyjaśnij, dlaczego zgodność z jedną z dwóch z góry podanych funkcji nie dowodzi, że nie istnieje trzecia reguła zgodna z tymi samymi danymi.

## 8. Dodatkowe materiały i samoocena

[Pakiet H5P](../../h5p/12_1_wartosc_i_przesuniecie_dat.h5p) przedstawia cztery pola odkrywane hotspotami, cztery fazy z animacją GIF i trzy pytania z feedbackiem. Dostępny opis tekstowy powtarza relacje. Animacja nie jest potrzebna do obliczeń. Sprawdzono statycznie format i strukturę na lokalnym wzorcu kursu, bez importu do Moodle i bez potwierdzenia renderu.

Źródła pojęć:
- [MIT OpenCourseWare, Time Preferences (Theory), lectures 3–4](https://ocw.mit.edu/courses/14-13-psychology-and-economics-spring-2020/cbf97eb1c56637d630a791e13cd80872_MIT14_13S20_lec3_4.pdf), Frank Schilbach, 2020: wykład omawia m.in. wykładniczą oraz quasi-hiperboliczną postać, nie identyczną z prostą H z tego zadania.
- [Duke University, Risk and Time Preferences](https://polsci240-site-7ef0ae.pages.oit.duke.edu/lectures/12_risk_and_time_preferences.html), materiał akademicki o funkcjach i spójności porządku.
- [Laibson, Golden Eggs and Hyperbolic Discounting](https://dash.harvard.edu/entities/publication/73120378-8460-6bd4-e053-0100007fdf3b), 1997: źródło historyczne o dynamicznej niespójności w modelu ekonomicznym. Wykorzystano wyłącznie ideę matematycznej zmiany porządku, bez zastosowań ekonomicznych lub psychologicznych.

Publiczne multimedia do opcjonalnego pogłębienia pojęć formalnych:
- [Lecture 3: Time Preferences (Theory) I](https://www.youtube.com/watch?v=UbRlSqmN4uM), MIT OpenCourseWare, Frank Schilbach, 27.09.2021, angielski, metadane podają CC BY-NC-SA.
- [Lecture 4: Time Preferences (Theory) II](https://www.youtube.com/watch?v=_iNqssktTto), ten sam kurs MIT, 27.09.2021, angielski, CC BY-NC-SA według metadanych.
- [Uncertainty and the Rational Expectations Hypothesis](https://oyc.yale.edu/economics/econ-251/lecture-15), Open Yale Courses, wykład 15, angielski, część o matematycznej formie dyskontowania; daty publikacji nagrania nie potwierdzono.

Nie odtwarzano materiałów, nie potwierdzono wszystkich praw do ich reprodukcji; podano linki. Wykłady ekonomiczne mają szerszy zakres niż łamigłówka. Nie kopiujemy ich przykładów ani zastosowań, a nasze liczby są niezależnymi danymi fikcyjnymi. Wszystkie schematy własne.
