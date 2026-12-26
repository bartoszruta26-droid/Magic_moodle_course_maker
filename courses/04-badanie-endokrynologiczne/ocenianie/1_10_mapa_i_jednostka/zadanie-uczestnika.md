# 1.10. Mapa, jednostka przestrzenna i granice wnioskowania — zadanie oceniane

🗺️ Powiązanie programowe: [1.10. Wpływ środowiska na układ hormonalny](../../1_10_wplyw_srodowiska_na_uklad_hormonalny.md). Wszystkie mapy, znaczniki, liczby i trasy są wymyślonymi schematami papierowymi. Żadna wartość nie opisuje rzeczywistej substancji, miejsca, osoby, stanu zdrowia lub parametru hormonalnego. Nie ustalamy poziomów dopuszczalnych, nie pobieramy próbek ani nie opracowujemy planu postępowania dla osoby. Zadanie dotyczy metodologii odczytywania zgrupowanych informacji przestrzennych oraz ich granic, nie oceny klinicznej.

**Cel zaliczenia:** odróżniać średnią powierzchniową, ważoną liczbą symboli i ważoną czasem przebywania; rozpoznać wpływ podziału tej samej mapy na wniosek; oddzielić marginalne zliczenia grup od wspólnego występowania cech pojedynczych obiektów; rozumieć różnicę między przypisaniem na podstawie kodu lokalizacji a udokumentowaną trasą. Nie wykorzystujemy map rzeczywistych adresów, danych geolokalizacyjnych ani danych pacjentów.

**Organizacja:** 90 minut, cztery stacje papierowe po sześć punktów. Pracuj bez klucza. Możesz używać kalkulatora. Każdy wniosek powinien mieć wskazaną jednostkę analizy, licznik/mianownik lub zbiór, do którego się odnosi, a także informację o niewiadomych. Rysunki można zastąpić kompletnym opisem słownym.

## Teoria: reprezentacja przestrzeni nie jest właściwością samego obiektu

Informacja przestrzenna ma zwykle określoną rozdzielczość. Jedna mapa przedstawia wartość przeciętną dla obszaru, druga rozdziela go na mniejsze pola. Jeżeli pewne części pola są obszerniejsze, prosta średnia wartości pól nadaje każdemu obszarowi równą wagę, niezależnie od powierzchni. Średnia powierzchniowa uwzględnia rzeczywistą wielkość pola. Jeśli pytanie dotyczy rozmieszczenia umownych symboli, używamy ich liczebności jako wagi, nie powierzchni. Żadna z tych miar nie odpowiada samodzielnie na pytanie o indywidualną wartość dla określonego obiektu.

W badaniach środowiskowych znaczenie mogą mieć lokalizacja, czas i sposób reprezentacji obserwacji. Dokumentacja US EPA dotycząca oceny ekspozycji rozróżnia m.in. dane opisujące otoczenie od informacji o kontakcie obiektu z otoczeniem. To metodologiczna różnica, a nie przesłanka do indywidualnego oszacowania dawki. Mapa środowiskowa może być poprawna dla zdefiniowanej powierzchni i okresu, a jednocześnie niedostateczna dla konkretnego miejsca kontaktu. W naszych zadaniach wartości X i Y są wyłącznie wskaźnikami graficznymi. Nie reprezentują stężeń, narażenia biologicznego ani wyników hormonalnych. Nawet przy znajomości czasu przebywania na umownej mapie wyliczamy abstrakcyjny indeks kontaktu z polem, a nie dawkę lub skutek zdrowotny.

Problem modyfikowalnych jednostek przestrzennych (MAUP) dotyczy zależności wyniku od sposobu grupowania przestrzeni. Dwa podziały tej samej siatki mogą tworzyć różne grupy. Zmienią się średnie grup, relacje przestrzenne, rozkłady, a czasem nawet kierunek porównania cech. Nie musi to wynikać z błędu rachunku. Rozdzielczość oraz przebieg granic są częścią metody. Inny rodzaj błędu polega na tym, że z zależności na poziomie zgrupowanych obszarów wyciąga się wniosek o zależności na poziomie pojedynczego obiektu. Nie jest to automatyczny wniosek, ponieważ grupowe sumy nie określają wzajemnego przypisania cech do obiektów. CDC omawia taki problem przy interpretowaniu danych terytorialnych, w szczególności gdy rozkład wewnątrz obszaru jest heterogeniczny. W ćwiczeniu zastosujemy go wyłącznie do symboli graficznych.

![Cztery pola: A średnie z różnymi wagami, B dwa podziały tej samej siatki, C niezależne liczebności i nieznane przecięcie cech, D przypisanie miejsca i trasa.](../../materialy/1_10_mapa_i_jednostka.svg)

[Interaktywny H5P — Mapa i jednostka przestrzenna](../../h5p/1_10_mapa_i_jednostka.h5p) zawiera cztery pola z objaśnieniami, cztery przełączane plansze, oryginalną czteroklatkową animację i trzy pytania z informacją zwrotną. Alternatywy tekstowe są w pakiecie oraz poniżej. Sprawdzono strukturę pliku i zasoby statycznie. Nie testowano jego importu ani działania w Moodle.

```mermaid
flowchart TD
 A["🗺️ Ustal granicę, wersję i pola mapy"] --> B["⚖️ Wybierz powierzchnię, symbole albo czas"]
 B --> C["🔄 Porównaj alternatywny podział"]
 C --> D["🧩 Rozpoznaj brak łącznych danych"]
 D --> E["📍 Sprawdź, co mówi przypisanie miejsca"]
 E --> F["📝 Wniosek ograniczony do jednostki"]
```

Alternatywa: najpierw ustalamy mapę i jej podział, następnie wybieramy wagę zgodną z pytaniem. Sprawdzamy, czy zmiana granic wpływa na wynik. Ustalamy, jakie dane wspólne są nieznane, i odróżniamy przypisanie miejsca od udokumentowanej trasy. Wniosek ograniczamy do odpowiedniej jednostki i okresu.

## Rozwiązany przykład

Na dwóch polach P i Q umowne wartości X wynoszą odpowiednio 2 i 8. P zajmuje 1 jednostkę powierzchni, Q zajmuje 3; na P umieszczono 9 symboli, na Q 1. Prosta średnia wartości dwóch pól to (2+8)/2=5. Średnia ważona powierzchnią to (2×1+8×3)/4=6,5. Średnia ważona liczbą symboli to (2×9+8×1)/10=2,6. Każdy rachunek ma jawnie inną definicję mianownika. Nie ma sprzeczności: przedstawiają różne własności mapy. Jeżeli konkretna karta K ma przypisanie P, nie wynika z tego, że jej rzeczywista trasa pokrywa się z polem P. Jeśli dodatkowo zapisano, że K przebywała dwie umowne jednostki czasu na P oraz dwie na Q, jej średni indeks trasy w tym konkretnym oknie wynosi 5. Nie jest to obliczenie biologicznej dawki; nie znamy rzeczywistego kontaktu, właściwości materiału ani skutku. Karta K jest wymyślonym symbolem. Wniosek ma pozostać opisem zależności pomiędzy założoną tablicą i umowną trasą.

---

## Stacja A — trzy prawidłowe średnie, trzy różne pytania (6 pkt)

Każdy wiersz opisuje jedno pole wymyślonej mapy. X jest jednolitą w obrębie pola wartością oznaczenia graficznego. N oznacza liczbę umieszczonych symboli, A powierzchnię. Nie mamy indywidualnych odczytów symboli; waga N służy wyłącznie przypisaniu atrybutu pola.

| Pole | X | Powierzchnia A | Liczba symboli N |
|---|---:|---:|---:|
| A | 8 | 1 | 12 |
| B | 4 | 2 | 4 |
| C | 2 | 3 | 2 |
| D | 6 | 4 | 2 |

1. Oblicz zwykłą średnią wartości X po czterech polach. Podaj, co jest mianownikiem. Nie nazywaj jej średnią powierzchniową.
2. Oblicz średnią ważoną A i podaj licznik, mianownik oraz wartość. Sprawdź, czy pola o małej i dużej powierzchni mają taki sam udział w wyniku. Które pole wnosi największy składnik do licznika?
3. Oblicz średnią ważoną N analogicznie. Porównaj ją z poprzednią średnią. Dlaczego mapa z większym udziałem symboli w innym miejscu da inną wartość, nawet jeśli same pola się nie zmieniły?
4. Rozważ przeniesienie czterech symboli z A do C, bez zmiany powierzchni ani X. Przelicz tylko wielkości, które zależą od N, i wskaż, które wcześniejsze wyniki pozostają bez zmian.
5. W niezależnym wariancie początkowej tabeli dla pola C brak liczby N, ale zachowano A i X. Które średnie są całkowicie obliczalne dla czterech pól? Podaj średnią ważoną wyłącznie dla pól o znanym N, zaznaczając jej zakres; nie uznawaj jej za wartość pełnej mapy.
6. Zapisz trzy jednozdaniowe podpisy dla początkowych trzech średnich, z licznikami/mianownikami. Wyjaśnij dlaczego żadna nie jest wartością rzeczywistego kontaktu każdego symbolu indywidualnie.

## Stacja B — zmiana granicy i odwrócenie porównania (6 pkt)

Cztery równe pola tworzą siatkę 2×2. Każde ma jeden zapis X i jeden Y, oba umowne, bez biologicznego znaczenia. Na potrzeby zadania wszystkie pola mają równą wagę. Zmieniamy wyłącznie przebieg granic grup, nie wartości w komórkach.

| Położenie | Zachód | Wschód |
|---|---|---|
| Północ | A: X=8, Y=6 | B: X=4, Y=10 |
| Południe | C: X=6, Y=0 | D: X=2, Y=4 |

1. Podziel mapę poziomo na północ A+B i południe C+D. Oblicz w każdej grupie średnie X i Y. Wskaż, czy porównanie grup daje zgodny kierunek obu miar (obie większe w jednej grupie) czy przeciwny.
2. Podziel tę samą siatkę pionowo: zachód A+C i wschód B+D. Oblicz średnie i wskaż kierunek. Czy zmieniła się którakolwiek wartość źródłowa pola?
3. Oblicz globalną średnią X i Y po wszystkich czterech polach, a potem z obu odpowiadających sobie średnich grupowych w podziale poziomym i pionowym. Wyjaśnij, dlaczego w tym przykładzie globalne wyniki pozostają identyczne, choć kierunek porównania grup ulega zmianie.
4. Redaktor pokazuje tylko jedną z map i oznajmia „obiekt z większą wartością X zawsze ma większą wartość Y”. Znajdź w siatce dwie komórki, które przeczą temu zdaniu. Wyjaśnij różnicę między porównaniem grup i twierdzeniem o wszystkich polach.
5. W trzecim podziale grupa G zawiera tylko A, a grupa H zawiera B,C,D. Oblicz obie średnie grupowe. Czy ich zwykła średnia odtworzy globalną miarę, skoro grupy mają różne rozmiary? Ustal odpowiednie wagi.
6. Sporządź metrykę map dla recenzenta: data i wersja umownej siatki, identyfikatory źródłowe, sposób podziału, wagi, wynik i ograniczenie. Zaznacz, że porównanie między dwiema grupami nie jest pełną analizą statystyczną ani dowodem zależności biologicznej.

## Stacja C — grupowe liczności i nieznane przypisanie cech (6 pkt)

Kartoteka opisuje liczby symboli z cechą graficzną X oraz Y w dwóch odrębnych obszarach. Każdy symbol może mieć obie cechy, tylko jedną lub żadnej z nich. Liczebności X i Y odnotowano oddzielnie. Nie podano tabeli wspólnego przypisania cech do tych samych symboli.

| Obszar | N | X | Y |
|---|---:|---:|---:|
| G | 10 | 8 | 7 |
| H | 10 | 4 | 3 |

1. Oblicz udział X i Y dla G oraz H. Wskaż, czy obszar z większym udziałem X ma także większy udział Y. Oznacz jednostkę analizy: obszar, nie pojedynczy symbol.
2. Dla G ustal najmniejsze i największe możliwe przecięcie X∩Y. Skorzystaj z zasady, że nie może być większe od mniejszego zbioru, a suma obu zbiorów po odjęciu przecięcia nie może przekraczać N.
3. Dla H wyznacz analogiczne granice. Zapisz pełny czteropolowy rozkład (obie cechy, tylko X, tylko Y, żadna) dla jednej skrajnej możliwości w G i jednej w H.
4. Zbuduj dwa kompletne scenariusze zgodne z początkowymi licznościami. W pierwszym wybierz największe przecięcia w obu obszarach, w drugim najmniejsze. Oblicz globalne liczby symboli X∩Y i udział Y wśród symboli X w obu scenariuszach. Zaznacz różnicę mimo identycznych marginesów.
5. Wybierz scenariusz minimalnych przecięć i policz udział Y wśród symboli bez X. Porównaj z udziałem Y wśród X z tego samego scenariusza. Czy wyniki uzasadniają twierdzenie o powszechnej zależności na poziomie indywidualnym?
6. Napisz wniosek rozgraniczający obserwację grupową od nieznanej relacji indywidualnej. Jakiego typu informacji potrzebujemy, aby wyznaczyć rzeczywisty wspólny rozkład w modelu? Nie dopisuj brakujących powiązań tylko dlatego, że oba obszary mają różne średnie.

## Stacja D — przypisanie pola i umowna trasa (6 pkt)

Dysponujesz trzema neutralnymi polami P,Q,R o indeksach X odpowiednio 2,8,5. Trzy karty K,L,M mają po jednym polu przypisania administracyjnego i osobną kartę trasy. Każdy pełny harmonogram obejmuje sześć umownych okresów τ, nie rzeczywiste godziny. Jeśli brak czasu w polu, nie uznajemy go automatycznie za pobyt zerowy.

| Karta | Pole przypisania | τ w P | τ w Q | τ w R |
|---|---|---:|---:|---:|
| K | P | 1 | 4 | 1 |
| L | P | 5 | 1 | 0 |
| M | Q | 2 | brak | 1 |

1. Podaj przypisany indeks X dla każdej karty na podstawie pola administracyjnego. Następnie wyznacz średni indeks trasy K i L, z wyraźnie podanym czasem w mianowniku.
2. Porównaj K i L: mają identyczne przypisanie administracyjne, lecz różne trasy. Wyjaśnij, dlaczego dwa wskaźniki trasy różnią się przy tej samej etykiecie. Nie przypisuj przyczyny innej niż jawne różnice w karcie.
3. Przy M istnieje informacja, że cały harmonogram miał obejmować sześć okresów i trzy wskazane pola. Wyprowadź brakującą wartość τ w Q warunkowo i oblicz indeks trasy w tym założeniu. Zachowaj źródłowy brak w dokumentacji. 
4. W alternatywnym wariancie M trzy brakujące okresy mogą dotyczyć dowolnego nieudokumentowanego pola S o nieznanym indeksie. Wskaż, których wielkości nie można wyznaczyć. Podaj średni indeks dla części faktycznie zapisanej, z mianownikiem 3, nie 6.
5. Jeżeli Q w tabeli indeksów zmieniło się z 8 na 4 w nowej wersji mapy, przelicz K i L przy niezmienionych trasach. Wyjaśnij, czego nie wolno wnioskować o zmianie tras ani o kontakcie biologicznym. Zapisz wersję indeksów obok wersji trasy.
6. Sporządź raport o K,L,M. Oddziel atrybut obszaru przypisania, modelową trasę, brak danych oraz zakres czasowy i wersję. Wymień przynajmniej jedno założenie nierzeczywistej jednorodności pola. Wniosek ma dotyczyć wyłącznie indeksów papierowych.

### Źródła i materiały multimedialne

- [US EPA, Guidelines for Human Exposure Assessment, 2019](https://www.epa.gov/sites/default/files/2020-01/documents/guidelines_for_human_exposure_assessment_final2019.pdf), EN, pierwotne wytyczne metodologiczne dotyczące odrębności informacji środowiskowych i punktu kontaktu. Nie stosujemy ich do obliczania indywidualnych ekspozycji.
- [CDC, Preventing Chronic Disease, Mapping and public health, 2010](https://www.cdc.gov/pcd/issueS/2010/jan/09_0073.htm), EN; znaczenie jednostki przestrzennej oraz ograniczenia ekologicznego wnioskowania.
- 📺 [Principles of Epidemiology 03. Disease Occurrence and Prototype of Study Designs](https://www.youtube.com/watch?v=lK8YU0_-sxE), Chin-Kuo Chang, National Taiwan University OpenCourseWare, Tajwan, ok. 2024 według opisowych metadanych; EN. Fragment dotyczący ecological fallacy wskazany w opisie filmu. Licencja opisu ogranicza użycie do NTU OCW, więc tylko odsyłacz.
- 📺 [Pitfalls of spatial inference: MAUP](https://www.youtube.com/watch?v=WN28R4Cvn_Q), WVU GEOG 300, USA, 14.02.2021, EN.
- 📺 [How to Mop the MAUP?](https://www.youtube.com/watch?v=7mt-lpyM1HM), Maggie Mateu, NACIS, 31.10.2024, EN; konferencyjny opis problemu wyboru podziału. 

Sprawdzono publiczne strony i ich metadane; nie odtwarzano materiałów, nie potwierdzono indywidualnych uprawnień do ponownego użycia ani dostępności napisów. Nie kopiowano grafik, nagrań, muzyki. Wykonanie ćwiczeń nie wymaga korzystania z filmów.
