# 5.1. Zadanie oceniane: liczba źródłowa i jej kod logarytmiczny

## 🎯 Cel dydaktyczny

W rozdziale 5.1 programu kursu wymieniono różne rodzaje wielkości i skal. To odrębne zadanie sprawdza jedynie elementarną kompetencję matematyczną: odczytywanie i porównywanie liczby dodatniej, jej logarytmu oraz informacji zapisanej w opisanym kodzie. Nie ćwiczymy obliczeń pH, stężeń, parametrów gazu, fizjologii, kompensacji, rzeczywistej oceny wyników ani żadnych czynności medycznych. Nie wolno przenosić liczbowych przykładów na sytuacje kliniczne. Wszystkie dane to fikcyjne, bezwymiarowe indeksy papierowych kart wystawy. Używamy podstawy 3 oraz 2 wyłącznie dlatego, że umożliwiają prosty rachunek na potęgach bez kalkulatora. Nie odpowiadają skali żadnego rzeczywistego badania w tym kursie.

Zadanie polega na uzasadnieniu odpowiedzi, nie tylko odczytaniu jednej liczby. Przed rozpoczęciem zapoznaj się z pojęciami, a następnie rozwiąż sześć stacji. Do każdej dołącz rachunek, wyjaśnienie rodzaju porównania oraz krótką uwagę dotyczącą granicy wniosku. Osobny klucz i rubryka odnoszą się wyłącznie do tego fikcyjnego zadania, nie do uprawnień, certyfikacji lub wiedzy klinicznej.

## 📖 Słownik matematyczny

Papierowy katalog może zapisywać umowny dodatni indeks X za pomocą etykiety L = log₃(X). Czytamy to jako: „L jest wykładnikiem potęgi trójki, której wartość wynosi X”. Odwrotność to X = 3ᴸ. Dla X = 27 odczytujemy L = 3, ponieważ 3·3·3 = 27. Dla X = 1 etykieta L wynosi zero, ponieważ każda dodatnia podstawa podniesiona do zera daje jeden. Zero na tej etykiecie nie oznacza zera liczby źródłowej.

Katalog może stosować też logarytm przy innej podstawie, np. L₂ = log₂(X). Przykładowo etykieta L₂ = 3 oznacza X = 8, a L₃ = 3 oznacza X = 27. Sam zapis cyfry „3” bez identyfikacji podstawy i rodzaju kodu jest więc niewystarczający do odzyskania wartości. W naszym modelu podstawa jest zawsze podawana, poza zadaniami, w których świadomie sprawdzamy skutki braku tej informacji. Nie mieszamy jej z jednostką fizyczną ani wynikiem pomiarowym.

| X: umowna liczba źródłowa | L₃: etykieta |
|---:|---:|
| 1/9 | −2 |
| 1/3 | −1 |
| 1 | 0 |
| 3 | 1 |
| 9 | 2 |
| 27 | 3 |
| 81 | 4 |

Liczba źródłowa musi być dodatnia, aby jej logarytm był określony jako liczba rzeczywista. Jeśli X = 0, to nie istnieje rzeczywisty L spełniający 3ᴸ=0. Jeżeli X jest ujemne, również nie możemy odtworzyć go w tej umowie. Ujemna etykieta L jest natomiast jak najbardziej dopuszczalna; oznacza dodatnią liczbę mniejszą od jedności. To ważne rozróżnienie między własnością etykiety a jej argumentem. Brak danych nie jest ani zerem, ani niepoprawnym argumentem znanej funkcji. Znak zapytania informuje tylko, że odpowiedniej wartości nie przekazano.

Kiedy porównujemy dwie dodatnie liczby o wspólnej podstawie, różnica etykiet odpowiada logarytmowi ich ilorazu: log₃(Y)−log₃(X)=log₃(Y/X). Przyrost etykiety o 1 oznacza trzykrotność wartości źródłowej. Nie jest to przyrost o trzy jednostki źródłowe. Podobnie suma etykiet odpowiada iloczynowi dodatnich wartości, a nie ich sumie. Nie wolno utożsamiać średniej etykiet ze średnią arytmetyczną wartości źródłowych: przekształcenie jest nieliniowe. Jeżeli potrzebujemy średniej arytmetycznej X, najpierw odzyskujemy X. Średnia etykiet opisuje inną operację matematyczną; dla dwóch wpisów po odwróceniu daje średnią geometryczną. Wszystkie te zależności dotyczą abstrakcyjnych dodatnich liczb.

![Cztery etapy kodowania: dodatnia liczba, podstawa, wykładnik, odwrotność](../../materialy/5_1_kod_logarytmiczny.svg)

```mermaid
flowchart TD
 A["Dodatni indeks X"] --> B["Ustal podstawę b"]
 B --> C["L = logarytm przy podstawie b"]
 C --> D["Odzysk: X = b do potęgi L"]
```

Alternatywa: najpierw odczytaj dodatnią wartość i podstawę kodu, potem zapisz wykładnik. Aby odzyskać pierwotną liczbę, podnieś tę samą podstawę do zapisanego wykładnika. Bez podstawy nie odzyskasz jednoznacznego X. [Ćwiczenie H5P](../../h5p/5_1_kod_logarytmiczny.h5p) przedstawia cztery zobrazowane fazy, krótki materiał animowany bez dźwięku i zadania z odpowiedziami. Nie ma obowiązku oglądania animacji; wersja tekstowa jest kompletna.

## 📝 Przykład rozwiązany krok po kroku

Archiwista fikcyjnej wystawy koduje karty K, M, N i O przy wspólnej podstawie 3. Zapis źródłowy to 3, 9, 27, 81. Etykiety wynoszą odpowiednio 1, 2, 3, 4. Rozważmy pary K→M i N→O. W obu parach etykieta wzrasta o jeden. Pierwsza zmiana w liczbach źródłowych wynosi 9−3=6, druga 81−27=54. Iloraz końca do początku w obu parach wynosi 3.

Teraz archiwista otrzymuje samą etykietę L₃=−1. Odtwarza X=3⁻¹=1/3. Nie jest to wartość ujemna. Inny dokument podaje etykietę L₂=−1, co oznacza X=1/2. Obie etykiety mają tę samą liczbę i znak, ale inną podstawę. Nie oznaczają równych wartości źródłowych. W zapisie końcowym należy zachować razem liczbę, podstawę i rodzaj reprezentacji.

Jeżeli ktoś skopiuje wyłącznie etykiety K i M jako 1 oraz 2 i następnie doda je, otrzyma 3. Odwrotność daje 27, czyli 3·9, nie 3+9=12. Suma logarytmów ma zatem inne znaczenie niż suma pierwotnych indeksów. To nie jest pomyłka matematyczna, dopóki prawidłowo nazwano operację. Błędem jest nazwanie jej sumą źródłową. Rozwiązanie pokazuje, dlaczego poprawny rachunek wymaga jednoznacznej legendy.

## 🧩 Sześć stacji ocenianych

Wykorzystuj tylko kartki i podane fikcyjne liczby. W każdym zadaniu wykonaj konkretne obliczenia oraz uzasadnij wynik. Nie zastępuj nieznanych wartości domyślną podstawą ani zerem.

### Stacja 1. Dwie strony kodu

Przy grubo oznaczonej podstawie 3 otrzymujesz karty A–F o wartościach źródłowych 1/27, 1/3, 1, 9, 27, 243. Zapisz odpowiadające im etykiety. Przy każdej wskaż działanie odwrotne, które potwierdza odzysk liczby wejściowej. Następnie oddziel karty o ujemnej wartości etykiety od tych, które mają ujemną wartość źródłową. Ile kart jest w każdej kategorii? Zapisz, dlaczego liczba etykiety 0 nie oznacza braku informacji. 

W rozszerzeniu kolega pokazuje kartkę z L₃=−4, bez X. Odtwórz X bez używania kalkulatora. Zaznacz, że do odtworzenia konieczne było zachowanie podstawy 3. Nie przypisuj liczb do żadnego fizycznego parametru.

### Stacja 2. Jedna różnica etykiet

Zestaw B zawiera pary P: X=1, Y=9; Q: X=3, Y=27; R: X=9, Y=81. Dla każdej oblicz etykiety, różnicę etykiet, różnicę źródłową oraz iloraz Y/X. Porównaj wszystkie trzy rodzaje porównań. Napisz, które z nich są tutaj identyczne, a które różne. 

Utwórz jeszcze jedną parę o ułamkowym dodatnim X i tym samym przyroście etykiety. Sprawdź, czy wzorzec zachowuje się zgodnie z równaniem, bez zaokrąglania. Wyjaśnij różnicę pomiędzy zapisem „przyrost kodu o 2” i „przyrost źródła o 2”. Odpowiedź powinna odnosić się do własności kodowania, nie do oceny jakichkolwiek zmian biologicznych.

### Stacja 3. Podstawa i nierozstrzygnięta etykieta

W katalogu C zapisano cztery etykiety:

| Karta | Podstawa | Etykieta |
|---|---:|---:|
| C1 | 3 | 4 |
| C2 | 2 | 4 |
| C3 | 3 | 2 |
| C4 | ? | 4 |

Odtwórz trzy liczby, których podstawę podano. Uporządkuj je rosnąco według X. Czy porządek według samych etykiet jest identyczny? Podaj dwie możliwe wartości źródłowe C4 przy odmiennych podstawach. Nie wybieraj ich jako potwierdzonego odtworzenia. Następnie pokaż co najmniej dwa różne kody tej samej dodatniej liczby X=16, używając podstaw 2 i 4. Wyjaśnij, dlaczego sam kształt cyfry na etykiecie nie określa pełnego znaczenia kodu.

### Stacja 4. Wartość zerowa, brak i liczba ujemna

W papierowym katalogu D zapis źródłowy zawiera wartości 0, 1/9, −3, 1, 9 i ?. Dla każdego wpisu wskaż, czy można utworzyć rzeczywistą etykietę L₃. Oblicz etykiety, jeśli są określone. Jeżeli X=0 lub jest ujemne, napisz, dlaczego ten model go nie obejmuje, bez zastępowania liczby arbitralnym dodatnim argumentem. W przypadku znaku zapytania nazwij brak informacji. 

Kolega przypisuje wszystkim trzem problematycznym pozycjom kod 0. Wyjaśnij, jaki rzeczywisty indeks odtworzyłaby osoba otrzymująca taki zapis, i dlaczego nie jest to rozwiązanie. Zaproponuj zestaw trzech odmiennych etykiet tekstowych, które zachowują różnicę pomiędzy zerem wejściowym, liczbą ujemną i brakiem danych, nie podsuwając fikcyjnych wartości.

### Stacja 5. Dwie operacje na kodzie

Karty E1 i E2 mają L₃=1 i L₃=3. Odtwórz X1 i X2. Oblicz sumę etykiet i odwróć kod. Następnie oblicz sumę źródłową i porównaj obydwa rezultaty. Powtórz ćwiczenie dla średnich: najpierw policz średnią etykiet i jej odwrotność, następnie średnią arytmetyczną źródeł. 

Zapisz, w jakim szczególnym przypadku średnie obu reprezentacji mogą dać identyczną liczbę po odwróceniu. Zweryfikuj własny przykład dwóch równych dodatnich wartości. Opisz różnicę między obliczeniem średniej na skali etykiet oraz średniej arytmetycznej źródeł. Nie używaj tych operacji do jakichkolwiek danych rzeczywistych.

### Stacja 6. Skrócony zapis katalogu

Katalog F opisuje dwie pary: U→V wzrost kodu o 1 przy podstawie 3; W→Z wzrost kodu o 1 przy podstawie 2. Nie zachowano początkowych kodów ani wartości. Wypisz wszystko, co można powiedzieć o końcach względem początków. Podaj po dwa różne przykłady zgodne z każdą parą. Czy można odzyskać dokładną różnicę wartości źródłowych? 

Następnie zmień założenie: odnalazł się pierwotny kod U równy −1, przy zapisanej wcześniej podstawie 3. Odtwórz U oraz V. Czy pozwala to odzyskać W oraz Z? Sformułuj końcowy raport z dwiema częściami: faktycznie wyznaczona para i para opisana wyłącznie zależnością. Wypowiedź ma zachować odmienność podstaw i zakres wiedzy.

## 📚 Źródła i materiały uzupełniające

- OpenStax, [Algebra and Trigonometry 2e, 6.3 Logarithmic Functions](https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-3-logarithmic-functions), EN, 2021: definicja logarytmu, dziedzina i odwrotność.
- OpenStax, [Intermediate Algebra, 10 Key Concepts](https://openstax.org/books/intermediate-algebra/pages/10-key-concepts), EN, 2017: własności iloczynu i ilorazu w logarytmach. W ćwiczeniu nie wykorzystujemy zastosowań klinicznych.
- Khan Academy, [Introduction to logarithm properties](https://www.youtube.com/watch?v=PupNgv49_WY), USA, EN, publikacja ok. 2007, dokładny dzień niepotwierdzony; wprowadzenie pojęciowe.
- KhanAcademyCzech, [Logaritmy – úvod](https://www.youtube.com/watch?v=_-RosPdF2-0), Czechy, CZ, 06.08.2020; wersja czeskojęzyczna materiału o wykładnikach i logarytmach.
- Prof. José Neville Díaz Caraballo, Universidad de Puerto Rico en Aguadilla, [Funciones Logarítmicas – Definición, Propiedades y Gráficas Pt. I](https://www.youtube.com/watch?v=JlK5HO9wIW8), Portoryko, ES/EN, 11.09.2020; podstawy logarytmów. Autor wskazuje korektę przykładu w metadanych; nie rekonstruujemy jego nagrania.

Odnośniki i ich publiczne metadane sprawdzono 27.12.2026. Nie potwierdzono odtwarzania, dostępności regionalnej, napisów ani licencji otwartej. Nie kopiowano materiałów, rysunek i animacja są autorskie. Nie testowano H5P w działającym Moodle.