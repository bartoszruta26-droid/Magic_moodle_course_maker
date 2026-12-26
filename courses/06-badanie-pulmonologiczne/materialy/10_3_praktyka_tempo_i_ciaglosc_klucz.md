# 10.3 | Klucz formujący — tempo i ciągłość

Porównaj rozwiązania z [warsztatem](10_3_praktyka_tempo_i_ciaglosc.md). Wszystkie wyniki są wartościami czysto matematycznymi w papierowym modelu żetonów. Nie są normami ani celami wysiłku. W zadaniach z wyborami hipotetycznymi można zaproponować inne wartości zgodne z definicją gry.

## A. Kolejność przy wspólnej sumie

| Krok | Tempo P | Suma P | Tempo Q | Suma Q |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 3 | 3 |
| 2 | 1 | 2 | 3 | 6 |
| 3 | 3 | 5 | 2 | 8 |
| 4 | 3 | 8 | 2 | 10 |
| 5 | 0 | 8 | 1 | 11 |
| 6 | 0 | 8 | 1 | 12 |
| 7 | 2 | 10 | 0 | 12 |
| 8 | 2 | 12 | 0 | 12 |

**A1–A2.** P składa się z wyników cząstkowych 2,6,0,4; Q z 6,4,2,0. Suma obu wynosi 12. Średnia całkowita to 12/8 = 1,5. Wspólny wynik wynika z identycznego zbioru iloczynów tempa i długości. Dodawanie tych liczb jest przemienne, a więc ich zamiana miejsc nie zmieni sumy końcowej. Nie zachowuje jednak narastającego wyniku w każdym kolejnym kroku; tabela pokazuje różnice niemal na całej osi.

**A3.** Długość dodatnich odcinków wynosi 6 kroków, a średnia tylko w nich to 12/6=2. W obu zapisach licznik średniej całkowitej i dodatniej jest taki sam, ale mianowniki są różne: osiem całego okna lub sześć jawnie dodatnich. Obliczenie 12/6 daje właściwą odpowiedź wyłącznie na drugie pytanie. Jeśli w swoim rozwiązaniu nazwałeś ją po prostu „średnią”, dopisz zakres.

**A4.** P: kroki 1–4 tworzą jeden dodatni fragment długości 4; kroki 7–8 drugi długości 2. Najdłuższy ma długość 4. Q: kroki 1–6 tworzą jeden fragment długości 6, mimo że tempo zmienia się z 3 na 2 i następnie 1. Kroki 7–8 są zerowe. Najdłuższa ciągłość wynosi 6. W definicji zadania zmiana dodatniego tempa nie jest przerwą. Gdyby zdefiniowano ciągłość *stałego* tempa, otrzymalibyśmy inną charakterystykę — stąd znaczenie jawnej definicji.

**A5.** P uzyskuje pierwszą sumę nie mniejszą niż 7 w kroku 4; skończony krok 3 ma jeszcze 5, krok 4 już 8. Q uzyskuje ją w kroku 3; krok 2 ma 6, krok 3 ma 8. W żadnym z tych zapisów nie musi wystąpić suma dokładnie 7. Pytanie mówi o pierwszym osiągnięciu lub przekroczeniu umownego celu, nie osiągnięciu dokładnie określonej liczby.

**A6.** Przykładowa notatka: „P i Q kończą z 12 żetonami na osiem kroków. Najdłuższe dodatnie fragmenty mają odpowiednio cztery i sześć kroków. W P cel 7 osiągnięto w kroku 4, w Q w kroku 3”. Notatka nie zawiera oceny wartości obu przebiegów. Gdyby odbiorca pytał wyłącznie o sumę, oba zapisy odpowiadają tak samo; pytanie o wcześniejszy wynik daje odmienną odpowiedź.

## B. Czasy zmieniają średnią ważoną

| Odcinek | R: długość × tempo | S: długość × tempo |
|---|---:|---:|
| A | 5 | 1 |
| B | 6 | 6 |
| C | 5 | 25 |
| Suma | 16 | 32 |

**B1.** Zwykła średnia etykiet to (1+3+5)/3=3. W obu zapisach jest identyczna, ponieważ są trzy takie same etykiety, każda liczona raz. Nie uwzględnia jednak długości poszczególnych odcinków. To średnia etykiet, a nie średnie tempo w czasie.

**B2–B3.** W R czas wynosi 5+2+1=8, suma 16, średnia ważona 2. W S czas wynosi 1+2+5=8, suma 32, średnia ważona 4. Właściwe wagi w R to 5/8,2/8,1/8; w S 1/8,2/8,5/8. R ma przewagę czasu z niższą etykietą, S z wyższą. Zwykła średnia 3 nadaje każdej etykiecie tę samą wagę 1/3, a zatem nie jest średnią na pełnej osi w żadnym z przypadków. Nie można poprawić tego przez zwiększenie liczby cyfr dziesiętnych.

**B4.** Prostokąt A w R ma szerokość 5 i wysokość 1 — takie samo pole 5 jak C o szerokości 1 i wysokości 5. Mają różne kształty i oznaczają inne odcinki. W S prostokąt C ma pole 25. Suma pól jest większa w S, mimo że oba rysunki zawierają po trzy prostokąty. Oba zapisy mają jeden ciągły dodatni fragment długości osiem; żaden odcinek nie jest zerowy.

**B5.** Pierwotny R: po pięciu krokach A jest 5, w kroku 6 po pierwszym kroku B jest 8, w kroku 7 jest 11. Cel 9 zostaje osiągnięty w kroku 7. Po zmianie kolejności C,B,A pierwszy krok C daje 5, drugi krok — pierwszy B — daje 8, trzeci krok daje 11. Cel 9 jest osiągnięty w kroku 3. Suma pozostaje 16, ponieważ żaden odcinek nie został zmieniony, dodany ani usunięty. W tym modelu liczymy żetony w całkowitych krokach.

**B6.** Z etykiet 1,3,5 można obliczyć zwykłą średnią 3 albo największą etykietę 5. Nie znamy średniej ważonej po czasie ani całkowitej liczby żetonów, ponieważ nie ma długości. Jeżeli dodatkowo nie określono kolejności, nie znamy również momentu osiągnięcia celu. Odpowiedź powinna wymienić brakujące metadane. Nie wolno przypisać każdej etykiecie fikcyjnej długości 1, a następnie przedstawiać wyniku jako obserwacji.

## C. Przedział możliwości to wynik warunkowy

| Wielkość | Minimalny wariant B: 0,0,0 | Maksymalny wariant B: 3,3,3 |
|---|---:|---:|
| Suma | 7 | 16 |
| Średnia całkowita | 7/8 | 2 |
| Czas dodatni | 3 | 6 |
| Najdłuższy fragment | 2 | 5 |

**C1–C2.** Okno ma 2+3+2+1=8 kroków. Znana suma A,C,D to 4+0+3=7. Brak B obejmuje trzy kroki. Zgodnie z fikcyjną regułą każdy brakujący krok może mieć od 0 do 3. B może dać najmniej 0, najwięcej 9, a suma mieści się w przedziale od 7 do 16. Dzieląc oba końce przez 8, dostajemy średnią całkowitą od 0,875 do 2. To granice danych w modelu, nie probabilistyczny przedział ufności ani ocena rzeczywistego stanu. Jeżeli zmieni się górna dopuszczalna etykieta gry, zmieni się także górna granica sumy.

**C3.** Minimalny jawny czas dodatni obejmuje A o długości 2 oraz D o długości 1. Jeśli B w całości jest zerowy, łączny czas dodatni to 3, najdłuższy fragment to A długości 2. Jeśli B ma wszędzie dodatnie liczby, A oraz B sąsiadują i tworzą fragment długości 5. C jest jawnie zerowe, więc rozdziela D od A/B. Maksymalny czas dodatni wynosi 6. Warianty minimalny i maksymalny spełniają regułę, więc obie granice są osiągalne. Nie można jednak z danych wybrać konkretnego wariantu.

**C4.** Jeżeli B ma trzy zera, po A jest 4, do końca C pozostaje 4, dopiero D dodaje 3 do sumy 7. Przed końcem C nie osiągnięto 6. Jeśli pierwszy krok B ma 2, w kroku 3 osiągamy sumę 6. Obie taśmy zgadzają się z A,C,D i regułą gry. Dlatego nie możemy odpowiedzieć na pytanie o moment celu przed końcem C na podstawie znanych danych. Jednocześnie wiemy, że najpóźniej na końcu D cel jest osiągnięty przy każdym dopuszczalnym wariancie. Oddziel te dwa pytania: czy kiedykolwiek do końca oraz czy przed określoną częścią.

**C5.** Gdy przyjmiemy B=1 w każdym z trzech kroków, B dostarcza 3 żetony, całkowity wynik 10. Leży w przedziale 7–16. To nie jest dowód, że prawdziwy brakujący odcinek miał tempo 1. Przyjęta reguła wypełnienia jest dodatkowym założeniem. Można obliczyć sumę dla modelu, ale trzeba zachować obok oryginalny stan braków.

**C6.** „Zapis obejmuje osiem kroków, z których pięć ma znane tempo. Znana suma wynosi 7, a zgodnie z ograniczeniem tempa gry do wartości 0–3 całkowita suma może wynosić 7–16. Długość maksymalnego dodatniego fragmentu może wynosić od 2 do 5. Nie wiemy, jaki przebieg miał odcinek B”. To treściwy opis niepełności; nie używa słów, które sugerowałyby kliniczną interpretację liczb.

## D. Fragment a pełne okno

| Zapis | Suma | Średnia całkowita | Czas dodatni | Najdłuższy fragment |
|---|---:|---:|---:|---:|
| T | 18 | 1,8 | 7 | 4 |
| U | 12 | 3 | 4 | 4 |
| W | 20 | 2 | 10 | 10 |

**D1–D2.** W T pierwsze trzy kroki dają 6, dwa jawnie zerowe nie dodają niczego, kroki 6–9 dają 12, ostatni krok daje 0. T obejmuje 10 kroków. Najdłuższy dodatni fragment obejmuje kroki 6–9, cztery kroki. U opisuje tylko ten fragment i daje średnią 12/4=3, a nie 18/10=1,8. Ta różnica nie wymaga zmiany wartości źródła, ponieważ wynika z innego zakresu. Porównanie całego okna z jego podzbiorem bez jawnej informacji o zakresie może błędnie sugerować, że istnieją dwa niezależne przebiegi.

**D3.** U zawiera 12/18 = 2/3 sumy T oraz 4/10 = 2/5 czasu. Odcinek U ma tempo wyższe od średniej całkowitej T, więc jego udział w liczbie żetonów przewyższa udział w czasie. Oba udziały mają sens, ale różnią się mianownikiem. Nie można go zamienić bez zmiany pytania.

**D4.** Korespondencja numerów V→T: 1→6, 2→7, 3→8, 4→9. Identyfikatory lokalne odnoszą się do już istniejących kroków T. Dokument V może mieć nową nazwę i nową numerację, ale nie dokumentuje czterech dodatkowych kroków źródła. Gdy liczymy dokumenty, U i V mogą być dwoma elementami archiwum; gdy liczymy pochodzenie zdarzeń, to ta sama czwórka.

**D5.** W ma 10·2=20 żetonów i średnią 2; przez całe okno występuje dodatnie tempo, więc oba czasy wynoszą 10. Cel 12 zostaje osiągnięty po 6 krokach. W T suma po trzech krokach wynosi 6; po pięciu nadal 6; krok 6 daje 9, krok 7 daje 12. T osiąga cel w kroku 7. Zależnie od pytania można porównać dokładne charakterystyki, lecz nie należy tworzyć globalnej oceny przy braku zdefiniowanej funkcji celu. W każdym innym papierowym modelu łatwo znaleźć przeciwny przykład, gdy zwiększymy tempo na krótszym fragmencie.

**D6.** Przykładowa adnotacja: „U jest pochodną T i obejmuje jego kroki 6–9. Średnia dla U wynosi 3 żetony na krok, dla całej taśmy T 1,8. Różnica dotyczy zakresu, nie odrębnego źródła. V używa lokalnej numeracji tych samych czterech kroków”. Taki zapis jest zrozumiały bez rysunku i niezależnie od kolorów.

## 🧭 Samoocena bez punktów

| Umiejętność | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Suma i średnia | Zachowuję długości jako wagi | Mylę średnie | B1–B4 |
| Ciągłość | Rozróżniam sumę długości, najdłuższy fragment i cel | Liczę wyłącznie końcowy wynik | A3–A5 |
| Braki | Konstruuję dwa zgodne warianty | Wstawiam zero | C1–C5 |
| Zakres i źródło | Odróżniam okno od dokumentu i kopii | Nie podpisuję osi | D1–D6 |

Nie sumuj kategorii samooceny ani nie używaj ich jako oceny egzaminacyjnej. Powtórz stację, w której mylisz dwie wielkości. Narysuj nową wymyśloną taśmę, zachowaj jej oryginał, zmień kolejność odcinków i spróbuj przed obliczeniami przewidzieć, które cechy pozostaną niezmienione. 
