# 11.4. Zadanie oceniane: skład panelu i utracona skala w analizie wielocechowej

**Kurs:** Badanie endokrynologiczne, moduł 11, rozdział 11.4 „Nowoczesne biomarkery w diagnostyce endokrynologicznej”. Samodzielna pracownia sprawdza praktyczne rozumienie kompozycyjnych reprezentacji danych, przydatne do krytycznego czytania publikacji o analizach wielocechowych i omicznych. Nie wszystkie takie dane są kompozycyjne; typ reprezentacji trzeba ustalić w konkretnej pracy. Nie dokonujemy oznaczeń biochemicznych, nie tworzymy panelu diagnostycznego, nie wyznaczamy progów ani nie interpretujemy żadnych wyników człowieka. Wszystkie liczby oznaczają wyłącznie wymyślone żetony papierowe, symbole A,B,C lub karty X,Y.

**Czas:** 75 minut. Materiały: arkusz, kartki, prosty kalkulator oraz kolorowe żetony do oznaczenia liter A,B,C. Kolory mają też litery; nie jest konieczne ich rozpoznawanie. Oddaj czytelne obliczenia oraz krótkie noty o zakresie miary. Wersja ze statycznym rysunkiem jest równoważna wersji z H5P. Nie wprowadzamy danych rzeczywistych, nie wykonujemy pomiarów ani nie kontaktujemy się z innymi osobami.

## 📚 Podstawa: wektor, suma, skład i proporcja

Wielocechowe analizy naukowe mogą przedstawiać wartości surowe, wartości po skalowaniu, udział składnika w sumie albo stosunek składników. Te obiekty matematyczne są różne, nawet gdy rysunki wyglądają podobnie. W szczególności gdy wszystkie wartości podzielimy przez ich sumę, otrzymamy kompozycję o sumie 1 (lub 100%). Taka reprezentacja zachowuje relacje względne, lecz nie zachowuje informacji o skali. Analiza danych kompozycyjnych ma odrębną teorię matematyczną rozwijaną przez Aitchisona [1]. Publikacje o danych omicznych i sekwencjonowaniu [2,3] wyjaśniają, dlaczego w niektórych metodach interpretacja wartości względnych jako ilości bezwzględnych jest problematyczna. Nie zakładamy, że każdy pomiar biomarkera w realnych badaniach ma takie właściwości i nie proponujemy metody laboratoryjnej.

W grze A,B,C to trzy rodzaje żetonów. Wektor (a,b,c) opisuje liczbę żetonów każdego rodzaju. Suma T=a+b+c odpowiada liczbie wszystkich żetonów w danym pudełku. Dla T>0 skład to (a/T,b/T,c/T). Po pomnożeniu wszystkich trzech liczb przez dowolną stałą dodatnią skład jest niezmienny. Zapis samego składu nie pozwala odzyskać tej stałej, ponieważ wiele różnych sum daje identyczne udziały. W naszych papierowych danych oryginalne ilości są znane, więc możemy dokładnie wykazać różnicę. Gdy dostępne są tylko udziały, nie odgadujemy źródłowej ilości.

Stosunek dwóch dodatnich składników a/b jest taki sam przed i po zamknięciu do sumy 1, ponieważ (a/T)/(b/T)=a/b. Logarytm stosunku, przykładowo log₂(a/b), zmienia skalę opisu, nie przywraca informacji o ilości bezwzględnej: wartość 0 oznacza a/b=1, wartość 1 oznacza a/b=2, wartość −1 oznacza a/b=1/2. Zachowujemy założenie o dodatniości obu liczb i wspólnym kontekście. Jeśli któraś jest zerem albo brakuje jej w zapisie, logarytm nie może być automatycznie obliczony normalną regułą. W tym zadaniu nie stosujemy dodawania sztucznych stałych ani imputacji.

| Obiekt matematyczny | Co zachowuje w grze | Czego sam nie opisuje |
|---|---|---|
| Wektor liczebności | Liczby żetonów każdego typu i ich sumę | Czy reprezentacja jest porównywalna z innym pomiarem poza grą |
| Skład po podzieleniu przez T | Relacje udziałów we wspólnej sumie | Suma pierwotna i skala |
| Stosunek dwóch składników | Wzajemną relację dwóch liczb | Ilości obu składników oddzielnie |
| Logarytm stosunku | Relację w skali logarytmicznej | Nowe źródło absolutnej skali |
| Brak lub zero | Informację określoną metadanymi | Domyślne ilości nieodnotowanych cech |

## 🔎 Rozwiązany przykład: trzy pudełka

| Pudełko | A | B | C | Suma |
|---|---:|---:|---:|---:|
| P | 10 | 20 | 30 | 60 |
| Q | 20 | 40 | 60 | 120 |
| R | 10 | 40 | 30 | 80 |

W pudełku P udziały wynoszą 1/6,1/3,1/2, czyli około 16,67%,33,33%,50%. W Q każdy składnik podwojono, ale udziały pozostają identyczne. W R liczba A pozostaje 10, C pozostaje 30, tylko B wzrasta do 40. Udziały R wynoszą 12,5%,50%,37,5%. Udział A i C spada mimo niezmienionych ilości. Jeżeli autor widzi wyłącznie wykres procentowy, spadek udziału A nie uzasadnia wniosku o spadku liczby A. Może wynikać ze zmiany innych komponentów reprezentacji. W przykładzie znamy przyczynę wyłącznie dlatego, że podano pierwotne liczby.

Iloraz A/B dla P i Q wynosi 1/2; jego log₂ wynosi −1. W R iloraz wynosi 1/4, log₂=−2. Różnica logarytmów −1 oznacza dwukrotny spadek stosunku A do B, a nie dwukrotny spadek A jako licznika. Iloraz A/C pozostaje 1/3 w każdym pudełku, więc ta konkretna relacja nie zmieniła się mimo zmian udziałów w całości. Nie nazywamy A biologiczną cząsteczką, B wzorcem ani C markerem. To wyłącznie model arytmetyczny pojęć skali i względności.

```mermaid
flowchart LR
 A["Wektor 10,20,30; suma 60"] --> C["Udziały 1/6,1/3,1/2"]
 B["Wektor 20,40,60; suma 120"] --> C
 D["Wektor 10,40,30; suma 80"] --> E["Udziały 1/8,1/2,3/8"]
 A --> F["A/B = 1/2"]
 B --> F
 D --> G["A/B = 1/4"]
 C --> H["Udziały nie kodują sumy"]
```

**Tekst alternatywny:** wektory P=10,20,30 i Q=20,40,60 mają różne sumy, ale identyczne udziały. W R=10,40,30 udział A spada, ponieważ zwiększa się B; A pozostaje 10. Stosunek A/B w P i Q wynosi 1/2, w R 1/4. Rysunki dotyczą papierowych żetonów.

![Trzy pudełka z żetonami, ich suma, skład i dwa stosunki.](../../materialy/11_4_sklad_i_skala.svg)

*Rycina autorska.* [H5P: skład i skala panelu](../../h5p/11_4_sklad_i_skala.h5p) zawiera mapę czterech punktów odkrywania, cztery przełączane plansze, oryginalną animację czterech klatek 1,8 sekundy bez pętli i trzy pytania ze sprzężeniem zwrotnym. Tekst i statyczny rysunek pozostają pełną alternatywą. Import i render Moodle nie zostały uruchomione.

## 🧩 Stanowisko A. Odmienny kierunek ilości i udziału (8 pkt)

W trzech nowych pudełkach liczbę żetonów pokazano przed utratą skali.

| Pudełko | A | B | C |
|---|---:|---:|---:|
| X | 6 | 3 | 1 |
| Y | 8 | 8 | 4 |
| Z | 12 | 6 | 2 |

A1. Wylicz sumy i komplet udziałów A,B,C w każdym pudełku. Podaj je w procentach i sprawdź sumę udziałów. A2. Porównaj X→Y: co stało się z liczbą A i co z udziałem A? Czy kierunek obu zmian jest taki sam? Wyjaśnij na podstawie sumy i poszczególnych składników. A3. Porównaj X→Z: co stało się z każdą liczbą, a co z każdym udziałem? Zaproponuj dwa różne pudełka, których skład jest identyczny ze składem X, lecz suma nie jest ani 10, ani 20. Nie ma potrzeby wymyślania danych rzeczywistych. A4. Redaktor pokazuje dwa paski procentowe X i Z i pisze „w obu pudełkach tyle samo A, B i C”. Popraw to zdanie tak, aby dotyczyło tylko tego, co odczytać z pasków. Gdyby dodatkowo podano sumy, jakie informacje można odzyskać w tej grze?

## 🔢 Stanowisko B. Logarytm stosunku i wybór dwóch składników (6 pkt)

Otrzymujesz nową tabelę. Wszystkie wartości są dodatnie, wyrażone w żetonach. Logarytm ma podstawę 2 i można go obliczać bez kalkulatora dla podanych ilorazów.

| Pudełko | A | B | C |
|---|---:|---:|---:|
| U | 4 | 2 | 4 |
| V | 8 | 4 | 12 |
| W | 8 | 16 | 12 |

B1. Oblicz A/B oraz log₂(A/B) w każdym pudełku, porównaj U→V i V→W. Podaj, co rzeczywiście oznacza zmiana logarytmu o dwa w dół. B2. Oblicz A/C we wszystkich pudełkach. Wyjaśnij, dlaczego utrzymywanie się A/B w U i V nie oznacza, że wszystkie relacje pozostają niezmienione. B3. Usuń C z kopii tabeli U i V, ponownie przelicz udziały w dwuelementowej kompozycji A,B. Porównaj ilorazy A/B przed i po usunięciu C. Wskaż, która własność zależy od pełnej sumy i która jest niezależna od odłożenia C. Nie twierdź, że usunięcie cechy jest obojętne dla dowolnej miary statystycznej.

## 🗂️ Stanowisko C. Dwa różne panele, dwie umowne sumy (6 pkt)

Redakcja wytworzyła dwa niezależne panele papierowych żetonów dla tych samych etykiet wierszy T1 i T2. Pierwszy panel zawiera A,B,C i ma własne jednostki zliczania; drugi panel D,E ma odrębną jednostkę. W tej grze wiemy, że skalowanie całego pierwszego panelu pomiędzy T1 i T2 jest czysto konwencjonalne, nie opisuje zmiany składu. Nie łączy się jednostek paneli w rzeczywistej analizie bez uzasadnienia.

| Wiersz | A | B | C | D | E |
|---|---:|---:|---:|---:|---:|
| T1 | 20 | 30 | 50 | 2 | 8 |
| T2 | 40 | 60 | 100 | 2 | 8 |

C1. Oblicz skład wewnątrz panelu A,B,C oddzielnie dla T1 i T2; potem skład D,E. Czy w którejś grupie zmienił się udział którejkolwiek cechy? C2. Redaktor podzielił wszystkie pięć liczb przez ich wspólną sumę, mimo odrębnych jednostek. Oblicz wyłącznie jako demonstrację arytmetyczną wspólną sumę w obu wierszach i udział D w takiej błędnie opisanej konstrukcji. Dlaczego pozorna zmiana udziału D nie wynika ze zmiany panelu D,E? Nie proponuj wykorzystywania takiego wspólnego mianownika. C3. W notatce do redaktora wskaż, dlaczego panel, jednostka, zakres cech oraz zastosowane skalowanie muszą być jawne. Czy można z proporcji w dwóch niezależnych panelach automatycznie wyprowadzić stosunek bezwzględnych wartości A/D? Wyjaśnij, jakiego dodatkowego odniesienia brakuje w tym sztucznym modelu.

## ⚠️ Stanowisko D. Trzy różne znaczenia pustego miejsca (4 pkt)

W archiwum są cztery rekordy:

| Rekord | A | B | C | Metadane |
|---|---:|---:|---:|---|
| T3 | 6 | 0 | 4 | B jest rzeczywistym zerem papierowego zliczenia |
| T4 | 6 | — | 4 | B nie zapisano |
| T5 | 0 | 0 | 0 | Pudełko bez żetonów |
| T6 | 6 | 3 | — | C nie należało do zakresu drugiego spisu |

Dla T3 oblicz skład A,B,C; wskaż, czy można obliczyć log₂(A/B). Dla T4, T5, T6 zaznacz, jakiego typu informacja jest niedostępna i dlaczego nie wolno wypełniać wszystkich pustych pól zerem. Jeżeli w T6 da się obliczyć skład tylko A,B, jasno nazwij zakres. Stwórz zwięzły nagłówek dla tabeli, który nie miesza braku zapisu ze stwierdzoną nieobecnością. Nie dopisuj pseudoliczb i nie wyciągaj wniosków o realnych biomarkerach.

## ✅ Oddanie i ocena

Łącznie 24 pkt według oddzielnego klucza. Odpowiedź powinna podać wartości wyjściowe, transformację i właściwe pytanie do każdej liczby. Nie punktujemy prób przypisywania żetonom znaczenia klinicznego. Uczestnik ma uzasadnić, co wnioskuje z reprezentacji i jakich informacji mu brakuje. Wniosek metodologiczny dotyczący zakresu to nie wniosek o znaczeniu konkretnego biologicznego markera.

## 🌍 Źródła i publiczne multimedia

1. John Aitchison, *The Statistical Analysis of Compositional Data*, Journal of the Royal Statistical Society B, 1982;44:139–160. [DOI](https://doi.org/10.1111/j.2517-6161.1982.tb01195.x). Podstawy kompozycyjnego ujęcia i relacji.
2. Quinn TP i wsp., *A field guide for the compositional analysis of any-omics data*, 2019. [Pełny tekst](https://pmc.ncbi.nlm.nih.gov/articles/PMC6755255/). Metodyczne omówienie względnych reprezentacji, nie instrukcja oznaczenia.
3. Gloor GB i wsp., *Microbiome Datasets Are Compositional: And This Is Not Optional*, 2017. [Publikacja](https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2017.02224/full). Przykłady z innego obszaru badań służą wyłącznie ilustracji różnicy reprezentacji.

| Publiczny materiał | Autor, data, język/region | Cel i zastrzeżenia |
|---|---|---|
| [PAPER CLIPS: Multi-omics Compositional Data Analysis (Part 1/2)](https://www.youtube.com/watch?v=fQPCeV4MUe4) | Thomas P. Quinn, 02.02.2021, EN/międzynarodowy | Odrębne kompozycje; tylko link, licencja niepotwierdzona. |
| [StatGeoChem session 1 intro CODA](https://www.youtube.com/watch?v=WQ29fPfOngA) | Jef Karel Caers, 21.01.2018, EN/kurs GS240 | Wprowadzenie do danych kompozycyjnych z innej dziedziny; tylko link, licencja niepotwierdzona. |
| [Coda-Day 2021 — Variable selection in microbiome compositional data analysis](https://www.youtube.com/watch?v=0B1gSaiuKyA) | Luz Calle, Toulouse School of Economics, 28.06.2021, EN/Francja | Dodatkowy kontekst metodologiczny; tylko link, nie kopiujemy grafiki ani nagrania. Licencja niepotwierdzona. |

Zweryfikowano metadane publiczne 26.12.2026; nagrań nie odtwarzano. Publiczny dostęp nie jest otwartą licencją na powielanie. Grafiki i zadania są autorskie, bez kopiowania cudzych obrazów i dźwięku. Materiał do niezależnej recenzji dydaktycznej i statystycznej.
