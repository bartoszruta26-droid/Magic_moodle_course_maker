# 4.5. Samodzielna praktyka: pojemność obwiedni, zajęte komórki i warstwy

**Moduł 4 – diagnostyka czynnościowa; temat 4.5 – pletyzmografia i ocena objętości płuc.** Kontekst programu wskazuje na znaczenie odróżniania różnych pojęć objętości. To osobny, nieoceniany warsztat geometrii elementarnej, pozwalający ćwiczyć rozróżnienie objętości umownej bryły, pojemności obwiedni i informacji zawartej w przekrojach. Nie jest lekcją wykonywania ani interpretowania badania.

⚠️ **Granice:** wszystkie dane dotyczą wymyślonych kart z układem jednostkowych sześcianów. Nie są to płuca, objętości fizjologiczne, modele anatomii, dane biologiczne, aparaty lub wyniki pomiaru. Nie pobieramy materiału, nie odtwarzamy procedur, nie wykonujemy ćwiczeń oddechowych ani pomiarów. Nie stosujemy rzeczywistych jednostek laboratoryjnych, progów, rozpoznania lub zaleceń. Podane obliczenia są wyłącznie cechami umownej gry przestrzennej. Czas przewidywany: 75–100 minut, z dowolnymi przerwami, bez konieczności przesyłania wyników.

## 1. Fundament matematyczny 📚

W opisie geometrycznym obiektu trójwymiarowego trzeba ustalić, czy pytamy o całą obwiednię, faktycznie zajęte komórki, puste komórki, czy widok z jednej strony. W każdej z tych sytuacji można podać prawdziwy wynik, ale dotyczący innego obiektu opisu. W podręczniku [OpenStax Contemporary Mathematics, 9.3 Measuring Volume](https://openstax.org/books/contemporary-mathematics/pages/9-3-measuring-volume) objętość prostopadłościanu wyraża się przez iloczyn jego trzech wymiarów. [OpenStax Prealgebra 2e, 9.6 Solve Geometry Applications: Volume and Surface Area](https://openstax.org/books/prealgebra-2e/pages/9-6-solve-geometry-applications-volume-and-surface-area) przedstawia także model sześcianów jednostkowych i warstw. Korzystamy z tych źródeł wyłącznie w celu zdefiniowania prostych operacji matematycznych.

W naszych kartach umowna obwiednia ma długość a, szerokość b oraz wysokość h, wszystkie w tych samych jednostkach modelu. Jest podzielona na komórki sześcienne o bokach po jednej jednostce. Jej pojemność K wynosi a×b×h komórek. Komórki są oznaczone jako zajęte przez symbol, puste albo nieopisane. Jeśli znamy stan wszystkich, liczba zajętych komórek Z plus liczba pustych P daje K. W tym konkretnym modelu, gdzie każda zajęta komórka ma identyczną objętość jednostkową, Z wyraża także umowną objętość zajętą. Nie oznacza to, że każdy rzeczywisty obiekt w świecie da się opisać taką siatką albo że jakikolwiek rodzaj badania mierzy takie komórki.

Gdy stan choć jednej komórki nie jest znany, nie wolno włączać jej do P. Zapisujemy liczbę zajętych znanych, pustych znanych i nieopisanych. Jeżeli wszystkie komórki mogą być wyłącznie zajęte lub puste, matematyczna dolna granica Z wynika z liczby znanych zajętych, górna dodaje nieopisane. Jest to zakres możliwości modelu, nie przedział pomiarowy, nie zakres poprawności czy ryzyka. 

Widok z góry R pokazuje, w których kolumnach istnieje co najmniej jedna zajęta komórka. Nie ujawnia liczby poziomów zajętych w każdej kolumnie. Stosowne przedstawienie warstw pozwala policzyć liczbę komórek na każdym poziomie, a następnie zsumować ze wszystkich rozłącznych poziomów. Jeżeli połączymy projekcje warstw na jednym rysunku, nie możemy uzyskać sumy objętości, licząc tylko unikatowe pozycje płaskie. Cel tej metody jest ściśle geometryczny.

🎯 Po zakończeniu potrafisz:

- wyznaczyć K dla obwiedni prostopadłościennej;
- obliczyć Z przez dodawanie zajętych komórek rozłącznych warstw i porównać z P;
- odróżnić rzut R od sumy warstw, zachować właściwe jednostki;
- opisać brakujący poziom i dopuszczalne wartości bez przyjmowania nieznanych pól za puste;
- rozdzielić zmianę obwiedni od zmiany zajętego zbioru;
- sprawdzić, czy dwa rysunki przedstawiają ten sam rodzaj wielkości.

### Cztery pola K/Z/P/R

| Pole | Znaczenie | Informacja, której nie dostarcza |
|---|---|---|
| K | liczba wszystkich jednostkowych komórek obwiedni | liczby zajętych |
| Z | liczba zajętych komórek we wskazanych warstwach | samego położenia wszystkich |
| P | liczba znanych pustych komórek | stanu komórek nieopisanych |
| R | liczba kolumn z przynajmniej jedną znaną zajętą komórką | liczby zajętych poziomów |

![Cztery pola: obwiednia 2×3×2; zajęte komórki na dwóch warstwach; pozostałe puste; rzut pięciu kolumn nie równy sumie ośmiu komórek.](../assets/4_5_praktyka_mapa_warstw_objetosci.svg)

*Rycina 1. Własny abstrakcyjny schemat sześciennych komórek, nie model anatomiczny i nie pomiar.*

```mermaid
flowchart TD
 K["📦 K — obwiednia"] --> L["🗂️ Rozłączne warstwy"]
 L --> Z["🟩 Z — znane zajęte"]
 L --> P["⬜ P — znane puste"]
 L --> N["❔ Nieopisane"]
 Z --> S["Dodaj liczby z warstw"]
 Z --> R["R — kolumny w rzucie"]
 S --> W["📝 Zapisz miarę i zakres"]
 R --> W
 N --> W
```

**Tekstowa alternatywa:** Obwiednia określa wszystkie możliwe komórki. Dla każdej rozłącznej warstwy odróżniamy zajęte, puste i nieopisane. Sumowanie znanych zajętych to inna operacja niż zaznaczanie unikatowych kolumn w rzucie. W raporcie wskazujemy oba wyniki, jednostki i zakres danych.

## 2. Rozwiązany przykład

W fikcyjnej karcie A obwiednia 2×3×2 ma sześć kolumn w dwóch poziomach. Kolumnom nadano nazwy a,b,c,d,e,f. Na poziomie 1 zajęte są a,b,c,d,e; na poziomie 2 a,c,e. Wszystkie pozostałe komórki w zadaniu są znane jako puste.

| Pole | Poziom 1 | Poziom 2 |
|---|---|---|
| Zajęte kolumny | a,b,c,d,e | a,c,e |
| Liczba zajętych | 5 | 3 |
| Liczba pustych | 1 | 3 |

Zatem K=2×3×2=12, Z=5+3=8, P=1+3=4. Sprawdzamy K=Z+P. Rzut R obejmuje a,b,c,d,e, czyli pięć kolumn, ponieważ a,c,e występują na obu poziomach, lecz w rzucie liczymy je tylko raz. R nie jest Z: pierwsze oznacza pięć pozycji płaskich z co najmniej jedną zajętą komórką, drugie osiem pozycji przestrzennych.

W fikcyjnym wariancie B zajęty jest jedynie poziom 1 z kolumnami a,b,c,d,e, a poziom 2 jest w całości pusty. K ponownie 12, Z=5, P=7, R=5. Karty A i B mają ten sam rzut i obwiednię, ale różne Z. Nie można z rzutów poznać właściwej odpowiedzi bez dodatkowych danych o wysokości zajętych kolumn. Obie karty nie muszą fizycznie istnieć; są matematycznym kontrprzykładem.

W kopii A′ zachowano informacje o poziomie 1, lecz brak informacji o poziomie 2. K nadal 12, znamy pięć zajętych, jedną pustą i sześć nieopisanych. Z może wynosić od 5 do 11 przy podanych założeniach. Nie wolno zgłosić Z=5 jako pełnej objętości zajętej. R znanych zajętych to pięć kolumn, ale docelowy rzut może mieć pięć lub sześć. Można wskazać, że możliwa jest kolumna f w górnym poziomie, choć dotąd nie znamy jej stanu.

W wariancie C powiększono tylko obwiednię A o trzeci pusty poziom. K wzrosło do 18, a Z pozostaje 8, P wynosi 10, R pozostaje 5. Udział Z/K zmienia się z 8/12 do 8/18, ale liczba zajętych nie zmieniła się. To lekcja związku licznika i zdefiniowanej obwiedni, nie wskaźnik biologiczny. W raporcie należy zachować nazwę granicy, aby nie pomylić rozszerzenia umownej obwiedni z usunięciem zajętych komórek.

## 3. Pięć niezależnych stacji praktycznych ✍️

Pracuj na abstrakcyjnych tabelach. Możesz je przepisać jako zapis znakowy, nie potrzebujesz żadnych przedmiotów, fizycznych pomiarów lub przetwarzania danych. Rozwiązuj samodzielnie przed odczytaniem klucza.

### Stacja A. Ta sama obwiednia, różne warstwy

Dwie karty A1 i A2 mają obwiednię 2×2×3. Kolumny a,b,c,d powtarzają się na trzech poziomach. W A1 zajęte pozycje: poziom 1 a,b,c,d; poziom 2 a,b; poziom 3 a. W A2: poziom 1 a,b,c,d; poziom 2 c,d; poziom 3 d. Wszystkie niewymienione komórki są puste.

1. Oblicz K, Z, P i R obu kart.
2. Czy ich cztery wyniki są takie same pomimo odmiennego położenia? Wskaż dokładnie, które komórki różnią się między A1 i A2.
3. Dla każdej karty oblicz liczbę zajętych poziomów w kolumnie a i d. Wskaż, czemu suma warstw i rzut nie wystarczają do poznania tych liczb.
4. Utwórz inną kartę A3 o tym samym K, Z i R, lecz z innymi trzema licznikami poziomów niż 4,2,1. Podaj jawnie zajęte kolumny dla każdego poziomu.
5. Opracuj podsumowanie, w którym podajesz zachowane sumy i niezachowane szczegóły. Nie wnioskuj o rzeczywistym obiekcie.

### Stacja B. Pojemność i zajęty ułamek

Karta B ma obwiednię 3×2×2 i osiem zajętych komórek rozłożonych na obu poziomach. Wersja B′ dodaje trzeci znany pusty poziom. Wersja B″ zachowuje K z B, ale trzy wcześniej zajęte komórki zmienia na puste; poza tym nie ma innych zmian.

1. Oblicz K, Z, P i udział Z/K dla B, B′ oraz B″.
2. Wskaż, w której parze zmieniło się wyłącznie K przy zachowanym Z, a w której zmienił się Z przy tym samym K.
3. Wyjaśnij, czemu nie wystarczy porównać wyłącznie udziałów Z/K.
4. Zbuduj fikcyjną obwiednię o 24 komórkach, w której udział Z/K jest równy udziałowi z B, a liczba zajętych różna. Podaj wymiary, Z i P.
5. Zapisz osobno informację o granicy i zajętym zbiorze. Jeśli nie znasz rzutu R, nie próbuj go wyznaczać z samego Z.

### Stacja C. Niepełne warstwy

Karta C: obwiednia 3×2×3, czyli trzy poziomy po sześć komórek. Poziom 1: cztery zajęte, dwie puste. Poziom 2: trzy zajęte, jedna pusta, dwie nieopisane. Poziom 3: brak danych o wszystkich sześciu komórkach.

1. Oblicz K, liczbę znanych zajętych, znanych pustych i nieopisanych.
2. Przy regule zajęta/pusta wyznacz możliwe minimum i maksimum całkowitej liczby zajętych. Uzasadnij.
3. Czy można podać dokładny rzut R, gdy nie są znane tożsamości kolumn żadnego z liczników? Wskaż, jakich danych brakuje.
4. Nowe informacje: poziom 2 ma ostatecznie cztery zajęte i dwie puste, poziom 3 jest w całości pusty. Przelicz K, Z, P. Czy wcześniej zapisane siedem znanych zajętych było pełną wartością?
5. Ułóż dwa raporty, przed i po uzupełnieniu, z odrębnymi zakresami. Nie zmieniaj braku informacji w zdarzenie dotyczące komórek.

### Stacja D. Przekroje i rzut

Karta D ma cztery kolumny a,b,c,d oraz trzy poziomy: poziom 1 zajęte a,b; poziom 2 b,c; poziom 3 c,d. W kopii D1 pozostał tylko rysunek z unikatowymi kolumnami a,b,c,d. W kopii D2 zapisano tylko liczbę zajętych na każdym poziomie (2,2,2).

1. Oblicz Z oraz R pełnej karty D.
2. Wskaż, jakie informacje można poznać z D1 i z D2. Czy D2 wystarcza do wyznaczenia R?
3. Zbuduj inną kartę zgodną z D2, której R wynosi 2, i inną zgodną z D2, której R wynosi 4.
4. Połącz dwa pierwsze poziomy w jeden rzut w celu ilustracji. Ile pozycji jest w tym rzucie i ile zajętych komórek na tych dwóch poziomach?
5. Opracuj podpis rysunku D1, aby nikt nie pomylił widoku płaskiego z liczbą zajętych komórek. Nie wyciągaj wniosków o realnej przestrzeni lub strukturze.

### Stacja E. Zmiana skali i jednostki modelu

Jeden fikcyjny prostopadłościan ma wymiary 2×3×2, drugi 4×6×4. W obu każda komórka jest jednostkowym sześcianem. Druga para ilustracji to ten sam obiekt 2×3×2, lecz na wydruku B wszystkie trzy wymiary rysunku przedstawiono dwa razy dłużej; jego dane nie zmieniły się.

1. Oblicz pojemność dwóch odrębnych obwiedni.
2. Porównaj je oraz ich pola podstaw.
3. Wyjaśnij różnicę między ośmiokrotnym zwiększeniem K w osobnym modelu a podwójnym liniowym powiększeniem rysunku tego samego obiektu.
4. Jeśli w modelu 2×3×2 znamy Z=8, czy możemy z rysunku modelu 4×6×4 automatycznie uzyskać Z=64? Jakie dodatkowe założenie o wypełnieniu byłoby konieczne? Nie stosuj go bez podania w treści.
5. Napisz podpisy dwóch powiększonych ilustracji, które zachowują granicę między danymi i wyglądem graficznym.

## 4. H5P i multimedia

[Mapa warstw H5P](../h5p/4_5_praktyka_mapa_warstw_objetosci.h5p) zawiera cztery klikalne pola, cztery etapy ilustracji, czterosekundową jednorazową animację i trzy pytania z feedback. Tekst i statyczna mapa są pełną alternatywą. Pakiet pozostaje szkicem w repozytorium i wymaga sprawdzenia bibliotek, klawiatury, renderowania oraz importu Moodle. Nie jest oceniany.

Publiczne tytuły i opisy materiałów sprawdzono 27.12.2026. Nie odtwarzano wideo ani nie kopiowano grafiki lub audio. To wyłącznie materiały z elementarnej geometrii:

- [Objętość prostopadłościanu i sześcianu #6](https://www.youtube.com/watch?v=SAC3K9zJXc0), Pi-stacja Matematyka/Katalyst Education, 10.09.2018, PL; opis deklaruje CC BY i podaje autorstwo, tutaj udostępniamy wyłącznie link.
- [Volume: measuring with unit cubes](https://www.youtube.com/watch?v=7WloKabLhII), Khan Academy, 21.08.2013, EN; opis dotyczy liczenia jednostkowych komórek, licencja niepotwierdzona.
- [Volumen de un cubo](https://www.youtube.com/watch?v=LeR3FVUrRMs), Matemáticas profe Alex, 25.04.2024, ES; opis dotyczy intuicji geometrycznej i prostych obliczeń, licencja niepotwierdzona.

[Klucz](4_5_praktyka_warstwy_obwiednia_klucz.md) i [samotest 12 pytań](4_5_praktyka_warstwy_obwiednia_samotest.md). Najpierw spróbuj samodzielnie, potem porównaj uzasadnienie. Nie zapisuj ocen i danych osobowych.
