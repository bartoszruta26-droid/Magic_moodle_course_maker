# 3.5 — Zadanie oceniane: przesunięcie, zmiana długości i odkształcenie względne

Moduł 3, temat [Badanie klatki piersiowej i tułowia](../../3_5_badanie_klatki_piersiowej_i_tulowia.md). Sprawdzamy podstawowe rozumienie języka opisu kształtu na wyłącznie fikcyjnych, jednowymiarowych papierowych odcinkach. Nie jest to ćwiczenie badania osoby ani interpretacji obrazu ciała. Wszystkie liczby mają umowne jednostki u; nie są pomiarami biomedycznymi. Nie wolno stosować wyników do zdrowia, diagnoz, procedur czy decyzji terapeutycznych.

## 🎯 Instrukcja i kryteria

Celem jest odróżnienie ruchu całego obiektu względem osi od zmiany odległości między jego oznaczonymi punktami. Uczeń potrafi obliczyć odkształcenie względne przy określonym stanie odniesienia, odróżnić odkształcenie lokalne od średniego i rozpoznać, kiedy brakuje informacji o zgodności punktów.

Przygotuj cztery arkusze i prostą oś liczbową. Nie trzeba używać prawdziwych materiałów sprężystych ani dokonywać pomiarów. Każdy z czterech zestawów ma sześć podzadań za jeden punkt (24 punkty razem). W każdym podaj obliczenie lub uzasadnienie oraz nazwij użyte odniesienie. Osobny klucz opisuje częściową ocenę. Możesz zapisać odpowiedzi w postaci tekstowej zamiast graficznej.

## 1. Teoria w modelu papierowym

W modelu punkt A ma początkowe położenie a, a punkt B położenie b, przy b > a. Odległość początkowa L0 = b − a. Po zmianie położenia a1 i b1 dają długość L1 = b1 − a1, tak długo, jak zachowano kolejność A, B. Przemieszczenia punktów wynoszą dA = a1 − a i dB = b1 − b. Zmiana długości dL = L1 − L0 jest różnicą tych przemieszczeń, dB − dA. Jeżeli oba końce przesuwają się o jednakową wartość, długość jest taka sama. Można to nazwać translacją w tym jednowymiarowym modelu, a nie odkształceniem odcinka.

Odkształcenie względne e = (L1 − L0)/L0 jest bezwymiarowe. Równa zmiana długości dwóch obiektów o odmiennym L0 może odpowiadać różnym względnym odkształceniom. Znak dodatni lub ujemny zależy od tego, czy odcinek biegł w zachowanej orientacji i czy jego bieżąca długość przekracza odniesienie, czy jest mniejsza. Nie wprowadzamy ani norm, ani progów. Gdy L0 nie jest znane lub wynosi zero, taki iloraz nie jest określony. Nie zastępujemy go dowolną liczbą ani nie opisujemy jako zera.

Długość całkowita odcinka podzielonego na części jest sumą długości tych części. Dla spójnych i rozłącznych pododcinków o dodatniej długości początkowej odkształcenie względne całości jest średnią odkształceń lokalnych ważoną długością początkową. Równość średniej całkowitej nie oznacza równości lokalnej. Nie wolno również wnioskować o przemieszczeniach punktów pośrednich z samego wyniku dla końców.

| Zapis | Znaczenie | Warunek |
|---|---|---|
| dA, dB | Przesunięcia punktów w jednej osi | Ten sam punkt i układ współrzędnych |
| dL | Zmiana długości | Długości wyrażone w tych samych jednostkach |
| e | Względna zmiana długości | Niezerowe dodatnie L0 |
| e lokalne | Zmiana względna konkretnego pododcinka | Znane odpowiadające sobie końce |
| ? | Nieustalona wielkość | Nie wolno zastąpić zerem |

W podręcznikach mechaniki odkształcenie jest odrębne od naprężenia, które wymaga związku siły z powierzchnią. Tutaj mamy wyłącznie papierowy opis zmian położeń. Nie wyznaczamy sił, właściwości materiału ani mechanizmu przyczynowego z samej geometrii. Teoria odkształcenia jest pomocna w precyzyjnym rozumieniu opisu zmiany kształtu, lecz nie pozwala interpretować ciała człowieka na podstawie tych kart.

![Cztery odcinki modelowe: odniesienie, translacja, wydłużenie i nierówne wydłużenie lokalne.](../../materialy/3_5_przesuniecie_i_odksztalcenie.svg)

```mermaid
flowchart TD
 A[Punkty początkowe A B] --> B[Punkty końcowe A1 B1]
 B --> C{Tożsamość obu punktów znana?}
 C -->|tak| D[Oblicz dA dB i dL]
 C -->|nie| E[Zachowaj brak odniesienia]
 D --> F{Znana dodatnia L0?}
 F -->|tak| G[Wyznacz względną zmianę e]
 F -->|nie| H[e nieokreślone]
 G --> I[Sprawdź osobno odcinki lokalne]
```

Alternatywa tekstowa: najpierw identyfikujemy te same punkty w obu stanach, następnie obliczamy przemieszczenia i różnicę długości, a dopiero przy dodatnim znanym L0 obliczamy iloraz względny. Jeśli potrzebne są informacje lokalne, wymagają odpowiadających sobie punktów pośrednich.

## 2. Rozwiązany przykład W

Karta W0 opisuje punkty A = 2, M = 6, B = 12. Karta W1 opisuje te same oznaczenia w tym samym układzie: A = 5, M = 9, B = 15. Każdy punkt przesunął się o +3. L0 = 12 − 2 = 10 u; L1 = 15 − 5 = 10 u. dL = 0 u, a e = 0. Pododcinki A–M oraz M–B nadal mają długości 4 i 6 u. Dane są zgodne z jednolitą translacją wymienionych punktów. Nie wiemy, co działo się między nimi w nieopisanych momentach.

Karta W2 ma A = 5, M = 11, B = 17. Przesunięcia względem W0 wynoszą +3, +5 i +5 u. L1 = 12 u, dL = +2 u i e = 2/10 = 0,2. Lokalnie A–M zmieniło się z 4 do 6 u, eAM = 2/4 = 0,5. M–B zachowało 6 u, eMB = 0. Średnia ważona (4·0,5 + 6·0)/10 wynosi 0,2, zgodnie z całością. Nieważona średnia (0,5 + 0)/2 = 0,25 nie odpowiada odkształceniu całego odcinka, ponieważ obie części miały odmienne długości odniesienia.

Zapis dwóch wyników nie powinien sprowadzać obu kart do stwierdzenia „B przesunął się w prawo”. W1 i W2 rzeczywiście spełniają taki opis, ale tylko W2 wykazuje zmianę rozmiaru odcinka A–B względem W0. Dobrze sporządzona notatka wskazuje odniesienie, odrębną miarę położenia i długości oraz niepewność dotyczącą nienarysowanych części. Nie wyciąga wniosków o materiale z samego przemieszczenia.

## 3. 🔎 Stacja A — translacja i zmiana długości

W kartotece oś pozostaje niezmienna, a punkty P i Q zachowują tożsamość.

| Karta | P | Q |
|---|---:|---:|
| A0 | 1 | 9 |
| A1 | 5 | 13 |
| A2 | 5 | 15 |
| A3 | −2 | 6 |
| A4 | −2 | 4 |

A1. Oblicz L0, a następnie dP, dQ i dL dla A1 względem A0. Wyjaśnij, dlaczego przesunięcie końca Q nie wystarcza do ustalenia odkształcenia.

A2. Dla A2 podaj wszystkie trzy zmiany oraz e względem A0. Czy można traktować przesunięcie Q jako zmianę długości? Uzasadnij liczbami.

A3. Porównaj A1 i A3, wskazując przesunięcia, długości i e. Czy odmienny kierunek translacji zmienia długość? Zapisz dwa zdania bez odwołania do koloru.

A4. Dla A4 oblicz dL i e względem A0. Jaki znak ma przesunięcie P, a jaki zmiana długości? Wyjaśnij, dlaczego znak przemieszczenia pojedynczego punktu nie definiuje znaku e.

A5. Przepisz A2 w innym układzie dodając +100 do obu współrzędnych A0 i A2. Powtórz obliczenie dL i e. Następnie dodaj +100 wyłącznie do A2, nie zmieniając A0; wyjaśnij, które wielkości porównawcze tracą oczywiste znaczenie jako przemieszczenia w jednym układzie.

A6. Karta A5 zawiera tylko Q = 15 bez P. Wskaż, czy można obliczyć przesunięcie Q względem A0 oraz czy można wyznaczyć dL lub e. Zapisz pełny status brakującego pola.

## 4. Stacja B — odległość bezwzględna i podstawa ilorazu

Trzy odcinki mają osobne identyfikatory M, N i O.

| Odcinek | Stan 0 | Stan 1 | Stan 2 |
|---|---:|---:|---:|
| M | 5 | 7 | 5 |
| N | 10 | 12 | 10 |
| O | 20 | 24 | 22 |

B1. Oblicz dL i e dla M oraz N w stanie 1 względem stanu 0. Porównaj kolejność obiektów według obu miar. Wyjaśnij, dlaczego ocena na podstawie samych dwóch jednostek zmiany nie rozstrzyga odkształcenia względnego.

B2. Oblicz analogicznie wartości dla O. Wskaż, który odcinek ma tę samą względną zmianę co N, a który tę samą bezwzględną zmianę co N. Uzasadnij.

B3. Dla O w stanie 2 oblicz e względem stanu 0, a następnie względem stanu 1. Zapisz nazwę odniesienia obok każdego wyniku. Czy oba wyniki mogą być poprawne jednocześnie?

B4. Oblicz iloczyn współczynników długości L1/L0 oraz L2/L1 dla O. Porównaj go z L2/L0. Następnie dodaj oba odpowiadające odkształcenia względne i wyjaśnij, dlaczego zwykłe dodawanie wartości liczonych według różnych podstaw nie musi dawać zmiany całkowitej.

B5. M wrócił w stanie 2 do długości początkowej. Oblicz zmianę względem stanu 1 i względem stanu 0. Jak opisać oba wyniki bez twierdzenia, że obiekt w całym okresie nie zmieniał długości?

B6. Nowa karta X zawiera stan 1 równy 4 u i puste pole stanu 0. Inna karta Y zawiera L0 = 0, L1 = 4. Rozróżnij przyczynę niemożności obliczenia e. Czy można obliczyć dL dla Y?

## 5. Stacja C — części nierówne i zmiana lokalna

Karta C0: A = 0, M = 2, B = 10. C1: A = 0, M = 4, B = 12. C2: A = 0, M = 2, B = 12. C3: A = 0, M = 1, B = 10. Punkty odpowiadają sobie między kartami, a części A–M i M–B są rozłączne poza wspólnym końcem.

C1. Oblicz długości obu części w C0 oraz C1. Podaj e lokalne, e całości i średnią ważoną. Porównaj ją z nieważoną.

C2. Powtórz rachunek dla C2 względem C0. Które wyniki całkowite są takie same jak w C1 i które lokalne się różnią? Wyjaśnij, dlaczego nie wolno przenosić wyniku całkowitego na obie części.

C3. Dla C3 oblicz e lokalne i całkowite. Opisz, jak możliwe jest zerowe odkształcenie całkowite przy zmianach lokalnych o przeciwnych znakach.

C4. Zaproponuj kartę C4 o A = 0, M = ?, B = 12 tak, aby obie części miały jednakowe e względem C0. Wyznacz M i sprawdź oba odcinki. Wyjaśnij, czy ten wariant wynika jednoznacznie z samych końców.

C5. W C5 znamy A = 0 i B = 12, lecz brak M. Wskaż wyniki możliwe do obliczenia i nieustalone. Podaj dwa różne modele uzupełnienia zgodnego z końcami, korzystając z wcześniejszych kart.

C6. Przygotuj zdanie porównawcze dla C1 i C2: zachowaj wspólne odniesienie, różnicę rozkładu lokalnego i granicę wniosku. Nie przypisuj częściom rzeczywistych właściwości fizycznych.

## 6. Stacja D — jakość odniesienia i znaczenie opisu

D0: punkty A = 3, M = 8, B = 13, jednostka u. D1: A = 6, M = 13, B = 18, jednostka u. D2: karta o identyfikatorach P = 6, R = 13, Q = 18, jednostka u, ale bez mapowania P/R/Q na A/M/B. D3: tabela D1 przepisana w jednostce v, gdzie 1 u = 2 v, zawiera 12, 26, 36. D4: karta zawiera ten sam zapis liczbowy co D3 bez jednostki.

D1. Dla D1 względem D0 oblicz dA, dM, dB oraz e całości i części. Wskaż, czy równa zmiana obu końców występuje. 

D2. Czy D2 wystarcza, aby przypisać przemieszczenia punktów A/M/B? Jakiego rodzaju informacji brakuje? Odróżnij długość między dwiema skrajnymi pozycjami na karcie D2 od zmiany długości tego samego oznaczonego odcinka.

D3. Przelicz D0 do jednostki v, następnie porównaj z D3. Wykaż, że zmiana długości ma dwukrotną wartość liczbową, ale e nie zmienia się. Nie nazywaj przepisania tabeli nowym stanem.

D4. D4 nie ma jednostki. Czy można porównać ją z D0 tak samo jak D3? Ułóż notatkę o nieustaleniu zamiast przyjmowania jednostki domyślnej.

D5. Zapisz, które wnioski o położeniu, długości i lokalnej zmianie można sformułować dla D1, a które o naprężeniu, przyczynie zmiany i właściwościach materiału pozostają nieustalone. 

D6. Sporządź końcowy zapis z czterech pól: identyfikatory, jednostka, odniesienie i wynik. Podaj osobno brak w D2 i brak w D4. Nie interpretuj obu braków jako braku samej zmiany.

## 📎 Dodatkowe materiały

[Infografika H5P](../../h5p/3_5_przesuniecie_i_odksztalcenie.h5p) — cztery hotspoty, cztery fazy odkrywania obrazów, autorski GIF 4 klatki po 1,8 sekundy bez pętli i trzy pytania formatywne z informacją zwrotną. Alternatywa tekstowa powyżej, przykład W i tabela. Pakiet nie został importowany ani uruchomiony w Moodle; walidacja jest statyczna. Formalny bank 12 pytań znajduje się w question-bank/3_5.gift; jego wynik jest odrębny od oceny czterech stacji.

Źródła zweryfikowane 27.12.2026: [OpenStax, Fizyka dla szkół wyższych, 12.3](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/12-3-naprezenie-odksztalcenie-i-modul-sprezystosci), PL; [MIT OCW, D. Roylance, Kinematic Equations](https://ocw.mit.edu/courses/3-91-mechanical-behavior-of-plastics-spring-2007/411e40182a4d1b0649bc0fb34cc67ae4_08_kin.pdf), EN 2000. Korzystamy z definicji mechaniki, nie z procedur klinicznych.

Multimedia, metadane publiczne sprawdzone bez odtwarzania i bez potwierdzenia praw reprodukcji: USA EN, [LearnChemE, Engineering Stress and Strain](https://www.youtube.com/watch?v=7Eiv7Qr4HQ8), 2012, University of Colorado Boulder; Indie EN, [NPTEL IIT Kharagpur, Lecture 17 Application of Stress/Strain](https://www.youtube.com/watch?v=U7CPRj1T5n8), 2008, S.K. Bhattacharyya; Indie EN, [NPTEL IIT Madras, Strain Displacement Gradient Relation](https://www.youtube.com/watch?v=R9blUtaJmXQ), 2019. Wyłącznie linki; materiały mają szerszy zakres niż nasze zadanie i nie wymagamy ich oglądania. 
