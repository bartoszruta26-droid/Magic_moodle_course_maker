# 5.2 📨 Pracownia formująca: droga w tamtą stronę, powrót i opóźnienie w modelu papierowym

**Powiązanie:** moduł 5.2, ultrasonografia w endokrynologii. Odrębny materiał formujący, bez oceniania i bez progu, skoncentrowany na znaczeniu czasu przemieszczania w abstrakcyjnym modelu powrotu wiadomości. Celem jest rozumowanie na podstawie umownych zależności matematycznych, nie praktyka obrazowania.

> Wszystkie liczby, trasy i obiekty stanowią wymyśloną grę papierową o poczcie między punktami na planszy. Nie opisują ultradźwięków w organizmie, urządzeń, obrazów, tkanek, ustawień, prędkości fizycznych, badań diagnostycznych ani realnego środowiska. Nie wytwarzamy dźwięku, nie wykonujemy pomiaru, nie ustalamy procedury, nie interpretujemy diagnozy ani leczenia. Model nie jest algorytmem rekonstrukcji ani instrukcją obsługi aparatury.

**Czas:** 155 minut, w tym 115 minut ćwiczeń. Materiały: kartka i ołówek albo zapis tekstowy. Jednostka drogi to umowny krok planszy, a jednostka czasu to żeton zegara gry. Niczego nie mierzymy w metrach, sekundach lub jednostkach medycznych. Wszystkie zadania rozwiązuje się wyłącznie na podstawie podanych kart.

## 🎯 Efekty samodzielnej pracy

- Rozróżnienie drogi od punktu startu do celu, drogi powrotnej i całkowitej drogi w zamkniętym obiegu.
- Wyjaśnienie, skąd bierze się czynnik dwa, jeśli oba odcinki są równe, i kiedy nie ma podstawy do dzielenia całkowitej drogi przez dwa.
- Odróżnienie czasu samego ruchu od czasu oczekiwania na umownym stanowisku gry.
- Przedstawienie wpływu różnych umownych długości i szybkości na całkowity czas obiegu.
- Rozpoznanie, że jednakowy zarejestrowany czas może odpowiadać różnym dopuszczalnym wariantom papierowej drogi.
- Przygotowanie krótkiego opisu wyniku, w którym podano punkt odniesienia, rodzaj czasu i przyjęte warunki.

## 📘 Idea ogólna: droga i czas

Podręczniki fizyki opisują zjawiska falowe między innymi pod względem czasu rozchodzenia się i odbicia. W prostym, idealizowanym przykładzie powrotu do źródła wiadomość przebiega pewną drogę w kierunku punktu pośredniego i pewną drogę z powrotem. Jeżeli obie części mają równą długość, ich suma jest dwukrotnością każdej z nich. Jest to relacja geometryczna i arytmetyczna, a nie automatyczna właściwość wszystkich przypadków opóźnienia. Zależność od czasu wymaga określenia dodatkowych warunków, na przykład sposobu przeliczania czasu na długość drogi. Poniżej stosujemy te elementarne idee w niezależnej, umownej grze pocztowej; nie odwołujemy się do wartości prędkości fali w rzeczywistych materiałach, oszacowań odległości biologicznej, aparatury lub parametrów technicznych.

W modelu punkt O odbiera papierową wiadomość dopiero po zakończeniu całej trasy. Trasa może obejmować drogi w obie strony tej samej długości albo w przeciwnych kierunkach różne drogi. Oznaczamy długość drogi do umownego urzędu jako d1, drogę powrotną jako d2. Całkowity dystans s=d1+d2. Jeżeli d1=d2=d, wówczas s=2d. Jeżeli d1 i d2 są różne, połowa s odpowiada ich średniej arytmetycznej, a nie konkretnej długości dowolnego odcinka. W modelu możemy z góry znać tę średnią, nie znając szczegółowej trasy.

Czas ruchu w umownym modelu o stałej szybkości u kroków na żeton wynosi s/u żetonów. W kolejnej wersji gry dopuszczamy różne szybkości na odrębnych odcinkach. Wtedy sumuje się czasy poszczególnych odcinków, a nie iloraz całej drogi i dowolnie wybranej szybkości. W tym modelu bywają również pauzy w przebiegu, określone przez regulamin papierowego stanowiska. Czas całkowity T obejmuje zarówno sam ruch, jak i czas oczekiwania. Jeżeli chcemy porównać trasy pod względem ich geometrycznej długości, musimy wiedzieć, czy T obejmuje pauzę, czy odnotowano jedynie czas marszu. Uproszczone modele zakładające brak pauz nie mogą być używane do wyjaśniania wszystkich innych przypadków.

Istotny jest kierunek porównania. Jeżeli znane są długości i reguły gry, możemy obliczyć oczekiwany czas w umownym wariancie. Jeżeli natomiast znamy tylko jeden czas i nie znamy długości odcinków ani reguł oczekiwania, istnieje wiele możliwych rozwiązań. To, że przyjęta hipoteza o trasie prowadzi do poprawnego czasu, nie stanowi jeszcze dowodu, że to właśnie tę trasę wybrano. W ćwiczeniu nie rekonstruujemy nieistniejącej historii; wskazujemy wyłącznie zgodne z zadanymi regułami warianty i określamy, jakiej informacji potrzebujemy dalej.

## 🖼️ Cztery warstwy

![Autorski diagram poczty papierowej: droga 6 w jedną stronę i 6 z powrotem, suma 12, opcjonalna pauza, wariant alternatywny 4 i 8.](../assets/5_2_praktyka_droga_powrot_pauza.svg)

Alternatywa: w pierwszym wariancie dwa równe odcinki po 6 dają 12 kroków łącznie. W drugim 4+8 również daje 12, ale żadna z tych długości nie wynosi 6. Czas oczekiwania jest dodatkowym składnikiem, nie częścią geometrycznej drogi. Wszystkie wielkości są umowne.

```mermaid
flowchart TD
 A["📨 O: wysłanie wiadomości"] --> B["➡️ Odcinek d1"]
 B --> C["⌛ Urząd papierowy: ewentualna pauza"]
 C --> D["⬅️ Odcinek d2"]
 D --> E["🧮 Rozdziel drogę, ruch i oczekiwanie"]
 E --> F["📝 Podpisz przyjęte warunki"]
```

Alternatywa tekstowa: wysłanie z punktu O poprzedza drogę d1, na stanowisku można przewidzieć pauzę, następnie następuje powrót d2; po zsumowaniu oblicza się czas ruchu osobno od oczekiwania i opisuje zakres wyniku.

[H5P cztery warstwy drogi](../h5p/5_2_praktyka_cztery_warstwy_powrotu.h5p) – mapa z czterema punktami, cztery fazy/slajdy, opcjonalna jednokrotna animacja i trzy pytania z feedbackiem. Wersja tekstowa odpowiada najważniejszym informacjom, nie wymaga obrazu, animacji ani myszy. Pakiet sprawdzony statycznie, nie zaimportowano do Moodle.

## 🔎 Rozwiązany przykład

W grze A wiadomość wyruszyła z O do P drogą o długości sześciu kroków, wróciła drogą o tej samej długości. Reguła ruchu: dwa kroki na żeton. Nie ma pauzy. Całkowita droga wynosi 6+6=12 kroków, czas ruchu 12/2=6 żetonów, czas całkowity również 6. Jeżeli opisujemy jedynie odcinek w jedną stronę, ma on 6 kroków, a nie 12. Czas 6 żetonów opisuje cały obieg, nie tylko odcinek do P.

W grze B droga do P wynosi cztery kroki, droga z powrotem osiem. Przy identycznej umownej szybkości i braku pauzy czas całkowity także wynosi 6 żetonów. Nie możemy jednak z samego tego czasu uznać, że długość drogi w jedną stronę wynosiła 6 kroków. Połowa całkowitej drogi jest w grze B tylko średnią obu różnych odcinków.

| Model | d1 | d2 | droga łączna | czas ruchu | pauza | czas całkowity |
|---|---:|---:|---:|---:|---:|---:|
| A | 6 | 6 | 12 | 6 | 0 | 6 |
| B | 4 | 8 | 12 | 6 | 0 | 6 |
| C | 4 | 4 | 8 | 4 | 2 | 6 |

W grze C dodano pauzę dwóch żetonów na umownym stanowisku, a długości dróg wynoszą po cztery kroki. Całkowity czas jest identyczny jak w A i B, mimo innej łącznej drogi. Zestaw trzech kart pozwala odróżnić przypadek, w którym zgodność T wynika z tej samej długości całkowitej przy odmiennych odcinkach, od przypadku, w którym odmienną długość skompensowała pauza. Uczciwy podpis: „Zarejestrowano sześć żetonów całego obiegu w modelu z określoną szybkością; bez informacji o symetrii i pauzie nie można ustalić długości odcinka w jedną stronę”.

## 🧩 Stacja 1 — kierunek i cały obieg (20 min)

Otrzymujesz cztery karty trasy o umownej szybkości 2 kroki na żeton, bez pauz.

| Karta | d1 | d2 |
|---|---:|---:|
| R | 8 | 8 |
| S | 10 | 6 |
| T | 3 | 9 |
| W | 8 | 12 |

Ustal całkowitą drogę, czas każdego odcinka oraz czas całego obiegu. Zapisz połowę całkowitej drogi i zaznacz, dla której karty ta wartość jest równa d1 i d2. Dla pozostałych kart zapisz, czym jest połowa całkowitej drogi. Porównaj R i S: czy jednakowy całkowity czas wystarcza do rozróżnienia ich odcinków? Ułóż karty według drogi całkowitej i niezależnie według d1. Zauważ różnicę w kolejności bez mylenia dwóch wielkości.

Następnie stwórz własną kartę V o takim samym czasie całkowitym jak T, lecz o dwóch równych odcinkach. Zapisz, czy V odtwarza oryginalną trasę T, czy jest tylko drugim modelem o zgodnym czasie. Podpis pod V powinien wychodzić od różnicy d1 i d2, a nie od samego czasu. Na koniec opisz, jaka dodatkowa informacja pozwoliłaby w ramach tej konkretnej rodziny kart rozróżnić R i S.

## 🧩 Stacja 2 — różne reguły ruchu (25 min)

W modelu M każda droga do stanowiska i z powrotem ma długość 8 umownych kroków. W pierwszą stronę reguła gry przewiduje 4 kroki na żeton, w drugą 2 kroki na żeton. W modelu N również mamy odcinki 8 i 8, lecz oba poruszają się według reguły 4. W modelu O pierwszy odcinek ma 4 kroki przy szybkości 2, drugi 12 kroków przy szybkości 4. Nie ma pauzy.

Wyznacz czas każdego odcinka oraz ich sumę. Oblicz całkowitą długość i iloraz całkowitej długości do całkowitego czasu – efektywną szybkość w grze. Porównaj ją ze zwykłą średnią wartości szybkości obu odcinków. Wyjaśnij różnicę dla M i O, wskazując, że nie wszystkie odcinki trwają jednakowo długo. Dla N sprawdź, czy obie wartości są identyczne. Nie traktuj efektywnej szybkości jako szybkości, z jaką poruszał się znacznik w każdym momencie.

Następnie zaprojektuj kartę Q o łącznej drodze 16 i czasie 6 żetonów, lecz ze stałą umowną szybkością na obu odcinkach. Możesz zastosować niecałkowitą wartość szybkości w tej grze. Oblicz ją bez zaokrąglania. Czy z identycznego całkowitego czasu M i Q można wywnioskować, że obie reguły ruchu były jednakowe? Przygotuj krótkie porównanie, uwzględniając odcinki oraz łączną wielkość.

## 🧩 Stacja 3 — oczekiwanie a czas ruchu (25 min)

Cztery karty mają równą umowną szybkość 2 na całej drodze i symetryczne trasy. Różnią się pauzą na papierowym stanowisku. Nie mierzymy faktycznego czasu, tylko obliczamy podane żetony.

| Karta | d w każdą stronę | pauza |
|---|---:|---:|
| A | 7 | 0 |
| B | 6 | 1 |
| C | 4 | 3 |
| D | 5 | 0 |

Oblicz całkowity czas wszystkich kart. Zauważ, które dają wspólny czas mimo różnych długości. Następnie dla każdej oblicz czas ruchu. Opisz, dlaczego odejmujemy znaną pauzę od całkowitego T, zanim rozpatrzymy drogę. Jeżeli nie znamy pauzy, nie możemy uznać, że wynosi zero.

Otrzymujesz kartę E: T=8, szybkość 2, symetria zagwarantowana, pauza jest całkowitą liczbą z zakresu 0–3. Oblicz cztery możliwe wartości d. Zapisz je jako listę warunkowych wariantów. Jakie byłoby d przy potwierdzonym braku pauzy? Jakie byłoby przy pauzie 2? Nie przypisuj żadnemu wariantowi prawdopodobieństwa. W ćwiczeniu nie ma informacji o częstości pauz. Jeśli chcesz wybrać jeden wariant dla zabawy, zaznacz że jest to wybór autora nowej karty, a nie wniosek z zapisu T.

## 🧩 Stacja 4 — brak symetrii i zakres możliwości (20 min)

Katalog F przedstawia całkowitą drogę 14 kroków przy stałej regule ruchu 2, bez pauz. W jednej z wersji zasady gry wymagają, by d1 i d2 były dodatnimi liczbami całkowitymi, w każdej nie większymi niż 9. Wypisz wszystkie uporządkowane pary (d1,d2) zgodne z tymi warunkami. Zaznacz, że kolejność pary ma znaczenie, ponieważ pierwszy składnik opisuje odcinek od miejsca startu, drugi powrót. Oblicz odpowiadający im wspólny czas całkowity. Wskaż parę symetryczną, ale nie traktuj jej jako preferowanej bez osobnego warunku.

Korekta katalogu dopisuje informację d1 jest co najmniej o dwa kroki dłuższe od d2. Które pary pozostają zgodne? Następnie zamiast tej korekty rozważ odrębny wariant, w którym d2 wynosi dokładnie 8. Zapisz, która para pozostaje. Uzasadnij, jakie dodatkowe informacje rzeczywiście zawężają rodzinę modeli, a które byłyby jedynie powtórzeniem danych o całkowitej długości.

## 🧩 Stacja 5 — czas zegara, czas obiegu i wersja raportu (25 min)

Fikcyjny dziennik podaje trzy wiadomości i dwa znaczniki zegara – start i odbiór. Nie podano odległości ani rzeczywistego czasu.

| Wiadomość | start | odbiór | pauza potwierdzona |
|---|---:|---:|---:|
| L | 5 | 13 | 2 |
| M | 8 | 15 | 0 |
| N | 11 | 19 | ? |

Oblicz czas całkowity każdej wiadomości jako różnicę znaczników. Nie myl godziny odbioru z długością całego obiegu. Odejmij potwierdzone pauzy dla L i M. Dla N zapisz, że znamy czas całkowity, ale nie znamy czasu ruchu. W zakresach modelu nie przyjmuj dowolnych dodatkowych warunków. Jeżeli następnie karta N otrzymuje potwierdzenie pauzy 3, zaktualizuj jej czas ruchu. Porównaj L, M i N według czasu całkowitego oraz według czasu ruchu po korekcie.

W nowej instrukcji dla całego katalogu określono stałą umowną szybkość 2 i równość d1=d2 dla wszystkich trzech wiadomości. Oblicz w tym **nowym modelu** długości d, wykorzystując czasy ruchu. Zaznacz, że przed dopisaniem tych warunków takiego wniosku nie można było ustalić. Przygotuj krótką etykietę V1 i V2: V1 opisuje informację znaną przed dopisaniem warunków i pauzy N, V2 określa wyniki wyłącznie w ramach uzupełnionej gry. Nie używaj wartości poza tą fikcyjną planszą.

## 📚 Źródła i materiały

Podstawy fizyczne: [OpenStax Physics, Speed of Sound, Frequency, and Wavelength](https://openstax.org/books/physics/pages/14-1-speed-of-sound-frequency-and-wavelength), [ZPE / Politechnika Warszawska, Zjawisko odbicia fali](https://zpe.gov.pl/watek/LP1BK93EJD/9/a/przeczytaj/DBTM3399F). Wyłącznie ogólna idea drogi i czasu; nie wykorzystujemy parametrów fizycznych z podręczników. Wszystkie przykłady pocztowe są autorskie.

Multimedia, publiczne metadane sprawdzone 27.12.2026; bez odtwarzania i kopiowania nagrań:
- [Zvuk a jeho šíření](https://edu.ceskatelevize.cz/video/2043-zvuk-a-jeho-sireni), Česká televize, CZ, data nieustalona, licencja niepotwierdzona.
- [Echoes and reverberations](https://www.khanacademy.org/science/cambridge-o-level-physics-cie/x0e04e0cb682fb793%3Asound-waves/x0e04e0cb682fb793%3Aechos-and-reverberation/v/echoes-and-reverberations-ur), Khan Academy, wersja UR według adresu, data nieustalona; strona wskazuje CC BY-NC-SA dla wideo YouTube. Nie kopiujemy dźwięku.
- [How do we use echo to calculate distance?](https://www.youtube.com/watch?v=CJN5DpZJ0Mk), film edukacyjny, EN według tytułu, około 2018 r. według metadanych, autor kanału i licencja niepotwierdzone.
- [Film samouczek: zjawisko odbicia i załamania fali](https://zpe.gov.pl/a/film-samouczek/DJpKH0pnH), ZPE/Politechnika Warszawska, PL, data i licencja konkretnego filmu nieustalone.

Zadania są kompletne bez odtwarzania filmów. Nie wykonujemy żadnych pokazywanych doświadczeń ani działań na rzeczywistych urządzeniach.

## 🔁 Samosprawdzenie

[Klucz i rubryka samooceny](5_2_praktyka_droga_powrot_pauza_klucz.md) i [12 pytań GIFT z feedbackiem](5_2_praktyka_droga_powrot_pauza.gift). Nieoceniane, bez progu i importu.
