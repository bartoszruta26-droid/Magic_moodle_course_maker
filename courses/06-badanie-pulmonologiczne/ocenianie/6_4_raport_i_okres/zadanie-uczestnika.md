# 6.4. Zadanie oceniane: sprawozdanie epidemiologiczne i granice jego interpretacji 📊

Powiązanie z [lekcją 6.4 – Gruźlica płuc](../../6_4_gruzlica_pluc.md): cele epidemiologii, porządkowania dokumentacji według czasu oraz przekazywania informacji z poszanowaniem godności. Forma: indywidualna praca z papierową tabelą i prostymi obliczeniami, około 55 minut. Wszystkie liczby odnoszą się do fikcyjnej biblioteki i zgłoszeń o stanie jej książek. Nie są danymi o zdrowiu ludzi, przypadkach zakażenia ani zachorowaniach. Nie analizujemy żadnych rzeczywistych danych o występowaniu gruźlicy w konkretnej grupie lub miejscu.

**Bezpieczeństwo:** nie wykonujemy żadnych badań biologicznych, nie używamy materiałów medycznych, nie kontaktujemy się z osobami chorymi i nie ustalamy rozpoznania ani leczenia. Ćwiczenie dotyczy wyłącznie czytania publicznych opisów metodologicznych oraz logicznej interpretacji syntetycznych formularzy. W realnej sytuacji zagrożenia życia należy niezwłocznie wezwać właściwą pomoc, w Polsce 112 lub 999; nie odraczamy jej na rzecz sporządzania raportów. Nie zastępujemy obowiązujących procedur fachowego nadzoru.

## 1. Co trzeba umieć

Dane epidemiologiczne pomagają opisywać stan populacji i planować opiekę zdrowotną. Raporty mogą jednak dotyczyć odmiennych obiektów: liczby zdarzeń raportowanych w określonym okresie, oszacowanej liczby nowych przypadków, wskaźnika przeliczonego na określoną liczebność populacji albo informacji o dostępności danych. Liczby o podobnych nazwach niekoniecznie odnoszą się do tego samego pytania.

Światowa Organizacja Zdrowia w globalnych raportach dotyczących gruźlicy odróżnia liczby formalnie zgłoszonych przypadków od oszacowania zapadalności. Raport ECDC/WHO Europe opublikowany w roku 2026 wykorzystuje dane odnoszące się do roku 2024. Warto zauważyć różnicę między rokiem publikacji i okresem sprawozdawczym. Nie każdy raport obejmuje identyczną liczbę obszarów i identyczne definicje, dlatego ważne jest przeczytanie metadanych. Różnicy między liczbą szacowaną a zgłoszoną nie można traktować jako listy znanych osób. Szacunek nie jest identyczny z pełnym rejestrem pojedynczych zdarzeń.

W warsztacie wykorzystamy wartości obliczane wyłącznie dla katalogu biblioteki. Nie identyfikujemy grupy o większym ryzyku choroby, nie poszukujemy osób ani nie analizujemy biologicznych podstaw zakażenia. Sprawdzamy podstawowe pojęcia: licznik, mianownik, okres, zasięg i typ informacji.

## 2. Rozwiązany przykład: liczba książek a wskaźnik

W bibliotece A w jednym umownym cyklu zarejestrowano 18 zgłoszeń dotyczących osobnych książek w katalogu obejmującym 300 książek. W bibliotece B było 12 zgłoszeń w katalogu obejmującym 100 książek. Wszystkie zgłoszenia odpowiadały tej samej definicji, były unikalne, a zakres katalogu pozostał ustalony.

A ma większą liczbę zgłoszeń: 18 wobec 12. Jeżeli jednak pytamy o udział zgłoszeń na 100 książek, odpowiedzi są inne:

- A: 18/300 × 100 = 6 na 100 książek.
- B: 12/100 × 100 = 12 na 100 książek.

Nie jest to sprzeczność, gdyż licznik i mianownik odpowiadają na różne pytania. Nie należy ogłaszać „dwukrotnie większej liczby zgłoszeń w B”; B ma dwukrotnie większy wskaźnik, ale mniejszą liczbę zgłoszeń. Nie znamy przyczyn tej różnicy. Przyrost wskaźnika nie jest automatycznie dowodem zmiany jakości książek albo efektem działalności redaktorów. Nie możemy też z tych danych przewidzieć stanu pojedynczej książki. Model nie ma zastosowania do rzeczywistych wskaźników zdrowotnych.

W drugiej części przykładu biblioteka A sporządza raport na podstawie 18 zgłoszeń, a niezależne, fikcyjne oszacowanie liczby wszystkich książek wymagających sprawdzenia wynosi 21. Różnica liczb to 3, ale nie znamy identyfikatorów tych trzech książek, ani nawet nie mamy informacji, czy oszacowanie 21 jest dokładne. Jeżeli autor oszacowania podaje umowne granice od 19 do 24, różnica względem 18 może wynieść od jednego do sześciu. Przy tym rachunku zakładamy ten sam okres i tę samą definicję. Granice zadania nie są statystycznym przedziałem ufności.

~~~mermaid
flowchart TD
 A["Ustal definicję i okres raportu"] --> B["Sprawdź zakres katalogu i mianownik"]
 B --> C["Rozróżnij liczby zgłoszone i oszacowane"]
 C --> D["Oblicz odsetek lub różnicę zgodnie z pytaniem"]
 D --> E["Zapisz ograniczenia, nie przypisuj przyczyn"]
~~~

Alternatywa tekstowa: najpierw sprawdzamy definicję, okres i populację katalogu. Następnie odróżniamy dane zgłoszone od oszacowania, obliczamy tylko wartości odpowiadające pytaniu i na końcu opisujemy ograniczenia. Diagram nie dotyczy postępowania diagnostycznego ani czynności medycznych.

## 3. Zadania samodzielne

### A. Liczba i wskaźnik, a nie ranking osób

| Fikcyjna czytelnia | Liczba książek | Liczba odrębnych zgłoszeń |
|---|---:|---:|
| L | 200 | 16 |
| M | 500 | 25 |
| N | 250 | 20 |

Oblicz liczbę zgłoszeń na 100 książek w każdej czytelni. Wskaż najmniejszą i największą wartość wskaźnika oraz czytelnię z największą liczbą zgłoszeń. Jeżeli wskaźniki dwóch czytelni są równe, napisz, czy oznacza to tę samą liczbę zgłoszeń. Wyjaśnij różnicę bez formułowania sądów o ludziach, miejscu zamieszkania czy pochodzeniu.

### B. Oszacowanie i stan zgłoszeń

W umownym zbiorze Q potwierdzono 40 odrębnych zgłoszeń. Inne źródło publikuje syntetyczny szacunek 50 książek podlegających tej samej definicji i temu samemu cyklowi. Przedział modelowy możliwych wartości oszacowania wynosi od 45 do 55. Oblicz różnicę wartości punktowej i zgłoszeń oraz granice różnicy. Czy na tej podstawie można wskazać konkretne brakujące książki? Czy różnica jest bezpośrednio obserwowanym zdarzeniem? Uzasadnij odpowiedź. Nie traktuj oszacowania jako pewnego rejestru.

### C. Rok odniesienia i wersja raportu

Fikcyjny wydawca przygotował trzy opisy. Dokument R1 ukazał się w cyklu 4 i obejmuje sprawozdanie z cyklu 2. Dokument R2 ukazał się w cyklu 5 i stanowi korektę R1 dotyczącą nadal cyklu 2. Dokument R3 opublikowano w cyklu 5, ale obejmuje zdarzenia z cyklu 3. Podaj okres odniesienia każdego dokumentu. Które porównanie może dotyczyć aktualizacji tego samego okresu? Które może dotyczyć zmiany między kolejnymi okresami, pod warunkiem zgodnego zakresu? Nie przypisuj zdarzeń do cyklu wydania tylko dlatego, że jest to najnowsza data.

Dodatkowo R3 obejmuje jedną czytelnię mniej niż R2. Czy można porównać ogólne liczby jako prostą zmianę między cyklami, ignorując różnice zakresu? Wskaż, o jaką informację metodologiczną trzeba zapytać.

### D. Komunikat dla odbiorcy publicznego

Przeczytaj fikcyjny nagłówek: „Biblioteka M ma największy problem, bo liczba wpisów jest najwyższa. Szacunek Q oznacza, że dokładnie dziesięć wskazanych książek nie zostało odnalezionych. Nowe zdarzenia w cyklu 5 rosną, bo opublikowano R2”. Popraw go w pięciu zdaniach, wykorzystując zadania A, B i C. Napisz, że porównanie między okresami wymaga zgodności definicji, mianowników i zakresu, a same dane zbiorcze nie pozwalają przypisać przyczyny. W ostatnim zdaniu podkreśl, że żadne z obliczeń nie jest oszacowaniem ryzyka gruźlicy dla człowieka i nie służy wyciąganiu wniosków o konkretnej osobie.

## 4. Forma oddania

Oddaj tabelę trzech wskaźników A, zakres obliczeń B, trzy okresy odniesienia i opis różnicy zakresu C oraz komunikat D. Przy każdej liczbie podaj jednostkę i wyjaśnij mianownik. Używaj słowa „zgłoszone”, gdy mowa o zgłoszeniach, i „oszacowane”, gdy mowa o szacunku. Nie zastępuj jednego słowa drugim bez explicytnego wyjaśnienia. Maksymalnie 12 pkt według osobnej rubryki. Jeżeli danych brakuje, poprawną odpowiedzią może być „nie wiadomo” z konkretnym uzasadnieniem.

## 5. Źródła i materiały uzupełniające

- WHO, [Global tuberculosis report 2026](https://www.who.int/publications/i/item/9789240126480), angielski: globalny raport i zakres oszacowań.
- WHO, [Case notifications](https://www.who.int/teams/global-programme-on-tuberculosis-and-lung-health/tb-reports/global-tuberculosis-report-2026/tb-diagnosis-and-treatment/2-1-case-notifications), angielski: definicja raportowanych danych, nie instrukcja postępowania medycznego.
- ECDC i WHO Europe, [Tuberculosis surveillance and monitoring in Europe 2026 – 2024 data](https://www.ecdc.europa.eu/en/publications-data/tuberculosis-surveillance-and-monitoring-europe-2026-2024-data), Europa, angielski: rozróżnienie roku wydania i okresu danych.
- Ministerstwo Zdrowia, [Biuletyn Statystyczny 2026](https://ezdrowie.gov.pl/downloadFile/18786), Polska, polski: przykład publicznego dokumentu statystycznego.
- WHO i ECDC, [Webinar World TB Day 2026](https://www.youtube.com/watch?v=DixUKvOh4N4), Europa, angielski: prezentacja ogólnych wniosków raportu. Zweryfikowano opis i dostępność strony, bez odtwarzania lub kopiowania materiału.

Źródła sprawdzono 25 grudnia 2026 r. Wideo jest odsyłaczem edukacyjnym, nie instrukcją ani samodzielnym dowodem klinicznym. Nie potwierdzono licencji reprodukowania nagrania. Nie dodano przypadkowych odnośników z innych regionów. Żadne liczby ćwiczenia nie pochodzą z rzeczywistych danych epidemiologicznych.
