# 4.12 — Jedno zaokrąglenie czy kilka? Dokumentowanie pochodzenia liczby

**Powiązanie:** temat 4.12 Dokumentacja i interpretacja wyników badań laboratoryjnych. Uczymy wyłącznie wstępnej kompetencji rozpoznawania przekształcenia zapisu liczbowego. Wszystkie wartości są wymyślonymi liczbami bez jednostek fizycznych na kartach redakcji katalogu. Nie przedstawiają wyników laboratoryjnych, nie używamy urządzeń, próbek, parametrów klinicznych, rzeczywistych danych osobowych ani nie podejmujemy żadnych decyzji medycznych. To nie jest instrukcja przeprowadzania lub interpretowania rzeczywistego badania. Nie rozstrzygamy klinicznych progów, norm, rozpoznań, leczenia ani dopuszczalnej dokładności określonej metody.

## 🎯 Cel

Po ćwiczeniu potrafisz rozróżnić dokładną umowną wartość na papierowej kartce od krótszego zapisu do druku, odtworzyć podaną regułę zaokrąglania, rozpoznać wpływ kolejności operacji na końcowe cyfry i zapisać ograniczenie wniosku, kiedy wersja źródłowa jest niedostępna. Nie uczymy wyboru reguły dla wyników medycznych. Uczymy wyłącznie rozumowania o liczbach i prowadzenia przejrzystego zapisu, aby później umieć odróżniać różne warstwy informacji w publikacji.

## 📖 Pojęcia

W fikcyjnym archiwum robocza karta ma zapisaną liczbę 2,46. W wydrukowanym skrócie pokazano 2,5. Obie kartki odnoszą się do tego samego umownego obiektu, ale ich zapis ma inną rozdzielczość dziesiętną. W drugim dokumencie nie ma informacji o dwóch cyfrach po przecinku. Jeżeli ktoś zobaczy 2,5 i przepisze 2,50, to dopisze zero, lecz nie odzyska utraconych cyfr źródłowych. Obie liczby mają tę samą wartość arytmetyczną jako liczby dziesiętne, jednak ich forma może mieć odmienną funkcję dokumentacyjną. Nie należy wnioskować o rzeczywistej dokładności na podstawie samego dopisania zera.

Przyjmijmy w tej pracowni **umowną regułę R**: zaokrąglenie dodatniej liczby do najbliższej dziesiątej, a przy dokładnym remisie w kierunku większej z dwóch możliwości. Ten ostatni warunek jest ważny, ponieważ w matematyce i metrologii spotyka się różne konwencje rozstrzygania remisów. Możemy również zdefiniować **regułę E**: wybór najbliższej dziesiątej, a przy dokładnym remisie wybór takiej, której ostatnia zachowana cyfra jest parzysta. E nie oznacza obcinania każdej nieparzystej cyfry. Stosuje się ją w ćwiczeniu tylko wtedy, gdy wartość jest dokładnie jednakowo oddalona od dwóch możliwych zapisów; w innych sytuacjach obie reguły wybierają bliższą liczbę.

Jeżeli z trzech kart tworzymy sumę, możemy najpierw zaokrąglić każdą kartę albo zsumować pełne wartości i dopiero przygotować skrócony zapis wyniku. Te dwie operacje nie zawsze są przemienne. Zjawisko dotyczy także innych działań, na przykład odejmowania i wielokrotnego zaokrąglania tej samej liczby przy zmianie liczby miejsc po przecinku. Nie jest to dowód błędu arytmetycznego za każdym razem, gdy dwa wyniki się różnią. Może być rezultatem różnych jawnych konwencji przekształcenia. Żeby weryfikować raport, potrzebujemy jego reguły i informacji o pochodzeniu danych.

Warto odróżnić **błąd zaokrąglenia w ćwiczeniu** od niepewności pomiaru. Wszystkie nasze liczby są dokładnie zadane na papierze, więc porównujemy ich zapis po transformacji z zapisami znanymi. W metrologii opis wartości i niepewności uwzględnia znacznie więcej informacji, a dokument GUM podkreśla potrzebę zachowania dostatecznej informacji do dalszych obliczeń. Tego nie należy sprowadzać do jednej reguły szkolnego zaokrąglania liczby. Nie stosujemy tutaj żadnego zalecenia GUM do prawdziwych danych medycznych.

![Autorski diagram czterech kroków: zapis, zaokrąglenie, obliczenie, granica odtworzenia](4_12_praktyka_kolejnosc_zaokraglen.svg)

```mermaid
flowchart TD
 A[Pełna karta źródłowa] --> B[Obliczenie przed skrótem]
 A --> C[Skrót każdej karty]
 C --> D[Obliczenie po skrócie]
 B --> E[Porównaj zapis końcowy]
 D --> E
 E --> F[Podaj regułę i pochodzenie]
```

Alternatywa: z pełnych kartek można obliczyć wynik i dopiero go skrócić, albo najpierw skrócić każdą kartę. Porównanie nie jest kompletne bez wskazania kolejności i reguły. [Animowane H5P](../h5p/4_12_praktyka_kolejnosc_zaokraglen.h5p) przedstawia cztery fazy z tekstową alternatywą; import i render w Moodle nie zostały potwierdzone. 

## ✅ Rozwiązany przykład

| Karta | Pełna wartość | R, jedna dziesiąta |
|---|---:|---:|
| A | 1,44 | 1,4 |
| B | 1,44 | 1,4 |
| C | 1,44 | 1,4 |

Suma dokładnych wartości w naszej fikcji wynosi 4,32. Jednokrotne R na końcu daje 4,3. Suma trzech zapisów po R wynosi 4,2. Jej dalsze zaokrąglenie do jednej dziesiątej nic już nie zmienia. Oba obliczenia są arytmetycznie zgodne z zadanymi wejściami. Jeżeli jednak sprawozdanie mówi „suma pełnych wartości skrócona do jednej dziesiątej”, wynik 4,2 nie odpowiada zadeklarowanemu sposobowi. Gdy zachowano jedynie trzy liczby 1,4, nie można oczywiście odczytać z nich identycznej, pojedynczej sumy źródłowej 4,32. Inne liczby mogły dać te same skróty.

Notatka dokumentacyjna: „Pełne wartości A, B i C wynoszą 1,44; suma przed zaokrągleniem 4,32; zapis R na końcu 4,3. Wynik obliczony z trzech skrótów wynosi 4,2”. W realnym dokumencie trzeba osobno ocenić adekwatność metody i rodzaju danych, czego w tym warsztacie nie robimy.

## 📝 Stacje papierowe

Na każdej kartce oddziel trzy pola: pełny zapis źródłowy, zapis po przyjętej regule i rachunek odnoszący się do określonego rodzaju zapisu. Zanotuj kolejność, zanim zaczniesz liczyć. Nie przyjmuj, że każdy skrót zawiera informację pozwalającą odtworzyć wcześniejsze cyfry. W razie braku danych pozostaw znak zapytania. Wszystkie zadania rozwiązujesz bez programu, w abstrakcyjnym papierowym katalogu.

### 1. Suma i rozłożenie zmian

Redakcja posiada trzy dokładnie zadane wartości 2,16, 2,16 i 2,16. Porównaj drogę obliczenia sumy pełnej i jej zaokrąglenia R z drogą najpierw R na każdej karcie, potem sumy. Wskaż, o ile różnią się wyniki. Utwórz drugą tabelę z trzema wartościami 2,14. Oblicz te same operacje i porównaj kierunki różnic. Czy zaokrąglenie składowych zawsze powoduje zaniżenie całkowitego wyniku? Zaproponuj trzeci wiersz trzech dokładnych wartości, w którym oba sposoby dają identyczny wynik. Podpisz każdą kolumnę tak, aby odbiorca wiedział, jakiego typu liczby są sumowane.

### 2. Remis i jego rozstrzygnięcie

W fikcyjnym katalogu są cztery liczby 3,25, 3,35, 3,45 i 3,55. Zastosuj R do każdej liczby i odrębnie E. Porównaj, w których wierszach otrzymasz różne zapisy. Sprawdź również 3,249 i 3,251, unikając przekształcenia do dwóch miejsc dziesiętnych przed wykonaniem instrukcji jednej dziesiątej. Napisz, dlaczego samo pojawienie się cyfry pięć gdzieś w ogonie liczby nie oznacza dokładnego remisu. Czy E zawsze daje mniejszą wartość niż R, czy tylko nigdy większą w tych konkretnych dodatnich przykładach? Nie rozstrzygaj, która konwencja powinna obowiązywać w rzeczywistych raportach.

### 3. Jedno i podwójne zaokrąglenie

Karta ma wartość 5,449. Najpierw wykonaj bezpośrednio R do jednej dziesiątej. W drugim przebiegu zaokrąglij do dwóch miejsc po przecinku regułą analogiczną do R, a następnie do jednej dziesiątej. Porównaj oba wyniki. Powtórz ćwiczenie z 5,451 oraz 5,441. W każdym wierszu wypisz, czy skrót pośredni zmienił położenie względem połowy między dwiema sąsiednimi dziesiątymi. Zanotuj źródło różnicy. Gdyby w archiwum zachowała się tylko wartość pośrednia, wyjaśnij, dlaczego nie wolno podać wyniku bezpośredniego jako potwierdzonego, nawet kiedy da się wykonać drugi rachunek.

### 4. Różnica bliskich liczb i wspólny skrót

Karty X i Y mają dokładne liczby 9,46 i 9,44. Odejmij je w obu kolejnościach: najpierw odejmij pełne wartości, następnie R do jednej dziesiątej; potem wykonaj R na X i Y, po czym odejmij skróty. W drugim przykładzie X = 9,44 i Y = 9,41 wykonaj analogiczne porównanie. Napisz, kiedy ze skróconej różnicy można błędnie wnioskować o całkowitej równości źródeł. Zbuduj własny przykład dwóch różnych źródłowych liczb, których zapis do jednej dziesiątej jest identyczny, mimo różnicy niezerowej. Odpowiedź powinna dotyczyć wyłącznie arytmetyki, nie interpretacji znaczenia różnicy.

### 5. Możliwe źródło a utracone cyfry

Zachowały się dwie wydrukowane wartości 6,2, obie opisane jako zaokrąglone R do jednej dziesiątej. Podaj zakres dodatnich liczb, które w naszym modelu mogą dać ten zapis; uwzględnij granice z odpowiednią regułą remisu. Jeżeli dodatkowo wiemy, że źródłowe wartości miały dokładnie dwa miejsca po przecinku, przedstaw najmniejszą i największą możliwą wartość. Zapisz dwa różne zestawy źródeł zgodnych z oboma wydrukami: w pierwszym suma po końcowym R niech wyniesie 12,3, w drugim 12,5. Czy suma wydruków równa 12,4 rozstrzyga, który pierwotny przypadek wystąpił? Wyjaśnij, dlaczego dopisanie zer nie zastępuje źródła.

### 6. Sprawozdanie dwóch redakcji

Redakcja A otrzymała pełny katalog (4,26; 4,26; 4,26), a redakcja B wydruk trzech wartości 4,3 bez informacji o pełnych kartach. Redakcja A deklaruje zastosowanie R na końcu, B deklaruje sumowanie skrótów. Oblicz oba wyniki. Zredaguj krótkie sprawozdanie z zaznaczeniem ich pochodzenia. Ustal, czy z dokumentu B można odtworzyć katalog A bez dodatkowej informacji. Podaj też przykład innego możliwego katalogu pierwotnego zgodnego z dokumentem B. Napisz, których informacji brakuje, by porównać dwa niezależne katalogi, jeżeli nie wiadomo, czy odnoszą się do tych samych kart. Uzasadnij, dlaczego sama rozbieżność końcowych cyfr nie dowodzi wymiany źródła, ale jej nie wyklucza.

## 📚 Źródła i multimedia

- JCGM 100:2008, [GUM, pkt 7.2.6](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?version=1.7#page=38), EN, źródło metrologiczne o zapisie i zachowaniu informacji potrzebnej do dalszych obliczeń.
- [JCGM GUM-6:2020](https://www.bipm.org/documents/20126/2071204/JCGM_GUM_6_2020.pdf/d4e77d99-3870-0908-ff37-c1b6a230a337#page=34), EN, pojęciowy kontekst błędów rachunkowych, nie instrukcja dla laboratoriów medycznych.
- Eric Potma, [Accuracy and Dimensional Analysis, UCI Open](https://ocw.uci.edu/lectures/chem_1p_lec_04_general_chemistry_prep_accuracy__dimensional_analysis.html), USA EN, około 2013, wykład z cyfrodziesiętnym przykładem zaokrąglenia.
- [Cifras significativas, LibreTexts Español](https://espanol.libretexts.org/Bookshelves/Quimica/Qu%C3%ADmica_General/Libro%3A_El_video_libro_de_texto_de_qu%C3%ADmica_general_%28granjero%29/1%3A_Definiciones%2C_Unidades_y_Figuras_Significativas/1.8_Cifras_significativas_%28Video%29), ES, około 2022, materiał dydaktyczny o cyfrach znaczących.
- [Rounding, Significant Figures and Scientific Notation – Example 1](https://www.youtube.com/watch?v=ig0eoF4uDEs), metadane EN, około 2012, dokładny autor i region niepotwierdzone, pomoc matematyczna.

Sprawdzono publiczne strony, tytuły i opisy, bez pełnego odtworzenia i potwierdzania licencji na ponowne użycie. Nie kopiowano grafik, nagrań ani audio. Żaden materiał nie zastępuje zasad przyjętych przez właściwych specjalistów dla danych klinicznych. [Klucz](4_12_praktyka_kolejnosc_zaokraglen_klucz.md) i [samosprawdzenie](4_12_praktyka_kolejnosc_zaokraglen_samosprawdzenie.md) są nieocenianymi dokumentami towarzyszącymi.