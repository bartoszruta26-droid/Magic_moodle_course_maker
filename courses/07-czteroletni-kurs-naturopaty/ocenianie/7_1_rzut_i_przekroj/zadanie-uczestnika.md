# 7.1 — zadanie zaliczeniowe: rzut, przekrój i brakujący wymiar 🧭

**Czteroletni kurs naturopaty, moduł 7, semestr I.** Powiązanie z lekcją [Anatomia prawidłowa człowieka](../../7_1_anatomia_prawidlowa_czlowieka.md). Zadanie weryfikuje jednocześnie znajomość płaszczyzn anatomicznych i umiejętność czytania niepełnych reprezentacji przestrzennych. Nie jest egzaminem z rozpoznawania choroby ani uprawnieniem do badania, dotykania, lokalizacji punktów zabiegowych czy obrazowania ciała. Wszystkie obiekty są papierowymi lub opisowymi abstrakcjami bez odpowiedników klinicznych. Nie używamy fotografii osób, atlasów kopiowanych bez licencji ani skanów medycznych.

## 1. Organizacja i cele

Czas: 80 minut, samodzielna praca z opcjonalną rozmową o wyniku. Materiały: kartka w kratkę, ołówek, kalkulator lub tekstowy arkusz współrzędnych; można wykonać wszystkie polecenia bez rysowania. Nie wymaga się znajomości programów 3D ani korzystania z płatnych zasobów. Uczestnik oddaje jeden uporządkowany tekst z odpowiedziami na zadania A–E; każda odpowiedź zawiera obliczenie lub uzasadnienie oraz wskazanie ograniczenia modelu. Po zakończeniu można rozwiązać oddzielny bank 12 pytań.

Efekty uczenia się:

- rozróżnienie płaszczyzny czołowej, strzałkowej i poprzecznej oraz rzutu i przekroju;
- odczyt dwóch współrzędnych z określonego widoku, bez zgadywania utraconego wymiaru;
- sprawdzenie, czy punkty pochodzą z tego samego obiektu i chwili, nim połączy się rzuty;
- opisywanie ograniczeń atlasu, schematu oraz orientacji;
- rozpoznawanie, że wspólny punkt rzutu nie oznacza zbieżności przestrzennej;
- używanie określeń anatomicznych bez nadawania modelowi znaczenia diagnostycznego.

## 2. Teoria — płaszczyzna nie jest obrazem całej przestrzeni

Anatomia opisuje struktury i ich relacje z użyciem ustalonej terminologii. FIPAT przy IFAA utrzymuje międzynarodowe nazewnictwo anatomiczne [1]. W pozycji anatomicznej kierunki prawa i lewa odnoszą się do opisywanego ciała. Płaszczyzna czołowa dzieli przestrzeń na część przednią i tylną, poprzeczna na górną i dolną, strzałkowa na prawą i lewą [2]. Szczególnym przypadkiem strzałkowej jest płaszczyzna pośrodkowa. Każda z nich może być narysowana na schemacie, a opis jej położenia powinien uwzględniać odniesienie do modelu.

Rzut i przekrój to różne reprezentacje. Uproszczony rzut równoległy w tym zadaniu zachowuje dwie z trzech współrzędnych punktu, odrzucając trzecią. Przekrój natomiast dotyczy struktur znajdujących się w określonej płaszczyźnie modelu. W rzeczywistej anatomii i obrazowaniu reprezentacje bywają bardziej złożone, mają grubość, ograniczenia i różne metody powstawania. Nie wyprowadzamy z poniższej geometrii techniki medycznej. Dobrze jest jednak umieć wyjaśnić matematycznie, dlaczego na płaskim rysunku dwie oddzielne struktury mogą się nakładać i dlaczego widok z jednego kierunku nie wystarcza do określenia położenia w trzech wymiarach.

W ćwiczeniu posługujemy się umownymi, podpisanymi osiami. X dodatnie oznacza stronę prawą modelu, Y dodatnie przód, Z dodatnie górę. Punkt początkowy O = (0,0,0) jest tylko umownym środkiem kostki, nie punktem anatomicznym. Każda jednostka ma nazwę U. Nie jest centymetrem, milimetrem, głębokością zabiegu ani współrzędną na ciele. Przy zmianie widoku nie zmienia się definicja osi modelu. Widok czołowy F zapisuje parę (X,Z), widok boczny S zapisuje (Y,Z), widok poprzeczny T zapisuje (X,Y). Wszystkie osie są jawnie podpisane; nie przyjmujemy konwencji wyświetlania obrazów klinicznych.

| Reprezentacja | Zachowuje | Traci w modelowym rzucie |
|---|---|---|
| F — widok czołowy | X i Z | Y |
| S — widok boczny | Y i Z | X |
| T — widok poprzeczny | X i Y | Z |
| Przekrój na Z = k | punkty o Z równym k | punkty poza tą płaszczyzną |

Z równych dwóch współrzędnych nie wolno wnioskować o równości trzeciej. Na przykład (2,1,4) i (2,7,4) w widoku F dają identyczną parę (2,4), choć dzieli je sześć jednostek Y. Widok S pokazuje odpowiednio (1,4) i (7,4), T zaś (2,1) i (2,7). Mamy dwa różne punkty, nie jeden. Jeżeli w opisie występuje kolor, kształt czy liczba podobnych symboli, może to ułatwiać orientację, ale nie zastępuje unikalnych identyfikatorów i legendy.

## 3. 📐 Przykład rozwiązany krok po kroku

Fikcyjny model K zawiera A = (1,2,3) i B = (1,5,3). Najpierw rysujemy lub zapisujemy rzut F: A(1,3), B(1,3), więc punkty nakładają się. Następnie zapisujemy S: A(2,3), B(5,3), co pokazuje odmienną współrzędną Y. Ponieważ Y dodatnie skierowano ku przodowi, B jest położony bardziej przednio niż A w modelu. Różnica Y wynosi 5 − 2 = 3 U. Nie zakładamy jednak, że obiekty odpowiadają narządom ciała.

W ostatnim kroku rozpatrujemy dwa przekroje: Z = 3 i Z = 4. Idealny przekrój Z = 3 zawiera oba punkty, ponieważ mają taką współrzędną. Przekrój Z = 4 nie zawiera żadnego. To nie oznacza, że model utracił punkty: płaszczyzna ich nie przecina. W rzeczywistym obrazie brak widocznej struktury może mieć rozmaite powody, a jej ocena należy do specjalisty; uproszczona kostka nie informuje o chorobie.

Jeżeli do opisu F dołączono widok S z innego modelu Q, nie możemy sklejać współrzędnych. Identyczność liczby Z w dwóch plikach nie potwierdza wspólnego obiektu. Najpierw potrzebujemy identyfikatora, wersji i orientacji. W ćwiczeniu obiekty są stabilne tylko wtedy, gdy podano to w tabeli.

```mermaid
flowchart TD
 A["Odczytaj nazwę i osie widoku"] --> B["Zapisz widoczne współrzędne"]
 B --> C{"Czy zachowano trzeci wymiar?"}
 C -->|Nie| D["Oznacz brakującą współrzędną"]
 C -->|Tak| E["Zapisz informację przestrzenną"]
 D --> F{"Czy drugi widok dotyczy tej samej wersji i punktu?"}
 F -->|Nie lub brak danych| G["Nie łącz danych; poproś o wyjaśnienie"]
 F -->|Tak| H["Zestaw zgodne współrzędne"]
 E --> I["Opisz relację i ograniczenie"]
 H --> I
 G --> I
```

Alternatywa tekstowa: najpierw ustal osie. Dwie widoczne współrzędne nie przesądzają o trzeciej. Jeśli drugi widok ma ten sam identyfikator i wersję oraz uzupełnia brakującą współrzędną, zestaw dane. Jeśli pochodzenie pozostaje nieznane, nie łącz widoków; zapisz ograniczenie. W żadnym przypadku nie przypisuj modelowym punktom stanu klinicznego.

## 4. Zadania do oddania (12 punktów)

**A. Rzut i relacja (3 pkt).** Model M zawiera P = (2,1,4), Q = (2,6,4), R = (−1,3,7). Podaj F oraz S dla wszystkich punktów, wskaż parę nakładającą się w F oraz określ kierunek Q względem P według osi Y. Policz odległość ich współrzędnych Y. Wyjaśnij ograniczenie rzutu.

**B. Przekrój (2 pkt).** Dla modelu M wskaż punkty w idealnych przekrojach Z = 4, Z = 7 i Z = 5. Prowadzący zmienia płaszczyznę, lecz nie zmienia położenia punktów. Czy brak P na Z = 5 oznacza jego usunięcie z modelu? Uzasadnij jednym zdaniem.

**C. Powiązanie widoków (3 pkt).** Karta F modelu N, wersja 2, podaje punkt J = (−2,5). Karta S tego samego modelu, wersja 2, podaje J = (4,5). Karta S modelu O, wersja 3, podaje J = (9,5). Odtwórz punkt J modelu N w trzech wymiarach. Wyjaśnij, czemu nie wybrano ostatniej karty. Napisz, jaka dodatkowa informacja byłaby konieczna, gdyby druga karta nie miała oznaczenia wersji.

**D. Niepełny widok (2 pkt).** F modelu W zawiera K = (0,8), bez żadnego dodatkowego widoku. Ułóż dwa różne przykłady punktu 3D zgodne z tym rzutem. Podaj, która współrzędna jest nieznana i czy można określić położenie przednie lub tylne względem O.

**E. Kontakt dydaktyczny (2 pkt).** Kolega opisuje: „Dwa koła zasłaniają się na rysunku, więc leżą w dokładnie tym samym miejscu; mogę na tej podstawie wybrać punkt masażu”. Napisz poprawną, życzliwą odpowiedź w 3–4 zdaniach, odwołując się do rzutu i jego ograniczeń, z propozycją następnego bezpiecznego ćwiczenia. Nie wskazuj miejsc na ciele.

## 5. 🌍 Materiały źródłowe i edukacyjne

Źródła odczytane 25.12.2026. Pozycje 1–2 są podstawą terminologii; pozostałe służą porównaniu słownictwa, nie jako instrukcja kliniczna. Nie kopiowano atlasów, filmów i preparatów.

1. IFAA/FIPAT, [The IFAA Terminologies](https://ifaa.net/committees/anatomical-terminology-fipat/fipat-ifaa%20terminologies/), EN, Terminologia Anatomica 2 (2019). Sprawdź sposób tworzenia wspólnego nazewnictwa.
2. OpenStax, [Anatomy and Physiology 2e, 1.6 Anatomical Terminology](https://openstax.org/books/anatomy-and-physiology-2e/pages/1-6-anatomical-terminology), EN; podręcznik dotyczący płaszczyzn i przekrojów.
3. Polska, [Politechnika Gdańska — Podstawy anatomii i fizjologii, J. Grudziński](https://enauczanie.pg.edu.pl/moodle/pluginfile.php/303823/mod_resource/content/1/Podstawy_Anatomii_I_Fizjologii_JG.pdf#page=12), PL, 2012 według metadanych. Porównaj nazwy osi.
4. Czechy, [Uniwersytet Masaryka — Anatomické roviny a osy](https://is.muni.cz/do/1451/e-learning/kineziologie/elportal/pages/orientace_na_tele.html), CS, 2009 według metadanych. Rozpoznaj pojęcia transverzální oraz sagitální.
5. Słowacja, [Uniwersytet Komeńskiego — Fyziológia, materiały akademickie](https://www.fpharm.uniba.sk/fileadmin/faf/Pracoviska-subory/KFT/LS_2018-2019/fyziologia_skripta_20190409_prefinal.pdf#page=10), SK, 2019; terminologia przestrzenna.
6. Rosja, [Uniwersytet Sieczenowa — materiały zaliczeniowe z anatomii](https://www.sechenov.ru/upload/iblock/703/0cn8blg1izelb7dxn9ly4fsrsf8q7olb/8_FOS_Anatomiya-cheloveka-s-osobennostyami-detskogo-vozrasta.pdf#page=41), RU, 2025 według metadanych; porównaj nazwy płaszczyzn bez wykorzystywania ich do lokalizacji zabiegowej.
7. Chiny, [Xi'an Jiaotong University — syllabus wprowadzenia do biologii człowieka](https://yxbpyc.xjtu.edu.cn/info/1086/1643.htm), ZH, 2018; zakres nauczania położenia, osi i płaszczyzn.
8. [Anatomical Terminology, Unit 1 — YouTube](https://www.youtube.com/watch?v=4b9KSladmWM), EN, 2022 według metadanych; niezależny materiał edukacyjny przypisujący podstawę OpenStax, nie oficjalne stanowisko wydawcy. Zweryfikowany tytuł, opis i wskazanie podręcznika, nie odtwarzano filmu. Porównaj słownik z pozycją 2; nie kopiuj treści ani nie wykonuj czynności na osobach.

**Status:** zadanie do recenzji anatomistycznej i dydaktycznej; brak importu do Moodle i danych rzeczywistych.
