# 4.1 — Praktyka formująca: rozrzut wewnątrz serii i pomiędzy seriami

> 🧩 Samodzielna aktywność nieoceniana. W ramach tematu 4.1, obejmującego powtarzalność i kontrolę jakości, uczymy wyłącznie statystycznego opisu fikcyjnych papierowych zbiorów liczb. Wszystkie wartości są umownymi punktami metek na wystawie kartonowych makiet, nie wynikami pomiaru czynności płuc, urządzenia, badania osoby ani jakiegokolwiek testu klinicznego. Nie wykonujemy badań, nie ustalamy progów, kryteriów jakości klinicznej, parametrów aparatury lub zaleceń. 

## 🎯 Cel

Uczestnik potrafi rozłożyć całkowitą sumę kwadratów odchyleń od wspólnej średniej na część wewnątrz grup i część pomiędzy grupami. Rozumie różnicę między bliskimi wartościami w ramach pojedynczej serii a zgodnością średnich wielu serii. Rozpoznaje efekt zmiany grupowania tych samych liczb oraz efekt wspólnego przesunięcia wszystkich wartości. Umie właściwie uwzględnić nierówną liczebność grup i wskazać, czego arytmetyczny rozkład rozrzutu nie rozstrzyga o źródłach danych.

Przygotuj kartkę i tabelę czterech kolumn: identyfikator grupy, wartość, odchylenie od średniej grupy, kwadrat odchylenia. Dodatkowo zapisz każdą średnią grupową i liczebność. Nie korzystamy ze statystycznych testów istotności, modelu losowych komponentów wariancji ani norm. Jedynie opisujemy już podane, jawnie fikcyjne liczby. 

## 📐 Dwa poziomy zróżnicowania

Załóżmy, że pracownia plakatów archiwizuje metki w odrębnych pudełkach A, B. W każdym pudełku znajdują się wpisy liczbowe. Czasem wszystkie wpisy w A są prawie takie same, a wszystkie w B także są zbliżone do siebie, jednak obie grupy wyglądają zupełnie inaczej. Czasem obie grupy mają taką samą średnią, ale szeroki rozrzut wewnętrzny. Sama średnia wszystkich wpisów nie wyjaśnia tej sytuacji. Sama ogólna suma kwadratów także nie wskazuje, w jakim stopniu liczby różnią się wewnątrz grup, a w jakim pomiędzy ich średnimi.

Niech x_ij oznacza wartość j-tej metki w grupie i, n_i liczbę metek grupy i, m_i jej średnią, m wspólną średnią wszystkich metek. Definiujemy:

- **W** (wewnątrz): sumę kwadratów x_ij−m_i dla wszystkich metek. Porównujemy każdą liczbę ze średnią własnej grupy.
- **B** (pomiędzy): sumę n_i·(m_i−m)² dla wszystkich grup. Porównujemy każdą średnią grupową ze wspólną średnią i uwzględniamy, ile metek ta średnia reprezentuje.
- **T** (całkowita): sumę kwadratów x_ij−m dla wszystkich metek.

W rozkładzie opisowym zachodzi T=W+B. Zależność można wyprowadzić przez zapis x_ij−m=(x_ij−m_i)+(m_i−m) oraz rozwinięcie kwadratu. Wyrazy mieszane znikają po zsumowaniu w grupie, bo suma odchyleń od własnej średniej grupy wynosi zero. To algebraiczna tożsamość dla kompletnego zestawu obserwowanych wartości i określonego podziału, nie stwierdzenie o przyczynach zróżnicowania. W szczególności nie traktujemy W i B jako dwóch gotowych, probabilistycznych oszacowań wariancji komponentów pomiaru. Nie dzielimy tu sum przez stopnie swobody, nie wyznaczamy wartości F lub poziomu istotności. 

Średnia wspólna m także wymaga uwzględnienia liczebności. Jeżeli grupa A ma dwie metki, a B cztery, zwykła średnia obu średnich grupowych daje im jednakową wagę, choć druga reprezentuje dwa razy więcej wpisów. Wspólna średnia wszystkich metek to suma wszystkich wartości podzielona przez ich liczbę. Aby otrzymać ją z tabeli średnich, mnożymy m_i przez n_i i dzielimy sumę takich iloczynów przez łączną liczebność.

Zwróć uwagę na jednostkę: W, B, T mają wymiar kwadratu umownego punktu. Nie są średnimi, procentami ani odchyleniami standardowymi. Można je porównywać w obrębie tego samego zestawu i podziału. Wartości liczbowe W i B zależą również od liczby wpisów oraz sposobu grupowania. W praktyce nie będziemy używać żadnego stosunku tych liczb jako automatycznego progu wiarygodności albo oceny osoby.

| Pytanie | Potrzebny zapis | Granica wniosku |
|---|---|---|
| Czy wpisy różnią się we własnej grupie? | W | nie wyjaśnia, dlaczego wystąpiła różnica |
| Czy środki grup są rozdzielone? | B | nie mówi, która grupa jest poprawna |
| Jaki jest rozrzut względem wspólnej średniej? | T | nie pokazuje sam sposobu podziału |
| Czy wszystkie średnie są zgodne z wartością odniesienia? | jawnie określona wartość odniesienia | nie wynika z samych W,B,T |
| Czy można wnioskować o przyszłych wpisach? | potrzebny osobny model i dane | te ćwiczenia tego nie uzasadniają |

## 🗺️ Infografika

![Metki A: 2 i 4, B: 6 i 8, średnie odpowiednio 3 i 7, wspólna 5; W=4, B=16, T=20.](4_1_praktyka_dwa_poziomy_rozrzutu.svg)

```mermaid
flowchart TD
 A["📄 Dwie grupy papierowych metek"] --> B["Średnie grup: 3 i 7"]
 A --> C["Wspólna średnia: 5"]
 B --> D["W: odchylenia od własnej średniej"]
 B --> E["B: odchylenia średnich grup"]
 C --> E
 C --> F["T: odchylenia od 5"]
 D --> G["Sprawdź W+B=T"]
 E --> G
 F --> G
```

Alternatywa: oblicz dwie średnie grupowe oraz wspólną. Z każdej metki odejmij odpowiednią średnią grupy, podnieś różnice do kwadratu i zsumuj. Następnie dla każdej średniej grupowej odejmij wspólną średnią, podnieś do kwadratu, pomnóż przez liczebność grupy. Sprawdź, czy obie sumy razem dają sumę kwadratów wszystkich odchyleń od wspólnej średniej.

## ✍️ Przykład rozwiązany krok po kroku

Pudełko A zawiera metki o wartościach 2 i 4, pudełko B zawiera 6 i 8.

| Grupa | n | m_i | odchylenia od m_i | kwadraty |
|---|---:|---:|---|---|
| A | 2 | 3 | −1,+1 | 1,1 |
| B | 2 | 7 | −1,+1 | 1,1 |

1. Średnia wspólna m=(2+4+6+8)/4=5, średnie grup 3 i 7. 
2. W=1+1+1+1=4. Oba pudełka mają identyczne rozproszenie względem własnego środka.
3. B=2·(3−5)²+2·(7−5)²=8+8=16. Wartości m_i różnią się od wspólnej średniej o dwa punkty, lecz każda reprezentuje dwie metki.
4. T=(2−5)²+(4−5)²+(6−5)²+(8−5)²=9+1+1+9=20. Zgadza się 4+16=20.
5. Wpis do fikcyjnego protokołu: „Dla podziału na grupy A i B suma kwadratów wewnątrz grup wynosi 4, pomiędzy nimi 16. Całkowity rozrzut względem wspólnej średniej wynosi 20. Nie ma podanej wartości odniesienia ani wyjaśnienia przyczyn podziału”. Nie twierdzimy, że któraś grupa jest „prawidłowa” ani że rozbieżność wskazuje na stan człowieka.

## 🛠️ Stacja 1. Rozłóż całkowity rozrzut

Pudełko K zawiera wartości 3,5,7, pudełko L wartości 7,9,11. Wszystkie są punktami metek papierowych, a grupy są odrębne.

1. Oblicz średnie obu grup oraz wspólną średnią wszystkich sześciu metek. Zapisz sposób liczenia, nie tylko wynik.
2. Dla każdej grupy zapisz odchylenia od własnej średniej, następnie kwadraty i ich sumę. Oblicz W łącznie.
3. Oblicz składniki B dla obu grup, wykorzystując liczebności. Następnie oblicz T niezależnie z sześciu wartości.
4. Sprawdź tożsamość W+B=T. Napisz dwa zdania o tym, czym różnią się rozrzut wokół dwóch środków od rozrzutu między ich położeniami. Nie wskazuj bez podstawy, że którakolwiek grupa stanowi prawidłowe odniesienie.

## 🧮 Stacja 2. Te same liczby, inny układ grup

Archiwum zawiera cztery papierowe metki 4,4,8,8. Redaktor może rozdzielić je na dwie grupy na dwa sposoby. Podział P: A=(4,4), B=(8,8). Podział Q: C=(4,8), D=(4,8). Metki mają identyczne liczby w obu wersjach; zmieniono wyłącznie podział.

1. Oblicz m i T dla czterech wartości niezależnie od podziału. Sprawdź, czy zmiana przypisania metek wpływa na obie wielkości.
2. Dla P wypisz średnie grup, W oraz B. Uzasadnij, dlaczego W może wynosić zero pomimo rozrzutu całkowitego.
3. Dla Q powtórz rachunek. Wyjaśnij, dlaczego B może być zerowe przy tym samym T co poprzednio.
4. Przygotuj zdanie do protokołu o tym, jak grupa zdefiniowana w opisie zmienia dekompozycję. Wskaż, czy wybór podziału P albo Q wyznacza prawdziwą przyczynę pochodzenia liczb.

## 🧭 Stacja 3. Nierówna liczebność

Grupa G zawiera 2,4, grupa H zawiera 6,8,10,12. Wszystkie metki mają taką samą wagę w obliczeniu wspólnej średniej.

1. Oblicz średnie grupowe i ich zwykłą średnią. Następnie oblicz właściwą średnią wszystkich sześciu metek i wyjaśnij, skąd różnica.
2. Oblicz W dla obu grup oraz łączną wartość. Podkreśl, że kwadraty są liczone od własnego środka grupy, nie środka wspólnego.
3. Oblicz B z poprawnymi liczebnościami grup i T z pełnej listy. Zweryfikuj tożsamość.
4. Pokaż, jaki błąd powstaje w B, jeśli pominiemy mnożenie przez liczebności, zachowując poprawne m. Nazwij, dlaczego taki wynik nie jest właściwym składnikiem T.

## 🔄 Stacja 4. Przesunięcie wspólnego odniesienia

Pierwszy zestaw J ma A=(8,10) oraz B=(10,12). Drugi zestaw K zawiera wartości pierwszego zwiększone o trzy: A=(11,13), B=(13,15). W archiwum obu zestawów umowna wartość odniesienia R pozostaje 10. Żadna z tych liczb nie ma znaczenia klinicznego.

1. Oblicz m, W, B, T dla obu zestawów. Wyjaśnij, która wielkość zmieniła się pod wpływem wspólnego przesunięcia.
2. Wypisz średnie grup i odchylenia wspólnych średnich obu zestawów od R. Porównaj je z rozrzutem obliczonym w punkcie pierwszym.
3. Oblicz sumę kwadratów odchyleń od R (nie od średniej) dla J i K. Ustal, czy są takie same jak T. Wyjaśnij różnicę ich znaczenia.
4. Napisz krótkie sprostowanie tezy „Jeżeli W, B i T są identyczne, oba zestawy muszą równie dobrze odpowiadać wartości odniesienia”. Nie wyciągaj wniosków o rzetelności procedury ani właściwości człowieka.

## 🧾 Stacja 5. Własny kontrprzykład

Zbuduj dwie grupy po trzy wartości całkowite od 0 do 12. Jedna grupa ma zawierać trzy identyczne wartości, druga trzy nieidentyczne. Ustal obie średnie tak, aby różniły się o co najmniej jeden punkt (jest to warunek konstrukcyjny, nie kryterium kliniczne).

1. Wpisz wartości obu grup i ich średnie; oblicz m oraz odchylenia od własnych środków.
2. Oblicz W, B i T i przeprowadź niezależną kontrolę. Nazwij, dlaczego pierwsza grupa daje zerowy składnik W, choć może dawać niezerowy składnik B.
3. Dodaj do wszystkich liczb jedną i tę samą stałą, tak aby pozostały nieujemne. Oblicz nową m i sprawdź, czy W,B,T zmieniają się. Uzasadnij bez konieczności przeliczania każdego kwadratu.
4. Zapisz osobno podsumowanie liczb, sposobu grupowania oraz granic modelu. Co należałoby jeszcze wiedzieć, by odróżnić rozrzut zapisów od ich zgodności z jakąś zadaną wartością odniesienia? Nie podawaj interpretacji medycznych.

## 🎮 H5P i źródła

[Interaktywna pracownia dwóch poziomów rozrzutu](../h5p/4_1_praktyka_dwa_poziomy_rozrzutu.h5p) zawiera mapę czterech punktów odkrywania, cztery fazy, oryginalny GIF bez dźwięku i trzy pytania z feedbackiem. Alternatywa statyczna: w przykładzie A=(2,4), B=(6,8), m=5, W=4, B=16, T=20. Pakiet sprawdzono statycznie, nie zaimportowano go ani nie sprawdzono renderu w Moodle.

- [NIST/SEMATECH, One-way ANOVA overview](https://itl.nist.gov/div898/handbook/prc/section4/prc431.htm) — EN, publiczne objaśnienie rozkładu sum kwadratów; używamy wyłącznie jego tożsamości algebraicznej, nie testów.
- [NIST, Measurement Process Characterization — What are the important issues?](https://itl.nist.gov/div898/handbook/mpc/section4/mpc41.htm) — EN, kontekst ogólnego rozróżnienia powtarzalności, odtwarzalności i obciążenia. Nie stosujemy procedur do aparatury.
- [Khan Academy — Calculating SSW and SSB](https://www.youtube.com/watch?v=j9ZPMlVHJVs) — EN, około 2010, wideo o rachunku dwóch sum kwadratów; licencja konkretnego nagrania niepotwierdzona.
- [Fundacja Edukacja dla Przyszłości — Analiza wariancji: suma odchyleń kwadratowych wewnątrz i pomiędzy grupami](https://www.youtube.com/watch?v=EfDjNOeyVXc) — PL, około 2014, opis wskazuje CC BY-NC-SA; link do wyjaśnienia rachunku, bez kopiowania.
- [IHDE Academy — Measurement error: Gage Repeatability, Reproducibility](https://www.youtube.com/watch?v=lyW7nH5kqSQ) — EN, około 2022, edukacyjne objaśnienie różnych rodzajów rozrzutu, nie źródło procedur klinicznych; licencja niepotwierdzona.

Zweryfikowano metadane 27.12.2026, nagrań nie odtwarzano. Publiczny link nie oznacza prawa kopiowania. Nie pobierano nagrań, nie kopiowano materiałów. Grafika oraz animacja są autorskie. Nie znaleziono w tym przebiegu porównywalnie trafnych, pewnych zasobów w pozostałych językach. 

[Klucz](4_1_praktyka_dwa_poziomy_rozrzutu_klucz.md) · [Samosprawdzenie](4_1_praktyka_dwa_poziomy_rozrzutu_samosprawdzenie.md)
