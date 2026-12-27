# 3.3 · Praktyka formująca: kierunek i skala opisu faktury na papierowej planszy

> Samodzielne, nieoceniane ćwiczenie powiązane z efektem kształcenia dotyczącym precyzji opisu wyglądu powierzchni. Wszystkie plansze to wymyślone prostokąty z literami X i Y. Nie przedstawiają skóry, błon śluzowych, ciała, zmian biologicznych, rzeczywistych zdjęć, danych zdrowotnych, badań, rozpoznań ani procedur. Nie należy przenosić zasad opisu tej zabawy na ocenę medyczną. Nie wykonujemy żadnych rzeczywistych obserwacji klinicznych. Ćwiczenie wymaga recenzji dydaktycznej.

## 🎯 Co właściwie znaczy „drobny” albo „pasmowy”?

Jeśli dwoje fikcyjnych redaktorów opisuje papierową kompozycję, jeden może nazwać ją regularną, drugi drobnoziarnistą, trzeci kierunkową. Każdy z tych wyrazów może dotyczyć innej właściwości wzoru. Regularność mówi o przewidywalnym powtarzaniu układu, drobność o wielkości obserwowanych fragmentów względem jednostki opisu, a kierunkowość o różnicy między wzorem oglądanym w wybranych kierunkach. Nie wolno utożsamiać równego udziału liter X i Y z identycznym ułożeniem. Nie wolno również wnioskować o wielkości wzoru bez podania, jaka była przyjęta jednostka. Ten materiał ma ćwiczyć opisy różnych warstw informacji, nie nadawać etykiet biologicznym powierzchniom.

W klasycznym artykule Haralicka, Shanmugama i Dinsteina z 1973 roku tekstura jest rozpatrywana poprzez przestrzenne zależności elementów obrazu. Autorzy opisują znaczenie informacji o sąsiedztwie odróżnianej od samych wartości. Nie stosujemy ich metod obliczeniowych do obrazów ani klasyfikacji, nie używamy oprogramowania, nie odwzorowujemy ich ilustracji. Zapożyczamy tylko pojęcie, że opis rozmieszczenia informacji ma znaczenie odrębne od opisu składu. Poniższe zabawki literowe są autonomicznymi, oryginalnymi przykładami.

Przyjmijmy, że plansza ma wiersze ułożone od góry do dołu, kolumny od lewej do prawej. Jednostką jest pojedyncze pole papierowe z literą, bez fizycznych wymiarów. Kierunek H to czytanie wzdłuż wiersza, V wzdłuż kolumny. Seria oznacza maksymalny ciąg kolejnych identycznych liter w obrębie jednego wiersza lub jednej kolumny. Nie łączymy końca jednego wiersza z początkiem następnego; nie stosujemy zawijania krawędzi. Wybór jednostki i kierunku jest jawny. W tym modelu długi ciąg liter w H i krótsze ciągi w V opisują odmienny układ zależnie od osi. Nie jest to pomiar właściwości rzeczywistej powierzchni i nie jest skala medyczna.

| Pojęcie | Pytanie | Co pozostaje nierozstrzygnięte |
|---|---|---|
| Skład | Jakie znaki i proporcje występują? | rozmieszczenie |
| Seria | Jak długo znak pozostaje taki sam w danym kierunku? | cała geometria planszy |
| Powtarzanie | Czy wzór powtarza się po określonym przesunięciu? | rzeczywisty wymiar bez skali |
| Poziom opisu | Czy czytamy pola pojedyncze, czy grupy pól? | szczegóły pominięte przez grupowanie |

W szczególności długość pojedynczej serii nie jest długością cyklu. Napis XXYYXXYY posiada serie długości 2, ale motyw XXYY ma okres czterech pól. Napis XYXYXYXY posiada serie długości 1 i okres dwóch pól. Różnice te są możliwe mimo takiego samego składu X i Y. Na skończonym odcinku wzór może pasować do kilku okresów, jeżeli obserwowany zakres jest za krótki do rozstrzygnięcia. Nie należy deklarować, że znalezienie jednego powtarzalnego odcinka dowodzi powtarzania na całej nieobserwowanej powierzchni. W ćwiczeniu mówimy o okresie, jeżeli pełne podane bloki są identyczne; pozostawiamy nieobserwowaną część jako niewiadomą.

W innym wariancie można umownie zgrupować po dwa pola i opisać blok jako X, jeśli oba są X, Y, jeśli oba są Y, M, jeśli są mieszane, oraz ? jeśli brakuje któregoś pola. M w tym modelu nie jest żaden kolor pośredni; oznacza jedynie obecność dwóch znaków w bloku. Utrata kolejności wewnątrz M jest celową własnością uproszczenia. Z obrazów M,M nie można odtworzyć, czy przed grupowaniem napis był XYXY, XYYX, YXXY czy YXYX. Wiadomo jedynie, że w każdym bloku występowały dwa różne znaki. Jeżeli ktoś mówi, że dwie plansze są identyczne, ponieważ po grupowaniu wyglądają jednakowo, w rzeczywistości opisuje równość jednego poziomu reprezentacji i nie ma podstawy do rozszerzenia go na pierwotny poziom.

## 🧩 Rozwiązany przykład

Plansza A ma cztery wiersze:
```
XXXX
YYYY
XXXX
YYYY
```
Plansza B:
```
XYXY
XYXY
XYXY
XYXY
```

Obie zawierają 8 pól X i 8 pól Y. W A czytanie H daje w każdym wierszu pojedynczą serię długości 4; V daje w każdej kolumnie cztery serie długości 1. W B sytuacja jest odwrotna: H daje serie długości 1, V serie długości 4. A i B mogą być powiązane obrotem o ćwierć obrotu z uwzględnieniem kolejności znaków, ale nie są identycznymi układami w ustalonym układzie wierszy i kolumn. Przy H obie należy opisać odmiennie. Gdy obrót jest dozwolony w definicji porównania, mogą należeć do tej samej kategorii wzoru kierunkowego, pod warunkiem jawnego określenia tej definicji. Nie znaczy to, że każdy kierunkowy wzór jest obrotem każdego innego wzoru.

| Plansza | H | V | Kierunek długich serii |
|---|---|---|---|
| A | 4 w każdym wierszu | 1 w każdej kolumnie | poziomy |
| B | 1 w każdym wierszu | 4 w każdej kolumnie | pionowy |

Jeżeli w A grupujemy po dwa pola w H, otrzymujemy w kolejnych wierszach XX, YY, XX, YY. W B każdy wiersz staje się MM. Zmiana jednostki wpłynęła zatem na sposób zapisu, ale nie zmieniła znaków pierwotnej planszy. Nie wolno na tej podstawie określić rzeczywistej wielkości elementów powierzchni. M jest naszym konwencjonalnym symbolem mieszanej pary.

```mermaid
flowchart TD
    O["📄 Plansza z symbolami"] --> H["H: serie w wierszach"]
    O --> V["V: serie w kolumnach"]
    O --> G["🧩 Grupuj wyłącznie w jawnie określonej jednostce"]
    H --> Z["📝 Opis kierunku, okresu i zakresu"]
    V --> Z
    G --> Z
```

Alternatywa: z jednej planszy odczytujemy niezależnie serie poziome i pionowe, a grupowanie zachowuje tylko opis według jawnej reguły. Na końcu podajemy kierunek, jednostkę, zakres oraz to, czego nie da się odtworzyć. [Autorski SVG](3_3_praktyka_faktura_kierunek_skala.svg) · [pakiet H5P](../h5p/3_3_praktyka_faktura_kierunek_skala.h5p), cztery punkty mapy, niezależne slajdy, oryginalny GIF czterofazowy, 1 przebieg i alternatywa tekstowa. Pakiet sprawdzony statycznie, bez testu renderu Moodle.

## 🧪 Sześć stacji papierowych

### A. Serie i okres

Rozważ trzy odcinki: A1 XXYYXXYY, A2 XYXYXYXY, A3 XXXXYYYY. Wypisz wszystkie maksymalne serie w kolejności poziomej oraz ich długości. Wskaż najkrótszy pełny motyw powtarzający się w całym podanym odcinku w A1 i A2. A3 ma po jednym bloku każdego znaku; nie ma w niej co najmniej dwóch identycznych pełnych bloków obejmujących obie litery. Wyjaśnij różnicę między długością serii a długością motywu oraz między brakiem powtórzenia w podanym odcinku a stwierdzeniem, że na zewnątrz nie występuje żaden okres. Zapisz opis, który nie określa wielkości fizycznej wzoru, gdy nie podano skali.

### B. Kierunek wzoru

B1:
```
XXYY
XXYY
XXYY
XXYY
```
B2:
```
XXYY
YYXX
XXYY
YYXX
```
Dla każdej planszy wypisz serie H w pierwszym i drugim wierszu oraz V w pierwszej i trzeciej kolumnie. Ustal kierunek dłuższych serii w obu modelach i wskaż, dlaczego samo określenie „pasmowa” bez kierunku oraz jednostki jest zbyt nieprecyzyjne. Następnie obróć w wyobraźni B1 tak, aby wiersze stały się kolumnami. Nie musisz rysować całej planszy, wystarczy opisać, co stanie się z kierunkiem długich serii w ustalonych osiach H i V. Ustal, czy obrót zmienia liczbę znaków. Nie wyciągaj wniosków o fizycznej grubości lub strukturze rzeczywistego materiału.

### C. Uproszczenie i utrata kolejności

Odcinki C1 XYXY, C2 YXXY, C3 XYYX, C4 YXYX grupujemy na pary od pozycji pierwszej, bez nakładania. Każdy blok mieszany zapisujemy M, jednorodny X lub Y. Wypisz wyniki czterech odcinków. Porównaj maksymalne serie C1 i C2 w pierwotnej jednostce. Czy można odzyskać ich pierwotną kolejność wyłącznie z opisu MM? Następnie zastosuj tę samą regułę do C5 XXYY, C6 YYXX. Ustal, czy uproszczone opisy C5 i C6 są równe, jeśli kolejność bloków jest zachowana, oraz co tracimy, jeśli zamiast kolejności raportujemy tylko liczebność bloków. Pokaż, że zmiana reprezentacji może usuwać różnice między odcinkami, których faktyczne znaki są nadal inne.

### D. Pozycja okna

D jest odcinkiem XXYYXXYYX. Pierwsze okno obejmuje pozycje 1–8, drugie 2–9. W każdym oknie, zaczynając od jego lewej krawędzi, grupuj po dwa znaki. Oblicz oba opisy uproszczone. Zauważ, że to ta sama plansza, ale przesunięto początek okna, nie zmieniając żadnego pierwotnego znaku. Czy różnica wyników jest dowodem zmiany wzoru w czasie? Wypisz pierwotne serie w obu oknach i wskaż, gdzie seria została ucięta przez krawędź. Nie traktuj jej krótkiej obserwowanej długości jako dowodu rzeczywistego zakończenia poza oknem. Napisz dokładny podpis objaśniający, dlaczego wyniki nie są porównywalne bez podania początku okna i sposobu grupowania.

### E. Brak pola a granica serii

Odcinek E1 ma zapis XXX?XXYY, E2 XXYX?XYY. Symbol ? oznacza jedno pole bez danych, nie nową barwę i nie przerwę fizyczną. Rozważ dla każdego odcinka dwie możliwe kompletne realizacje, zastępując ? przez X lub Y. Wypisz maksymalne serie X dla obu realizacji E1 i E2. Wskaż, czy można ustalić na pewno długość najdłuższej serii X przed uzupełnieniem danych. Następnie zgrupuj oryginalne odcinki po dwa pola przy regule, że blok zawierający ? pozostaje ?. Nie zastępuj nieznanego znaku najbliższym znanym znakiem. Zapisz wniosek warunkowy: dla których uzupełnień ciągi mają określoną długość, a czego nie można ustalić dla rzeczywistych niekompletnych kart modelu.

### F. Raport zachowujący skalę i kierunek

F1 to odcinek XXYYXXYY, F2 to XYXYXYXY. Autor zestawienia podał „oba wzory wyglądają tak samo, bo mają po cztery pola X i Y”. Przygotuj poprawiony opis, zawierający skład, serie H, długość najkrótszego motywu w zakresie odcinka oraz zapis po grupowaniu parami. Wskaż dokładnie, na którym poziomie obie plansze są równe, a na którym różne. Następnie rozważ fikcyjną kopię F1, w której każde pojedyncze pole zastąpiono identycznym blokiem dwóch pól; zatem napis to XXXXYYYYXXXXYYYY. Porównaj długości serii i okres między F1 a kopią, wyłącznie w umownych polach. Czy stosunek liczby X do wszystkich pól zmienia się? Czy z tego można ustalić fizyczny rozmiar wydruku? Wyjaśnij, dlaczego zmiana jednostki opisu nie jest tym samym co zmiana materiału. Zapisz ostateczne trzy zdania bez klasyfikowania prawdziwych obrazów.

## 📚 Źródła i materiały uzupełniające

Haralick RM, Shanmugam K, Dinstein I, [Textural Features for Image Classification](https://ieeexplore.ieee.org/abstract/document/4309314/authors), 1973, DOI 10.1109/TSMC.1973.4309314, EN; [katalog NASA NTRS](https://ntrs.nasa.gov/search.jsp?R=19740036331), podstawy pojęcia przestrzennej zależności wzoru, nie stosujemy metod do obrazów biologicznych. Nie kopiowano ilustracji.

- [Textures Analysis techniques 1](https://www.youtube.com/watch?v=EuqmPRoeQq8), Universitat Politècnica de València, Miguel Valor Cerdá, 12.07.2018, EN opis, Hiszpania.
- [Texture analysus techniques II](https://www.youtube.com/watch?v=Qy9J63zx4uw), Universitat Politècnica de València, Miguel Valor Cerdá, 12.07.2018, EN, Hiszpania.
- [Texture analysis techniques III](https://www.youtube.com/watch?v=vrf2ws5-4Tw), Universitat Politècnica de València, 12.07.2018, Miguel Valor Cerdá, EN opis, Hiszpania, dalsze pojęcia deskryptorów.

Metadane i opisy publiczne zweryfikowano, nie odtwarzano materiałów; licencje do kopiowania niepotwierdzone. Tylko linki, bez filmów, dźwięku i grafik. Nie udało się potwierdzić porównywalnych PL/CZ/SK/RU/ZH w tym przebiegu. Nie należy uruchamiać narzędzi ani stosować algorytmów z prezentacji do rzeczywistych danych; zadania są w pełni samodzielnymi modelami literowymi.

[Osobny klucz](3_3_praktyka_faktura_kierunek_skala_klucz.md) i [12 pytań samosprawdzenia](3_3_praktyka_faktura_kierunek_skala_samosprawdzenie.gift), nieoceniane, bez importowania.
