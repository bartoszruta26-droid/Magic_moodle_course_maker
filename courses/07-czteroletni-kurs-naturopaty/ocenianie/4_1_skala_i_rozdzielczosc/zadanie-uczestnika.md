# 4.1. Biologia medyczna i cytologia — skala obrazu, przekształcenia i rozdzielczość

## 🎯 Zadanie oceniane w ramach czteroletniego kursu, semestr I

W biologii komórki rysunek i obraz mikroskopowy przekazują informacje różnego rodzaju. Dobrze podpisany obraz pozwala zrozumieć rozmiary przedstawianych obiektów; sam duży obraz na ekranie nie świadczy jeszcze o wysokiej rozdzielczości ani większym obiekcie. W tej pracowni oceniane jest rozumowanie na temat syntetycznych, papierowych schematów: skali liniowej, przekształcenia rozmiaru grafiki i granic widoczności. Wszystkie wartości zostały wymyślone. Nie są danymi mikroskopowymi realnych preparatów, nie dotyczą osób, chorób, drobnoustrojów, tkanek ani warunków pracy sprzętu. Nie wykonujemy żadnych badań, nie pobieramy materiału, nie stosujemy aparatury i nie interpretujemy obrazów klinicznych.

**Wynik dydaktyczny:** uczestnik potrafi znaleźć podpis skali, obliczyć długość w umownej przestrzeni reprezentowanej przez grafikę, zaktualizować wniosek po zmianie rozmiarów obrazu, odróżnić powiększenie obrazu od informacji o szczegółach i sformułować granicę niepełnego zapisu. Jest to część autorskiego kursu. Nie odpowiada regulowanemu egzaminowi medycznemu, nie potwierdza kompetencji klinicznych i wymaga recenzji prowadzącego przed wykorzystaniem w rzeczywistym nauczaniu.

Przygotuj pustą kartkę lub tabelę arkusza, kalkulator opcjonalny. Nie używaj rzeczywistego mikroskopu, nie przetwarzaj rzeczywistych zdjęć. W każdym zadaniu pokaż wzór, podstawienie, wynik z jednostką i jedno zdanie o zakresie. Używamy skrótu px jako umownej liczby pikseli, µm jako mikrometrów na papierowym modelu. Nie badamy rzeczywistych właściwości optycznych urządzeń. Odpowiedzi zamknięte H5P służą przygotowaniu i nie są odrębną oficjalną oceną; klucz i rubrykę zadania przechowuje się osobno.

## 📖 Wprowadzenie: trzy różne własności

Powiększenie określa stosunek liniowych rozmiarów obrazu do reprezentowanego obiektu, jeśli znane są wielkości wyrażone w spójnych jednostkach. Rozdzielczość w kontekście mikroskopii odnosi się do rozróżniania szczegółów położonych blisko siebie. OpenStax [1] opisuje to rozróżnienie w rozdziale o sposobach badania komórek. Pasek skali jest etykietą, która wiąże zaznaczoną odległość na obrazie z odległością w przedstawianej przestrzeni [2]. Na ekranie liczba pikseli sama nie wyznacza skali fizycznej. Musimy znać prawidłowe przypisanie etykiety, jej orientację, wersję obrazu i odpowiednie założenia.

Przyjęte pojęcia:

| Symbol | Znaczenie w zadaniach | Jednostka |
|---|---|---|
| b | Długość paska skali w bieżącym schemacie | px |
| L | Wartość długości opisana na pasku | µm |
| l | Długość odcinka obiektu w tym samym kierunku i obrazie | px |
| c = L/b | Współczynnik przeliczania w opisanym kierunku | µm/px |
| d = l × c | Długość reprezentowana przez odcinek | µm |

Jeśli pasek b = 20 px oznacza L = 10 µm, to c = 0,5 µm/px. Odcinek l = 60 px przedstawia 30 µm, przy założeniu poprawnego paska i jednolitej skali w badanym kierunku. Wzór ten opisuje reprezentację, nie wartość kliniczną. Nie utożsamiamy jego wyniku z rozdzielczością układu optycznego. Jeżeli ten sam rysunek zostanie powiększony dwukrotnie we wszystkich kierunkach, zarówno odcinek, jak i pasek będą miały dwukrotnie więcej pikseli, więc ich stosunek się nie zmieni. Etykieta długości paska w µm nadal pozostanie taka sama. Jeśli jednak pasek zostanie wklejony po przeskalowaniu obrazu z innej wersji, geometrycznie poprawny rachunek może dać nieprawidłowy opis.

Warto odróżniać też przeliczenie w poziomie od przeliczenia w pionie. Jeśli obraz został rozciągnięty tylko poziomo, jeden prawidłowo zachowany pasek poziomy nie informuje o skali pionowej bez dodatkowych danych. Nie jest to wskazówka dotycząca aparatury, tylko geometria rysunku. Zwykłe kadrowanie nie musi zmieniać proporcji: odcina część pola, ale niekoniecznie przekształca rozmiary pozostałych odcinków. Dodatkowe automatyczne dopasowanie po kadrowaniu będzie jednak kolejną transformacją. Dlatego w zadaniu trzeba ustalić, jakie konkretne zdarzenie opisano.

Podobnie większa grafika nie tworzy sama z siebie niezależnej informacji o cechach, których nie rozróżniono wcześniej. Dodatkowe piksele po zwykłym skalowaniu są pochodnymi poprzedniej reprezentacji. W fikcyjnym modelu, w którym dwie kropki zapisano jako jeden nierozróżnialny znak, podwojenie szerokości znaku go powiększy, lecz nie ujawni położenia pierwotnych kropek. Nowszy, niezależny obraz z podaną informacją o szczegółach byłby innym źródłem. Nie mylimy go z powiększoną kopią.

## 🗺️ Infografika i schemat decyzji

![Cztery karty: skala 20 px=10 µm, odcinek 60 px daje 30 µm, przeskalowanie 2x obu długości zachowuje stosunek, powiększony złączony znak nadal ma nierozróżnione szczegóły.](../../materialy/4_1_skala_i_rozdzielczosc.svg)

```mermaid
flowchart TD
 A["Odczytaj wersję grafiki i podpis skali"] --> B{"Pasek i odcinek z tej samej wersji i kierunku?"}
 B -->|Tak| C["Oblicz proporcję l × L/b"]
 B -->|Nie lub nie wiadomo| D["Nie przeliczaj bez uzupełnienia danych"]
 C --> E{"Czy zmieniono rozmiary obrazu?"}
 E -->|Tak| F["Sprawdź, co przeskalowano i w jakiej osi"]
 E -->|Nie| G["Zapisz wynik z jednostką i ograniczeniem"]
 F --> G
 D --> H["Oddziel nieustalone wymiary od jakości obrazu"]
 G --> H
```

Alternatywa: najpierw sprawdza się, czy podpis i odcinek dotyczą tej samej wersji oraz kierunku. Jeśli tak, można użyć proporcji. Przy transformacji trzeba określić jej zakres. Niepełna informacja prowadzi do wyniku nieustalonego, a nie do podstawienia dowolnego paska. Osobno opisujemy rozdzielczość.

## ✍️ Przykład rozwiązany krok po kroku

Fikcyjna kartka X0 zawiera poziomy pasek o długości 25 px, podpisany 10 µm. Poziomy odcinek K ma 75 px. Współczynnik c = 10/25 = 0,4 µm/px, więc d = 75 × 0,4 = 30 µm. Wersja X1 jest równomiernie powiększoną kopią 2x, bez zmiany pola. Pasek ma 50 px, a odcinek 150 px. Nowe c = 10/50 = 0,2 µm/px; d = 150 × 0,2 = 30 µm. Nie powiedzieliśmy, że obiekt się powiększył ani że uzyskano nowe szczegóły. Odcinek przedstawia tę samą odległość.

Wersja X2 jest kopią X1, ale ktoś dołączył pasek z X0 (25 px, 10 µm) zamiast nowego. Jeśli użyjemy go bezrefleksyjnie, wyjdzie 150 × 0,4 = 60 µm. To arytmetyczny wynik błędnego przyporządkowania. Wiemy, że pasek pochodzi z niewłaściwej wersji, więc nie podajemy 60 µm jako wymiaru X2. Opracowanie papierowe może zachować wcześniejsze wyliczenie 30 µm z X0/X1 przy jawnym opisie kopiowania, ale nie wolno potwierdzić błędnego paska jako prawidłowej skali X2. Karta powinna zawierać identyfikator wersji i informację o pochodzeniu obu elementów.

## 🧩 Stacja 1. Przeliczenie odcinków

| Karta | b, px | L, µm | l, px | Pochodzenie |
|---|---:|---:|---:|---|
| A | 20 | 8 | 60 | wspólna skala i kierunek |
| B | 40 | 8 | 120 | wspólna skala i kierunek |
| C | 30 | 12 | 90 | wspólna skala i kierunek |
| D | 50 | ? | 100 | nieznana etykieta |
| E | 40 | 20 | ? | brak długości odcinka |

1. Oblicz c i d w A, B i C. Podaj jednostki, nie zaokrąglaj liczb całkowitych.
2. Porównaj A i B. Który odcinek na ekranie jest większy? Który reprezentuje większą długość? Nie zakładaj tożsamości obiektu tylko z powodu równego wyniku.
3. Dla D i E określ, które obliczenia są możliwe, a które nieustalone. Nie zastępuj nieznanych wartości przez zero.
4. Redaktor wpisuje „B przedstawia dwukrotnie większy obiekt niż A”. Zastąp ten opis poprawnym zdaniem o tym, czego dowodzi porównanie liczb.

Zachowaj w tabeli osobne kolumny b, L, l, c i d. Współczynnik c ma jednostkę µm/px, podczas gdy d ma jednostkę µm. Jeśli podasz c jako samą liczbę, inna osoba nie będzie wiedziała, czy przeliczenie dotyczy milimetrów, mikrometrów czy kolejnych pikseli. W stacji oceniany jest zapis rozumowania, nie tempo liczenia.

## 🧩 Stacja 2. Zmiana wersji i pasek skali

| Wersja | Operacja z opisu | b, px | L, µm | l, px |
|---|---|---:|---:|---:|
| F0 | wyjściowa, prawidłowa | 30 | 12 | 90 |
| F1 | kopia F0 2x obu długości | 60 | 12 | 180 |
| F2 | kopia F1 z wklejonym paskiem F0 | 30 | 12 | 180 |
| F3 | tylko kadrowanie F1, bez skalowania odcinka i paska | 60 | 12 | 180 |

1. Wylicz d dla F0, F1 i F3. Wskaż, które przekształcenie zmienia wygląd na ekranie, ale zachowuje proporcje.
2. Wylicz wynik mechanicznego użycia błędnego paska w F2 i porównaj go z udokumentowanym d F1. Nie przedstawiaj błędnego obliczenia jako wyniku pomiaru.
3. Napisz, dlaczego samo kadrowanie F3 nie zmieniło d, lecz mogło usunąć kontekst innych elementów. Nie wywodź ze zdjęcia po kadrowaniu informacji o elementach poza jego polem.
4. Zaproponuj krótką etykietę pod F2, która ujawnia błąd pochodzenia paska i wskazuje możliwość odwołania do poprawnego poprzedniego rekordu zamiast cichej korekty.

Harmonijne wizualnie zestawienie nie gwarantuje prawidłowej skali. Dwa identyczne graficznie paski mogą oznaczać różne odległości lub pochodzić z różnych wersji. Odpowiedzialność redaktora polega na opisaniu przekształcenia i zachowaniu kontekstu. W naszym modelu wszystkie operacje są dane w opisie; nie wykonuj rzeczywistej obróbki zdjęć.

## 🧩 Stacja 3. Dwie osie

Karta G0 ma dwa paski: w poziomie 40 px = 20 µm, w pionie 30 px = 15 µm. Odcinki jednego umownego prostokąta mają długości 80 px poziomo i 60 px pionowo. G1 jest obrazem po rozciągnięciu poziomym 2x, bez zmiany pionu, a oba paski zmieniono wraz z obrazem zgodnie z opisem. W G2 przekazano jedynie poziomy pasek i dwa odcinki z G1: brak informacji o pionowej skali i transformacji, gdy arkusz G2 oceniamy samodzielnie.

1. Oblicz dwa współczynniki c poziomy i pionowy G0 oraz reprezentowane długości.
2. Dla G1 wpisz nowe długości pasków i odcinków, policz dwa c i dwa d. Wyjaśnij różnicę między geometrią rysunku a reprezentowaną geometrią umownego obiektu.
3. Dla samodzielnej karty G2 rozpoznaj, którą długość można obliczyć bez dodatkowych metadanych. Nie wnioskuj o pionie z poziomej kreski bez założenia jednolitej skali.
4. Przygotuj dwuwierszowy podpis z wyjaśnieniem, dlaczego równość wartości poziomej i pionowej skali w G0 nie może być automatycznie przeniesiona na G1 lub G2.

Współczynnik c dotyczy rozpatrywanej osi. Nawet przy równych początkowych c każda różna transformacja osi może zmienić te wartości na obrazie. W G1 wiemy, co stało się z obiema osiami, ponieważ zadanie to podaje. W samodzielnej karcie G2 wolno użyć wyłącznie zawartych tam danych; wiedza o pochodzeniu byłaby dodatkową informacją, którą należałoby jawnie dołączyć.

## 🧩 Stacja 4. Wielkość a widoczność szczegółu

W trzech fikcyjnych schematach zawarto taką informację:

| Karta | Liczba wyraźnie rozdzielonych znaków | Relacja do poprzedniego obrazu |
|---|---|---|
| H0 | 1 | pojedynczy złączony obszar |
| H1 | 1 | powiększona kopia H0 bez niezależnej informacji |
| H2 | 2 | niezależnie przygotowany schemat z dwoma rozdzielonymi znakami |

Nie wiemy, jakie elementy reprezentował H0. Nie podano właściwości rzeczywistego urządzenia, rozmiarów obiektów, warunków wykonania obrazu ani pomiarów. Rozdzielczość nie jest tu wartością w jednostkach długości; mamy jedynie opis trzech papierowych kart.

1. Wskaż, które karty są związane relacją kopii i które wnosi odrębną reprezentację. Przedstaw to w diagramie strzałek.
2. Czy H1 pozwala stwierdzić, że złączony obszar H0 składał się dokładnie z dwóch obiektów? Odpowiedz z uzasadnieniem.
3. Co można powiedzieć o liczbie widocznie rozdzielonych znaków w H2, a czego nie można powiedzieć o H0 bez informacji o tożsamości obszaru i sposobie jego przedstawienia?
4. Oceń zdanie „H1 ma więcej pikseli, więc jego rozdzielczość wzrosła i możemy mierzyć mniejsze struktury”. Zapisz poprawiony komentarz zgodny z modelem.

Jeżeli powiększona kopia wygląda ostrzej z powodu wyświetlania, nadal nie oznacza to dostępu do nowych niezależnych informacji. Nie utożsamiaj subiektywnej czytelności obrazu z fizyczną zdolnością rozróżniania szczegółów. W tej stacji oceniamy argumentację, nie jakość wzroku uczestnika.

## 🧩 Stacja 5. Rachunek zakresu i redakcja podpisu

W fikcyjnej karcie J1 prawidłowa pozioma skala ma b = 50 px i L = 10 µm, a odcinek jest zaznaczony w dokumentacji jako 100 px z granicami od 95 do 105 px. Granice są umownymi wariantami odczytu, nie zmierzonym błędem urządzenia. W J2 istnieje obraz podwojony wraz z paskiem, a ktoś usunął podpis L. W J3 pokazano tylko fragment J1 z prawidłowo zachowaną poziomą skalą i zaznaczonym odcinkiem; nie wiadomo nic o fragmencie poza kadrem.

1. Oblicz d dla 100 px i zakres reprezentowanych długości dla 95–105 px przy podanej skali J1.
2. W samodzielnej karcie J2 ustal, jakiej informacji potrzebujesz, aby wykonać przeliczenie; nie wymyślaj nowej etykiety. Jeśli przytoczysz J1 jako wcześniejszą kartę, podaj jawnie relację wersji, nie udawaj odczytu niezależnego J2.
3. Dla J3 napisz ograniczony opis: co pozostaje w zakresie rysunku, czego o pozostałej części nie można stwierdzić.
4. Redaktor proponuje podpis: „Powiększony obraz ujawnia dokładny rozmiar i rodzaj struktury biologicznej”. Zastąp go podpisem odnoszącym się tylko do rachunku i danych papierowych, bez przypisywania rodzaju struktury.

## 🔗 Źródła i materiały uzupełniające

1. OpenStax, [Biology 2e, 4.1 Studying Cells](https://openstax.org/books/biology-2e/pages/4-1-studying-cells), EN, podręcznik akademicki, rozróżnienie powiększenia i rozdzielczości. Nie kopiowano obrazów.
2. Nikon MicroscopyU, [Scale bar](https://www.microscopyu.com/glossary/scale-bar), EN, słownik pojęć optyki, definicja paska skali. Materiał producenta służy wyłącznie terminologii.

| Materiał | Język, wydawca, data | Zastosowanie |
|---|---|---|
| [Wirtualny mikroskop – Liść](https://zpe.gov.pl/a/symulacja-interaktywna-ii/DR1RwNI3a) | PL, ZPE, data niepotwierdzona | Kontekst dydaktyczny powiększenia; nie wykonujemy pokazanych czynności |
| [Mikroskop](https://edu.ceskatelevize.cz/video/8910-mikroskop) | CZ, Česká televize, data niepotwierdzona | Wprowadzenie do pojęcia obrazu mikroskopowego |
| [Využití mikroskopu](https://edu.ceskatelevize.cz/video/11496-vyuziti-mikroskopu) | CZ, Česká televize, data niepotwierdzona | Kontekst nauki o narzędziu obrazowania |
| [Introduction to Microscopy](https://www.youtube.com/watch?v=KKKg9ligR_k) | EN, Universitat Politècnica de València, około 2016 | Terminologia rodzajów mikroskopii, na podstawie publicznego opisu |

Zweryfikowano adresy i publiczne opisy 26.12.2026; nagrań nie odtwarzano, napisów ani licencji konkretnych mediów nie potwierdzono. Nie pobierano grafik i materiałów, podpisy i schemat są autorskie. Nie ma wymogu korzystania z filmów.

## 📥 Materiały

- [Pakiet H5P – mapa skali i rozdzielczości](../../h5p/4_1_skala_i_rozdzielczosc.h5p) cztery hotspoty, cztery fazy, animacja jednorazowa i trzy pytania; statycznie zweryfikowany, bez potwierdzonego renderu Moodle.
- [Bank 12 oryginalnych pytań GIFT](../../question-bank/4_1.gift), format statycznie sprawdzony.
- Zamiast animacji przeczytaj kolejno: pasek 20 px = 10 µm; odcinek 60 px → 30 µm; po dwukrotnym skalowaniu 120 px i 40 px nadal dają 30 µm; powiększona kopia nie wnosi niezależnych szczegółów.

Oddaj tabelę odpowiedzi i podpisy do recenzji prowadzącego; nie dołączaj obrazów rzeczywistych osób lub preparatów.
