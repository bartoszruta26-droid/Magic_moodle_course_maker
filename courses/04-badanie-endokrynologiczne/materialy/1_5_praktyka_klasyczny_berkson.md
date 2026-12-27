# 1.5. Dwa kierunki modelowania odchylenia: błąd klasyczny i model Berksona

**Kurs badania endokrynologicznego, moduł 1, temat 1.5.** Niezależny, nieoceniany pakiet formujący, bez progu. Powiązanie programowe: rozumienie sposobu powstania danych i ich interpretacji w różnych modelach statystycznych. Wszystkie dane są zamkniętymi, fikcyjnymi tabelami numerów papierowych eksponatów. Nie są wynikami rzeczywistych pomiarów, danymi medycznymi, wartościami referencyjnymi, parametrami urządzeń ani informacją o osobach. Nie wykonujemy badań lub pomiarów, nie kalibrujemy urządzeń, nie wyznaczamy zaleceń czy klinicznych progów. Nie estymujemy wpływu błędów na rzeczywiste wyniki.

## 🎯 Cele i plan

Po wykonaniu stacji odróżnisz dwa kierunki założenia o odchyleniu: zapis X odchylający się od bazowej wartości B i bazowa wartość B odchylająca się od przypisanej etykiety X. Rozpoznasz, w której kolumnie grupujemy karty, żeby sprawdzić średnią odchyleń w modelu. Dowiesz się, dlaczego proste przekształcenie równania nie przenosi automatycznie założeń statystycznych z jednego kierunku na drugi. Rozróżnisz średnią zerową od silniejszego wymogu takiego samego rozkładu odchyleń w każdej grupie. Nie jest to ćwiczenie regresji ku średniej po wyborze skrajnych odczytów, estymacji średnich populacji ani matematycznej korekcji wyników. Pracujemy na pełnych, zamkniętych tabelach i analizujemy ich konstrukcję.

Plan 155 minut: 20 minut teorii, 15 minut przykład rozwiązany, pięć stacji odpowiednio 20, 20, 25, 25 i 20 minut, 10 minut samosprawdzenia. Przygotuj papier i ołówek. Nie potrzebujesz żadnych dodatkowych danych, sprzętu ani programu. Zapisuj za każdym razem kolumnę grupowania, znak odchylenia i odpowiedź warunkową. Jeżeli jakaś grupa nie występuje w katalogu, nie przypisuj jej średniej zero.

## 📖 Pojęcia: ta sama różnica liczb, odmienna konstrukcja

W statystyce modele błędu klasycznego i typu Berksona różnią się między innymi kierunkiem warunkowania. W podstawowym addytywnym modelu klasycznym zapis obarczony odchyleniem jest sumą wartości bazowej i składnika losowego, przy czym w typowej specyfikacji składnik ma średnią zero i jest niezależny od wartości bazowej. W podstawowym modelu Berksona wartość bazowa odchyla się od przypisanej wartości odniesienia, a składnik błędu jest przy odpowiednich założeniach niezależny od wartości przypisanej. W obu przypadkach można zapisać algebraiczną różnicę między dwiema liczbami, lecz założenia dotyczą innych grup. Rozróżnienie jest szeroko opisane w literaturze metodologicznej dotyczącej pomiaru, między innymi w kursie statystyki McGill University i wykładach University of Michigan.

Na potrzeby zadania przyjmujemy:

- B — wartość bazowa fikcyjnego papierowego eksponatu, podana w pełnej tabeli.
- X — przypisana lub zapisana etykieta liczbowa, również podana.
- E — różnica X − B (kierunek zapisu względem bazy).
- F — różnica B − X (kierunek bazy względem zapisu).

E i F mają przeciwne znaki, więc zawsze F = −E. Jest to tożsamość algebraiczna. Nie wynika z niej jednak, że jeśli E jest symetryczne wokół zera w każdej grupie wyznaczonej przez B, to F będzie symetryczne wokół zera w każdej grupie wyznaczonej przez X. Zmiana kolumny grupowania oznacza zmianę warunku. W skończonym katalogu można obliczyć średnie odchyleń warunkowo dla każdej dokładnej wartości danej kolumny, a także ich częstości w grupach. Nie utożsamiamy wyników tych skończonych ćwiczeń z empirycznym potwierdzeniem rzeczywistego mechanizmu.

| Nazwa modelu | Postać równania | Względem czego ustalono założenie o odchyleniu? |
|---|---|---|
| klasyczny | X = B + E | określone B |
| Berksona | B = X + F | określone X |

W naszym uproszczonym modelu dyskretnym każda karta ma tę samą wagę, o ile nie podano innego założenia. Niezależność rozumiemy w pełnym katalogu jako taki sam rozkład odchyleń w każdej grupie o dodatniej liczebności. Średnia warunkowa zero jest własnością słabszą. Jeśli w jednej grupie odchylenia mają zakres od −1 do 1 i średnią zero, a w drugiej od −3 do 3 i średnią zero, to średnie są zgodne, ale rozkłady różne. W ćwiczeniu oznacza to, że nie spełniono silniejszej wersji założenia o niezależności, choć własność zerowej średniej jest zachowana. Nie szukamy metod estymacji rozkładu ze skończonej losowej próby; autor podaje pełne tabele jako deklarowane modele.

## 🧩 Mapa rozumowania

![Schemat dwóch kierunków: grupowanie według B i według X](../assets/1_5_praktyka_klasyczny_berkson.svg)

*Rysunek 1. Autorska ilustracja formalnego kierunku odchylenia, nie schemat urządzenia albo badania.*

```mermaid
flowchart TD
 A["Jawna tabela B/X"] --> C["Klasyczny: grupy B"]
 A --> D["Berksona: grupy X"]
 C --> E["E = X − B"]
 D --> F["F = B − X"]
 E --> G["Sprawdź rozkład w każdej grupie B"]
 F --> H["Sprawdź rozkład w każdej grupie X"]
 G --> I["Nie odwracaj założeń przez samą algebrę"]
 H --> I
```

Alternatywa tekstowa: ustal bazę oraz etykietę; wybierz kolumnę grupowania odpowiadającą modelowi; oblicz odchylenie w odpowiednim kierunku; osobno porównaj warunkowe średnie i pełne listy odchyleń. Jeżeli zmieniasz kierunek, zmieniasz pytanie statystyczne.

## 🔎 Rozwiązany przykład

Katalog A zawiera cztery równoważne karty. Pary (B,X) to (10,9), (10,11), (20,19), (20,21). Dla ustalonego B = 10 mamy E −1 oraz 1, dla B = 20 także −1 oraz 1. Średnie E w obydwu grupach są zerowe, rozkłady takie same. Tę właściwość ma zdefiniowany pełny katalog klasycznego typu. Jeśli teraz grupujemy według X, powstają cztery jednoelementowe grupy: X = 9, 11, 19, 21. Ich F wynoszą kolejno 1, −1, 1, −1. Żadna z tych średnich warunkowych nie jest zerowa. Pełna średnia F jest zerowa, lecz nie wystarcza do wykazania warunkowej własności dla każdej grupy.

Katalog B jest zbudowany inaczej: pary (B,X) to (9,10), (11,10), (19,20), (21,20). Dla ustalonego X = 10 oraz X = 20 odchylenia F mają w obu grupach wartości −1 oraz 1. Średnie zerują się w każdej grupie X i rozkłady są takie same. Natomiast grupowanie według B tworzy cztery jednoelementowe grupy z E odpowiednio 1, −1, 1 i −1. Oba katalogi zawierają tyle samo kart i taki sam zestaw bezwzględnych odchyleń. Różnią się tym, który warunek odchylenia zachodzi. Nie można wyznaczyć typu modelu na podstawie samego zakresu różnic.

## ✍️ Stacja 1. Dwie tabele i przeciwne różnice

Oto katalog C. Wszystkie karty mają równą wagę.

| ID | B | X |
|---|---:|---:|
| C1 | 8 | 6 |
| C2 | 8 | 8 |
| C3 | 8 | 10 |
| C4 | 12 | 10 |
| C5 | 12 | 12 |
| C6 | 12 | 14 |

Dopisz E i F dla każdego wiersza. Grupuj według B i oblicz średnią E w każdej grupie. Porównaj obie listy wartości E oraz ich częstości. Następnie grupuj według X i oblicz F w każdej grupie. W której grupie X średnia F jest zerowa, mimo że grupa ma dwa różne B? Które grupy nie spełniają warunku typu Berksona? Oblicz pełne średnie E i F dla sześciu kart i wyjaśnij, dlaczego obie mogą wynosić zero także wtedy, gdy część średnich warunkowych nie jest zerowa.

Na koniec sporządź dwa krótkie sprawozdania w tych samych czterech polach: grupa, lista, średnia, status własności. Zaznacz, że zmiana kierunku nie oznacza zmiany pierwotnych wartości. Wszystkie obliczenia są oparte na tych samych kartach, lecz kryteria grupowania są inne.

## ✍️ Stacja 2. Przypisana wartość i odmienna grupa odniesienia

Katalog D składa się z sześciu kart:

| ID | B | X |
|---|---:|---:|
| D1 | 6 | 8 |
| D2 | 8 | 8 |
| D3 | 10 | 8 |
| D4 | 10 | 12 |
| D5 | 12 | 12 |
| D6 | 14 | 12 |

Powtórz obliczenia stacji pierwszej, rozpoczynając tym razem od grup według X i odchyleń F. Zauważ, że D1 i D3 mają różne wartości B, lecz obie karty mają identyczną etykietę X. W modelu D wartość przypisana jest stała dla pewnej grupy, a niekoniecznie dla konkretnego eksponatu. Następnie grupuj według B, wypisz E i oblicz średnie.

Porównaj katalogi C i D. Ustal, czy mają identyczne pełne listy bezwzględnych odchyleń i identyczną pełną średnią różnicy. Czy obydwie własności wystarczają do przypisania tej samej nazwy modelu? Podaj konkretną grupę, która pokazuje odmienność warunkowania. Opis D odnosi się do wartości przypisanych w zamkniętej tabeli, a nie do niedokładności rzeczywistego urządzenia.

## ✍️ Stacja 3. Średnia zero, różne rozkłady

Katalog E zawiera następujące pary (B,X): (5,4), (5,6), (15,12), (15,18). Oblicz E w grupach B oraz ich średnie. Czy w obu grupach częstotliwości wartości odchyleń są identyczne? Zapisz jawnie rozkład dla grupy B = 5 i B = 15, korzystając z dwóch równoważnych kart w każdej. Jeżeli niektóre wartości w jednej grupie nie występują w drugiej, wpisz przy nich częstość zero. Ustal, czy pełna niezależność E od B w tym katalogu zachodzi według naszej dyskretnej definicji, mimo zerowych średnich warunkowych.

Następnie katalog F ma pary (B,X): (4,5), (6,5), (12,15), (18,15). Wykonaj analogiczne obliczenia dla F w grupach X. W którym z dwóch katalogów odpowiedni warunek o zerowej średniej zachodzi, ale silniejszy warunek równości rozkładów nie? Podaj pełne listy rozkładów, zamiast używać wyłącznie określenia „błąd jest zerowy”. Średnia zero nie oznacza, że każdy wiersz ma odchylenie zero. Zapisz poprawioną wersję tego zdania.

## ✍️ Stacja 4. Wspólny przypadek brzegowy i brak danych

Katalog G zawiera trzy karty o parach (1,1), (2,2), (3,3). Wypisz oba kierunki odchylenia i odpowiednie grupy. Czy pełne tabele warunkowych rozkładów są takie same? Czy w tej szczególnej konstrukcji oba typy formalnych własności zachodzą jednocześnie? Uzasadnij bez przypisywania jakiegokolwiek mechanizmu. Kiedy nie występuje ani jedno odchylenie, nigdy nie można wybrać między procesami tworzenia danych na podstawie samych różnic. Notatka o pochodzeniu zapisu mogłaby wprowadzić dodatkową informację, lecz tej informacji w G nie podano.

W katalogu H zdefiniowano pełną grupę B = 10 składającą się z dwóch kart X = 9 i 11. Drugą grupę B = 20 zapowiedziano w nagłówku, ale brak jakiegokolwiek wiersza. Zapisz średnią E dla pierwszej grupy. W drugiej grupie wpisz „brak danych”, nie zero. Następnie rozważ H2, w którym jawnie dopisano pary (20,19) i (20,21). Porównaj statusy, zachowując odrębne wersje katalogu. Zapisz, które własności wykazałeś dla wcześniejszej wersji i które dopiero dla uzupełnionej. Nie ogłaszaj, że brak odchylenia i brak informacji są równoznaczne.

## ✍️ Stacja 5. Raport z dwóch możliwych kierunków

Katalog J zawiera cztery pary (B,X): (10,8), (10,12), (12,10), (12,14), wszystkie o tej samej wadze. Opis pierwszej tabeli ma nagłówek „Baza i zmienny zapis”, a opis drugiej kopii tych samych par „Etykieta i zmienna baza”. Sprawdź najpierw, czy grupowanie po B daje zgodne rozkłady E, a następnie czy grupowanie po X daje zerowe średnie F. Nagłówek drugiego opisu sam nie zmienia danych. Wyjaśnij, jaką informację o kierunku modelowania naprawdę ustalają warunkowe własności w katalogu, a czego nagłówek nie może zagwarantować.

Przygotuj trzyzdaniową notę: pierwsze zdanie odnosi się do jawnego równania X = B + E; drugie odnosi się do możliwości przekształcenia B = X − E i wyjaśnia, dlaczego nie przenosi ono własności warunkowych; trzecie podaje ograniczenie: rozróżnienie dotyczy formalnego opisu fikcyjnych danych, a nie rzeczywistego błędu pomiarowego. Na zakończenie narysuj strzałkę od grupy B do odchylenia w jednym wariancie i od grupy X do odchylenia w drugim. Podpisz strzałki jako „warunek grupowania”, nie jako przyczyna. Nie szacujemy wpływu błędu, nachylenia regresji ani skutków medycznych.

## 🖥️ Materiały i źródła

[H5P](../h5p/1_5_praktyka_klasyczny_berkson.h5p): cztery pola z hotspotami, cztery fazy suwaka, własny czteroklatkowy GIF odtwarzany jednokrotnie, trzy pytania i feedback. Pełna alternatywa tekstowa w pakiecie oraz powyżej, bez oglądania animacji. Sprawdzono statycznie zgodność z lokalnym wzorcem, bez renderu lub importu do Moodle. [Osobny klucz](1_5_praktyka_klasyczny_berkson_klucz.md), [12 pytań GIFT](1_5_praktyka_klasyczny_berkson.gift) z odpowiedziami i uzasadnieniami, statyczna kontrola bez importu.

- McGill University, [The Quality of Measurements and the Effects of Measurement Error, BIOS601](https://jhanley.biostat.mcgill.ca/bios601/hw_measurement2021.pdf), Kanada, EN, 2021. Odróżnienie klasycznego i Berksona, tylko definicje modelu.
- University of Michigan, [Specification Errors, Measurement Errors, Confounding](https://dept.stat.lsa.umich.edu/~kshedden/Courses/Regression_Notes/specification_confounding.pdf), USA, EN, materiał kursowy. Nie przenosimy przykładów rzeczywistych ani procedur statystycznej korekcji.
- National University of Kaohsiung, [Effects of Measurement Errors](https://www.stat.nuk.edu.tw/hsuhl/course/103_1/LR/Hsuhl_LRClass_Chap4.pdf), Tajwan, EN, materiały dydaktyczne. Definicje i założenia, nie wyniki z naszych kart.

Publiczne multimedia, metadane zweryfikowane 27.12.2026 bez odtwarzania i bez kopiowania. Licencje audiowizualne i zgody na dalsze wykorzystanie niepotwierdzone. Odsyłamy wyłącznie do terminologii, nie stosujemy przedstawianych metod.

- [Minimum distance model checking in Berkson measurement error models with validation data](https://www.youtube.com/watch?v=1c-3VrpHeVw), Indian Institute of Management Ahmedabad, wykład Hira Koul, India/USA, EN, 20.03.2019. Zaawansowany kontekst metodologiczny, nie zadanie do wykonywania.
- [Errores de medición](https://www.youtube.com/watch?v=iXJDPTnn3c0), ES, około 2019, autor indywidualny i kraj niepotwierdzone. Szersze tło terminologii błędu, nie bezpośrednio Berksona.
- [Teoría de Errores en la Mediciones](https://www.youtube.com/watch?v=T_lAJPFCCbE), ES, około 2020, autor i kraj niepotwierdzone. Szersze pojęcia średniej i odchylenia; żadnych rzeczywistych ćwiczeń pomiarowych.

Wszystkie tabele i grafiki są autorskie; nie wykorzystano zewnętrznych nagrań ani rzeczywistych danych. Materiał do recenzji dydaktycznej.
