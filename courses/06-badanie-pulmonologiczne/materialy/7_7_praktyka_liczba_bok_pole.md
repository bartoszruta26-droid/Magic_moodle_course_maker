# 7.7. Praktyka samodzielna: rozkład wielkości, liczba i pole symboli

**Moduł 7 – najważniejsze grupy chorób pulmonologicznych; temat 7.7 – choroby zawodowe i środowiskowe, kontekst ogólnego czytania informacji o cząstkach.** Materiał odrębny, nieoceniany, do samodzielnego przećwiczenia. Przewidywany czas: 75–100 minut, z dowolnymi przerwami. Nie zmienia zasad ukończenia kursu.

⚠️ **Granice:** Wszystkie dane to fikcyjne dwuwymiarowe kwadraty rysowane na papierze. Nie są cząstkami pyłu, próbką powietrza, wymiarami obiektów rzeczywistych, stężeniem, masą, dawką, wielkościami fizjologicznymi ani wartościami reprezentujących narażenie człowieka. Nie wykonuje się żadnego pomiaru, doświadczenia z substancjami, rozpylania, obserwacji ludzi, testu oddechowego, procedury czy oceny zagrożenia. Model nie pozwala interpretować wyniku środowiskowego albo klinicznego. Do takich zastosowań potrzebna jest odrębna wiedza specjalistyczna i właściwe źródła. Nie odtwarzaj kształtów z rzeczywistych badań. Poniższe jednostki są umowne.

## 1. Co ćwiczymy?

W programie 7.7 pojawia się temat zanieczyszczeń powietrza i chorób środowiskowych. Już w podstawowych materiałach opisujących to zagadnienie trzeba rozumieć, że różne wielkości przedstawiane na wykresach mogą oznaczać zupełnie inne właściwości zbioru. [US Environmental Protection Agency, Particulate Matter (PM) Basics](https://www.epa.gov/pm-pollution/particulate-matter-pm-basics) wyjaśnia ogólnie, że określenie pyłu odnosi się do zróżnicowanej mieszaniny cząstek stałych i kropelek. Różnią się one wielkością, kształtem i składem. W [Overview of Particulate Matter (PM) Air Quality in the United States, 2022](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10023S4.TXT) występuje rozróżnienie opisów rozkładu cząstek według liczby, powierzchni i masy. W tym ćwiczeniu nie kopiujemy tych wykresów ani rzeczywistych rozkładów i nie stosujemy jakiejkolwiek zależności do powietrza. Pozostawiamy jedynie neutralny problem matematyczny: dlaczego zmiana wielkości pojedynczego elementu nie przekłada się w ten sam sposób na różne agregaty?

Korzystamy z geometrii elementarnej, [OpenStax Contemporary Mathematics, 9.2 Measuring Area](https://openstax.org/books/contemporary-mathematics/pages/9-2-measuring-area) oraz [10.6 Area](https://openstax.org/books/contemporary-mathematics/pages/10-6-area). Pole kwadratu o boku s jest równe s². Obwód to 4s. Te dwie wielkości różnią się jednostkami i znaczeniem. Nie wolno traktować pola jako masy cząstki, a obwodu jako rzeczywistej powierzchni cząstki. Rzeczywiste obiekty są trójwymiarowe, a ich właściwości zależą również od czynników, których nasz model nie zawiera. W warsztacie każda liczba odnosi się tylko do kwadratów na planszy.

🎯 Po zakończeniu potrafisz:

- obliczyć liczbę kwadratów niezależnie od ich wielkości;
- utworzyć tabelę rozkładu liczebności według umownych boków i odrębny rozkład pól;
- wykazać na kontrprzykładach, że przewaga liczebna nie jest przewagą pod względem sumy pól;
- odróżnić pole pojedynczego kwadratu od sumy, udziału i umownej powierzchni całej planszy;
- objaśnić skutki braku klasy wielkości oraz zmiany skali wydruku;
- przedstawić porównanie bez nieuprawnionego uogólnienia na zjawiska środowiskowe lub ludzi.

### Cztery pola modelu L/B/P/U

| Symbol | Wielkość | Znaczenie |
|---|---|---|
| L | liczba | Ilość odrębnych symboli |
| B | bok | Długość boku symbolu w umownych jednostkach |
| P | pole | B × B dla jednego kwadratu lub suma pól odrębnych kwadratów |
| U | udział | Część określonej całości liczby albo pola – zawsze nazwij mianownik |

Na planszy nie uwzględniamy położeń, stężeń ani rozmieszczenia w organizmie. Suma pól służy wyłącznie określeniu łącznej wielkości wszystkich oddzielnych, nienakładających się symboli. Używamy jej niezależnie od całkowitego pola planszy. Jeśli dwa symbole można ustawić obok siebie, nie wynika z tego, że w jakimkolwiek rzeczywistym środowisku zachowują się tak samo.

![Cztery pola: L sześć drobnych znaków, B kwadraty o różnych bokach, P pole pojedynczego i suma, U dwa rozkłady liczby i pola.](../assets/7_7_praktyka_mapa_wielkosci.svg)

*Rycina 1. Oryginalny schemat matematyczny, fikcyjne kwadraty; brak zewnętrznych grafik.*

```mermaid
flowchart LR
 L["🔢 L: liczba kwadratów"] --> U1["Liczbowy udział klasy"]
 B["📏 B: umowny bok"] --> P["P: pole pojedyncze s²"]
 L --> S["Suma pól klas"]
 P --> S
 S --> U2["Udział w sumie pól"]
 U1 --> W["📝 Porównanie różnych wielkości"]
 U2 --> W
```

**Tekstowa alternatywa:** Najpierw policz kwadraty w klasie. Z odrębnie podanych boków oblicz pola pojedyncze. Liczba razy pole jednego elementu daje sumę pól klasy. Oblicz udział liczbowy i udział pola z właściwymi mianownikami i opisz je osobno.

## 2. Rozwiązany przykład

W fikcyjnej wystawie kart znajdują się dwa zestawy A i B, każdy z sześcioma osobnymi kwadratami o umownym boku 1 albo 2. Kwadraty w zestawie nie nakładają się. Nie rozważamy materiału, z którego są wykonane.

| Zestaw | Liczba o boku 1 | Liczba o boku 2 | Razem L |
|---|---:|---:|---:|
| A | 5 | 1 | 6 |
| B | 2 | 4 | 6 |

Pole jednego kwadratu o boku 1 wynosi 1 jednostkę pola, o boku 2 – 4 jednostki pola. A ma 5 × 1 + 1 × 4 = 9 jednostek pola. B ma 2 × 1 + 4 × 4 = 18. Obydwa zestawy mają tyle samo symboli, lecz różnią się sumą pól. W A klasa o boku 2 stanowi jedną szóstą liczby, ale cztery dziewiąte sumy pól. W B stanowi cztery szóste liczby oraz szesnaście osiemnastych sumy pól. Nie ma sprzeczności: porównanie liczby i porównanie pola zadają inne pytania.

Spróbujmy odwrócić sytuację. Zestaw C składa się z dziewięciu kwadratów o boku 1. Zestaw D – z jednego o boku 1 i dwóch o boku 2. C ma dziewięć elementów i 9 jednostek pola. D ma trzy elementy i 1 + 8 = 9 jednostek pola. Takie samo pole nie oznacza tej samej liczby. Można zatem tworzyć wykres właściwy dla liczby i inny dla sumy pól, zachowując obie informacje. Jeśli nie podano miary, stwierdzenie „grupa C jest większa” jest niejasne. Jeżeli podano miarę, porównanie jest możliwe: C ma więcej elementów, C i D mają równą sumę pól.

Nowe dane: w fikcyjnej tabeli C poprawiono etykietę jednego kwadratu z boku 1 na bok 2. Liczba elementów pozostaje 9, lecz suma pól po poprawce wynosi 8 × 1 + 1 × 4 = 12. Nie należy mówić, że pojawił się nowy element. Wyjaśniamy, że skorygowano etykietę wielkości istniejącego. Jeżeli zmieniono jedynie zapis, bez zmiany samego rysunku, nowy wynik jest skutkiem usunięcia błędnego opisu. W ćwiczeniu nie wyciągamy wniosków o żadnym rzeczywistym układzie.

## 3. Pięć niezależnych stacji praktycznych ✍️

Stacje można wykonać w dowolnej kolejności po przykładzie rozwiązanym. Odpowiedzi zapisuj na papierze lub w neutralnym edytorze tekstu. Nie pobieraj danych środowiskowych. Wyniki nie są oceną stanu zdrowia ani sprawności zawodowej.

### Stacja A. Liczebność i udział pola

Zestaw A1 ma osiem kwadratów: sześć o boku 1, dwa o boku 3. Zestaw A2 ma pięć: jeden o boku 1, cztery o boku 2.

1. Oblicz L i sumę P obu zestawów.
2. Dla A1 utwórz rozkład liczby klas 1 i 3 oraz pól tych klas. Ustal, która klasa stanowi większość liczby i która większość pola. Użyj ułamków.
3. Dla A2 wyznacz analogiczne udziały. Wskaż, czy ta sama klasa dominuje w obu opisach.
4. Porównaj A1 i A2. Napisz zdanie, które nie używa słowa „więcej” bez określenia, czy mowa o L, czy P.
5. Zbuduj fikcyjny zestaw A3 z pięcioma kwadratami i taką samą sumą pól, ale innym rozkładem niż A2, jeśli jest to możliwe przy bokach 1, 2 i 3. Jeśli uważasz, że nie jest, uzasadnij rozumowaniem. Zamiast domyślać się danych, rozważ wszystkie dozwolone klasy.

### Stacja B. Równa suma, różne rozkłady

Fikcyjne zestawy B1 i B2: B1 zawiera 16 kwadratów jednostkowych, B2 cztery kwadraty o boku 2. Zestaw B3 zawiera jeden kwadrat o boku 4.

1. Oblicz sumy pól i liczebności. Czy którekolwiek dwa zestawy mają równocześnie ten sam L i P?
2. Oblicz sumę obwodów wszystkich kwadratów w każdym zestawie (obwody odrębne, nie wspólna zewnętrzna granica planszy). Porównaj trzy wyniki.
3. B4 zawiera dwa kwadraty o boku 2 i osiem kwadratów jednostkowych. Policz L, P i sumę obwodów.
4. Ułóż własny zestaw o łącznym polu 16, dla którego L = 7. Jeśli używasz boków 1 i 2, sprawdź rachunek.
5. Wyjaśnij różnicę między obwodem pojedynczego kwadratu, sumą obwodów i polem. Nie zastępuj żadnej z tych miar rzeczywistym pojęciem powierzchni cząstki.

### Stacja C. Niekompletna klasa wielkości

W arkuszu C zapisano cztery symbole C1–C4: bok 1, 2, 2 oraz nieodczytany. Ustalono w regułach modelu, że dozwolony bok nieodczytanego symbolu to 1 albo 2. Nie wiemy, który zapis jest poprawny.

1. Podaj całkowite L oraz P obliczone dla trzech znanych symboli. Podaj najmniejszą i największą możliwą sumę pól dla całego zestawu.
2. Wyjaśnij, czemu nie należy po prostu przypisywać brakującemu symbolowi pola 0 albo średniego boku.
3. W zestawie D zapisano cztery symbole o bokach 1, 1, 2, 2. Porównaj go z C, wskazując, kiedy ich pola są równe, a kiedy różne.
4. Dopiero po uzupełnieniu ustalono bok C4 = 1. Podaj nową sumę. Czy liczba symboli zmieniła się?
5. Napisz dwa poprawne raporty: pierwszy przed uzupełnieniem, drugi po nim. Zachowaj identyczny zakres zestawu i oddziel nieodczytane pole od braku samego obiektu.

Jeżeli nie odczytano boku, nie oznacza to zniknięcia symbolu. Przedział wynika wyłącznie z dozwolonych wartości papierowego modelu, nie z przedziału pomiarowego ani ryzyka.

### Stacja D. Skala wydruku i wielkość symbolu

Model ma trzy kwadraty o bokach 1, 2 i 3. Wydruk A zachowuje jednostki modelu. Wydruk B został jednolicie powiększony dwukrotnie liniowo, bez zmiany liczby symboli i bez zmiany danych w legendzie (jest to jedynie inny wygląd tej samej planszy). Wydruk C zmienia wyłącznie pole podpisu nagłówka, bez zmiany symboli.

1. Zapisz boki i pola w danych oryginalnego modelu.
2. Oblicz boki i pola widoczne na wydruku B w jednostkach graficznych wydruku. Porównaj całkowite pola w tych jednostkach.
3. Czy z czterokrotnego zwiększenia pola rysunku można wywnioskować zwiększenie liczby albo zmianę danych pierwotnych? Podaj uzasadnienie.
4. Porównaj wydruki A, B i C. Jak opisać inną wielkość graficzną bez stwierdzania, że przedstawiony zbiór zmienił się?
5. Zaproponuj legendę, która pozwoli odróżnić „jednostkę boku w modelu” od „jednostki boku na wydruku”. Nie używaj rzeczywistych jednostek laboratoryjnych ani środowiskowych.

### Stacja E. Wybierz adekwatną grafikę

Przygotowano dwa wykresy słupkowe dla fikcyjnych klas:

| Klasa boku | L |
|---|---:|
| 1 | 8 |
| 2 | 4 |
| 3 | 2 |

Pierwszy wykres dotyczy liczby, drugi sumy pól klas. Oba przedstawiono na wspólnej kartce.

1. Wylicz słupki dla wykresu pola oraz sumy w obu odrębnych wymiarach.
2. Zidentyfikuj klasę o największej liczbie i klasę o największej sumie pól.
3. Zapisz tytuł, podpis osi i jednostkę dla każdego wykresu. Nie mieszaj długości boku z polem.
4. Oblicz udziały klasy 3 w obu sumach i porównaj. Czy większa klasa pola musi być większością sumy?
5. Nowa wersja legendy opisuje wyłącznie „ilość”, bez podania miary. Wskaż konkretny sposób naprawienia grafiki, zanim ktoś ją wykorzysta w prezentacji. Sformułuj podsumowanie dwu zdaniowe o zbiorze, bez odniesień do rzeczywistych cząstek lub zdrowia.

## 4. Materiały multimedialne i H5P

[Mapa wielkości – H5P](../h5p/7_7_praktyka_mapa_wielkosci.h5p) zawiera cztery punkty informacyjne, cztery slajdy, jednorazową animację czterech kroków i trzy pytania testowe z informacją zwrotną. Wszystkie treści występują również w tym dokumencie. Pakiet pozostaje szkicem w repozytorium i wymaga sprawdzenia bibliotek, klawiatury, renderowania oraz importu na konkretnej platformie Moodle. Nie jest elementem ocenianym.

Materiały poniżej służą wyłącznie utrwaleniu elementarnej geometrii. Publiczne tytuły i opisy sprawdzono 26.12.2026; nie odtwarzano materiałów ani nie włączono ich grafiki, filmów i dźwięku do kursu. Jeśli link przestanie działać, wykorzystaj tekstowy przykład.

- [Pole kwadratu i prostokąta – wprowadzenie #1](https://www.youtube.com/watch?v=yVG2uLeJwNc), Pi-stacja / Katalyst Education, 16.11.2016, PL; opis deklaruje CC BY-NC-SA 4.0 na film jako całość oraz ograniczenia dotyczące wyodrębniania elementów. Tutaj wyłącznie link.
- [Area of rectangles and the distributive property](https://www.youtube.com/watch?v=Q3wfb0CPhIY), Khan Academy, 27.09.2013, EN; z opisu wynika rozkład pola prostokąta. Licencja na ponowne użycie niepotwierdzona.
- [El área del cuadrado – Matemáticas para niños](https://www.youtube.com/watch?v=fvfhALxzXkI), Smile and Learn – Español, 25.11.2021, ES; elementarny wzór pola kwadratu. Licencja niepotwierdzona.

🔎 [Klucz do samodzielnego sprawdzenia](7_7_praktyka_liczba_bok_pole_klucz.md) i [samotest 12 pytań](7_7_praktyka_liczba_bok_pole_samotest.md). Najpierw spróbuj samodzielnie, potem porównaj uzasadnienie. Nie zapisuj ocen ani danych osobowych.
