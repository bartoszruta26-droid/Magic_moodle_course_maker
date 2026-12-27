# 4.1 — Klucz i informacja zwrotna: dwa poziomy rozrzutu

📝 Zestaw do nauki samodzielnej, nieoceniany. Liczby są wyłącznie fikcyjnymi zapisami na papierowych metkach, a suma kwadratów jest ich własnością arytmetyczną. Nie interpretujemy jej jako wyniku badania lub jakości procedury medycznej. W odpowiedziach zachowaj oznaczenie, względem której średniej policzono odchylenia. Dopuszczalne są inne sposoby rachunku, jeśli odtwarzają ten sam podział oraz jego liczebności. 

## Stacja 1. Rozkład na dwa składniki

| Grupa | n | m_i | odchylenia od m_i | kwadraty i suma |
|---|---:|---:|---|---|
| K | 3 | 5 | −2,0,+2 | 4+0+4=8 |
| L | 3 | 9 | −2,0,+2 | 4+0+4=8 |

1. m_K=(3+5+7)/3=5, m_L=(7+9+11)/3=9. m=(3+5+7+7+9+11)/6=42/6=7. Możemy również policzyć (3·5+3·9)/6=7. W tym przypadku zwykła średnia obu środków też daje 7, ponieważ grupy są tak samo liczne. Nie należy jednak stosować tego skrótu bez sprawdzenia liczebności.
2. W=8+8=16. W każdym pudełku odchylenia liczone są od jego własnej średniej. Oba zestawy mają taki sam rozrzut wewnętrzny, mimo że średnie mają różne wartości. Nie wynika z tego, czy wartości pochodzą z identycznego procesu; to jedynie rachunek dla dwóch opisanych grup papierowych.
3. B=3·(5−7)²+3·(9−7)²=12+12=24. T: kwadraty odchyleń od wspólnej średniej 7 wynoszą kolejno 16,4,0,0,4,16, suma 40. Uczestnik może wykonać kontrolę alternatywną, ale warto zachować niezależny sposób obliczenia T, zamiast uznawać tożsamość bez sprawdzenia.
4. 16+24=40. Różnice względem własnego środka tworzą W, różnice dwóch środków względem wspólnej średniej reprezentowane przez liczebności tworzą B. Żadna grupa nie została oznaczona jako odniesienie zewnętrzne, więc nie możemy ustalić, która średnia jest dokładniejsza względem nieznanej wartości referencyjnej.

Jeżeli w odpowiedzi W=40, najprawdopodobniej odjęto wspólną średnią od każdej liczby i obliczono T zamiast W. Jeżeli B=8, pominięto liczebności. Sprawdź najpierw znaczenie każdej kolumny. Kwadrat odchylenia pojedynczego elementu jest czymś innym niż suma kwadratów wszystkich elementów.

## Stacja 2. Zmiana grupowania

W obu podziałach mamy te same cztery wartości: 4,4,8,8. Średnia wspólna m=6, T=4+4+4+4=16. 

| Podział | Grupa 1: średnia | Grupa 2: średnia | W | B | T |
|---|---:|---:|---:|---:|---:|
| P | 4 | 8 | 0 | 16 | 16 |
| Q | 6 | 6 | 16 | 0 | 16 |

1. T opisuje rozrzut czterech wartości od wspólnego środka, dlatego sam podział nie zmienia T ani m, jeżeli każda metka pozostaje w tabeli dokładnie raz. Zastąpienie lub usunięcie metki stanowiłoby inną zmianę danych.
2. W P każda grupa składa się z dwóch jednakowych wartości. Wewnątrz A oraz B każde odchylenie jest zerowe, więc W=0. Średnie grup różnią się od m o −2 oraz +2. B=2·4+2·4=16. Mimo braku rozrzutu wewnątrz żadnego pudełka pozostaje wyraźna różnica środków.
3. W Q każda grupa zawiera 4 i 8, ma więc średnią 6. Wewnątrz każdej grupy odchylenia −2 i +2 dają 4+4=8; suma obu składników to 16. Zarazem m_C=m_D=m, więc B=0. Brak różnicy środków nie oznacza braku różnic pomiędzy wartościami pojedynczych metek.
4. Notatka: „To samo źródło liczb, T=16. Podział P przenosi cały opisany rozrzut do B, podział Q do W. Zmiana nie jest wynikiem nowego pomiaru lub zmiany liczby, lecz sposobu przypisania metek do grup. Wybór podziału sam nie wyjaśnia przyczyn pochodzenia liczb”. Bez jawnego znaczenia grup nie można powiedzieć, że podział P ujawnia konkretną przyczynę, a Q ją ukrywa. Wymagałoby to osobnych danych, których tu nie ma.

Uczestnik może zaproponować inny podział tych samych czterech metek, ale nie może go traktować jako poprawę dokładności opisu wobec nieznanego odniesienia. Zasadą jest opis, nie manipulacja klasyfikacją w celu uzyskania pożądanej liczby.

## Stacja 3. Liczebności i średnia wspólna

1. G ma m_G=3, H ma m_H=9. Zwykła średnia dwóch środków to (3+9)/2=6. Wspólna średnia wszystkich metek wynosi (2+4+6+8+10+12)/6=42/6=7. To samo można uzyskać przez (2·3+4·9)/6. Użycie 6 przypisuje obu grupom identyczną wagę, podczas gdy H reprezentuje cztery metki, G dwie. W zadaniu każda metka jest jednakowo ważna, więc poprawna jest średnia 7.

| Grupa | n | m_i | W składnik | B składnik |
|---|---:|---:|---:|---:|
| G | 2 | 3 | 1+1=2 | 2·16=32 |
| H | 4 | 9 | 9+1+1+9=20 | 4·4=16 |

2. Odchylenia G od m_G wynoszą −1,+1. Odchylenia H od m_H to −3,−1,+1,+3. W=2+20=22. Wartość większa w H może wynikać z różnych wielkości odchyleń i liczby zapisów; w tych obliczeniach nie przeliczamy jej na oszacowanie wariancji ani nie stawiamy hipotezy o przyczynie różnic.
3. B=32+16=48. T względem m=7: kwadraty 25,9,1,1,9,25 daje 70. Sprawdzenie: 22+48=70.
4. Bez mnożenia przez liczebności uzyskalibyśmy (3−7)²+(9−7)²=16+4=20. Liczba 20 nie jest właściwą B dla pełnych sześciu metek, a 22+20=42, co nie odpowiada T=70. Każda średnia grupowa reprezentuje kilka elementów, dlatego jej kwadrat odchylenia od wspólnej średniej musi wystąpić tyle razy, ile metek opisuje.

Jeżeli uczestnik poprawnie policzył wszystkie kwadraty, lecz użył m=6, jego rachunek jest spójny z innym odniesieniem niż zadane. Warto przećwiczyć odróżnienie średniej z dwóch średnich, która jest osobnym podsumowaniem grup, od średniej wszystkich sześciu liczb. W naszym przypadku tylko ta druga jest warunkiem rozkładu T względem wspólnego środka.

## Stacja 4. Rozrzut a odniesienie zewnętrzne

| Zestaw | m_A | m_B | m | W | B | T |
|---|---:|---:|---:|---:|---:|---:|
| J | 9 | 11 | 10 | 4 | 4 | 8 |
| K | 12 | 14 | 13 | 4 | 4 | 8 |

1. Dla J odchylenia od średnich grup to −1,+1,−1,+1, więc W=4. Średnie mają odchylenie od m równe −1,+1, każda reprezentuje dwie metki, stąd B=4. Całkowite odchylenia to −2,0,0,+2, których kwadraty dają T=8. W drugim zestawie K wszystkie trzy średnie rosną o 3. Odchylenia względne pozostają identyczne, zatem W,B,T się nie zmieniają.
2. Odchylenie m od R=10 wynosi dla J zero, a dla K trzy. Średnie poszczególnych grup J to R−1 i R+1, w K to R+2 i R+4. Te położenia dotyczą zadanego zewnętrznego odniesienia, nie rozrzutu względem własnych środków. Możemy odtworzyć pełną informację o takim odchyleniu, bo w zadaniu R jest jawnie określone.
3. Suma kwadratów od R dla J wynosi (8−10)²+(10−10)²+(10−10)²+(12−10)²=8. Dla K wynosi (11−10)²+(13−10)²+(13−10)²+(15−10)²=1+9+9+25=44. Liczba dla J jest taka sama jak T, ponieważ R=m. Dla K jest większa o 36, ponieważ dochodzi położenie wspólnej średniej względem R. Nie nazywamy tego nowego wyniku W ani B. Można zweryfikować 44=8+4·(13−10)², przy czym cztery oznacza liczebność metek.
4. Poprawiona teza: „Jednakowe W,B,T oznaczają zgodny opis rozrzutu wokół odpowiednich środków w tych dwóch zestawach. Nie gwarantują równej zgodności z R, bo położenie środków może być inne. W K m=13 i rozrzut względem R wynosi 44, w J m=10 i wynosi 8”. Nie przypisujemy temu znaczenia zdrowotnego.

## Stacja 5. Własny model i kontrola

Jeden możliwy przykład: X=(4,4,4), Y=(5,7,9). Średnie wynoszą 4 i 7, m=5,5.

1. Wewnątrz X wszystkie odchylenia wynoszą zero; w Y to −2,0,+2. W=0+4+0+4=8.
2. B=3·(4−5,5)²+3·(7−5,5)²=6,75+6,75=13,5. T liczone niezależnie: trzy razy 2,25 dla X, oraz 0,25+2,25+12,25 dla Y, razem 21,5. Sprawdzenie 8+13,5=21,5. Grupa X ma W składnik 0, bo jej trzy liczby są identyczne, ale jej średnia nie jest równa wspólnej; dlatego jej składnik B jest dodatni.
3. Przykładowe przesunięcie o 2: X'=(6,6,6), Y'=(7,9,11). Średnie zwiększają się o 2 do 6, 9 oraz wspólnej 7,5. Wszystkie odejmowania wartości i średnich zachowują poprzednie różnice. W,B,T pozostają takie same. Inne wspólne przesunięcie jest poprawne, jeżeli spełnia warunek nieujemności i uczestnik wykazuje niezmienność rozrzutu względem własnych środków.
4. Opis: „W obrębie fikcyjnego podziału W=8, B=13,5, T=21,5. Przesunięcie wszystkich wartości nie zmienia tych trzech sum. Do porównania zgodności z zewnętrznym odniesieniem potrzebna byłaby jego jawna wartość i wiedza o znaczeniu jednostki. Nie wyjaśniamy przyczyn różnic i nie stosujemy modelu do pomiarów człowieka”. Inne skonstruowane wartości są równoważne, jeśli spełniają warunki zadania.

## ✅ Samoocena formująca

Przy każdej stacji oznacz „umiem” albo „wracam” dla czterech czynności: właściwy środek, poprawne kwadraty, właściwa liczebność oraz uzasadniony zakres wniosku. Rubryka nie jest egzaminem, progiem klinicznym lub oceną kompetencji zawodowych. Gdy mylisz środki, wpisz przy każdym odchyleniu symbol m_i albo m. Gdy brakuje zgodności W+B=T, sprawdź, czy każdą metkę policzono dokładnie raz. Gdy interpretujesz W jako zgodność z zewnętrznym odniesieniem, wróć do stacji 4. Na koniec stwórz własne dwie inne grupy o jednakowym środku, lecz różnym rozrzucie, i sprawdź oba składniki. Źródła: [NIST, One-way ANOVA overview](https://itl.nist.gov/div898/handbook/prc/section4/prc431.htm), [Measurement Process Characterization](https://itl.nist.gov/div898/handbook/mpc/section4/mpc41.htm). Opisy multimediów są w [karcie uczestnika](4_1_praktyka_dwa_poziomy_rozrzutu.md).
