# 5.5 — Praktyka formująca: dwie osie skali i zachowanie kształtu

> 🧩 Samodzielna aktywność nieoceniana. Praktyka dotyczy ogólnej geometrii ilustracji oraz granic porównywania przedstawień. Wszystkie prostokąty są papierowymi metkami wystawy, liczby oznaczają umowne kratki. To nie są obrazy ultrasonograficzne ani dane medyczne. Nie jest to instrukcja badania, używania urządzeń, rozpoznawania zmian ani postępowania klinicznego. Właściwe zastosowanie medyczne wymaga odrębnej kompetencji i nadzoru.

## 🎯 Cel

Po wykonaniu ćwiczeń uczestnik potrafi oddzielić zachowanie kształtu od zachowania pola, wykazać różnicę między skalą poziomą i pionową, odwrócić znaną transformację oraz wskazać, czego nie sposób ustalić na podstawie samego pola. Jest to kompetencja krytycznego czytania reprezentacji graficznych związana z tematem 5.5 kursu. Nie ćwiczymy oceny rzeczywistych zdjęć: analogią są wyłącznie plansze edukacyjne. Na wystawie organizatorzy wielokrotnie przerysowują ten sam projekt symbolu na papier o różnych proporcjach. Naszym zadaniem jest odtworzenie opisu geometrii metek, nie ocena ich wartości artystycznej.

Przygotuj kartkę w kratkę, ołówek i osobną kartę na odpowiedzi. Każde zadanie rozwiąż w trzech krokach: nazwij wielkość, pokaż obliczenie wraz z kierunkiem przekształcenia, dopisz ograniczenie. Możesz wykonać wszystkie polecenia tekstowo. Zamiast rysunku zapisz parę wymiarów i opis zachowanych proporcji. Klucz otwórz dopiero po samodzielnej pracy. Nie potrzebujesz zdjęć, programów, urządzeń, żadnych rzeczywistych obserwacji.

## 📐 Dwie osie i trzy różne rodzaje zgodności

Metka o szerokości w i wysokości h ma pole P=w·h. Jej proporcja R=w/h jest bezwymiarowa. W modelu dodatnich boków prostokąta mnożymy szerokość przez a, wysokość przez b; a oraz b są dodatnie. Nowa metka ma w'=aw, h'=bh. Zależności P'=abP i R'=(a/b)R wynikają wprost z przemnożenia oraz dzielenia. Jest to matematyczna treść modelu, nie empiryczny opis jakiejkolwiek aparatury. Zapis a=2 oznacza dwa razy większą szerokość, a nie dodanie dwóch kratek; b=1/2 oznacza połowę wysokości.

Gdy a=b, zachowane są proporcje, czyli prostokąty są podobne; pole jest mnożone przez a². Gdy ab=1, zachowane jest pole, ale tylko przy a=b=1 zachowane będą jednocześnie takie same dodatnie wymiary. Gdy a≠b, proporcja ulega zmianie. Są to oddzielne własności: szczególny przypadek może spełniać jedną, dwie albo żadnej. Zgodność powierzchni nie dowodzi podobieństwa. Podobieństwo nie dowodzi identycznej wielkości. Zgodność szerokości nie dowodzi zgodności wysokości.

Wyobraź sobie napis na prostokątnej kartce: jeśli ktoś rozciągnie wyłącznie szerokość, dwie poziome kreski zmienią odległości inaczej niż dwie kreski pionowe. Pole kartki jest nadal liczbą, lecz liczba nie niesie pełnej informacji o kształcie ani rozmieszczeniu znaków. W modelu prostokątów świadomie orientujemy osie i nie zakładamy obrotów. Prostokąt 3×5 oraz 5×3 mogą być tym samym kształtem po obrocie; nie są jednak tym samym uporządkowanym opisem szerokości i wysokości. Jeżeli w archiwum zmieniono orientację, potrzebny jest odrębny zapis tej zmiany.

| Właściwość | Co porównać? | Czego nie gwarantuje? |
|---|---|---|
| Pole | iloczyn boków | proporcji boków |
| Proporcja | iloraz szerokości i wysokości | pola ani rozmiaru |
| Szerokość | pierwszy wymiar w ustalonej osi | wysokości |
| Pełny opis wymiarów | obie liczby wraz z osiami | położenia znaków wewnątrz |
| Odwracalność modelu | obie dodatnie skale zapisane dla tej samej wersji | informacji, których nigdy nie zapisano |

## 🗺️ Mapa pracy

![Autorska infografika: prostokąt 4×2 przechodzi w 8×4, 8×1 albo 4×2; każdy wynik ma odrębnie opisane pole i proporcję.](5_5_praktyka_dwie_osie_skali.svg)

```mermaid
flowchart TD
 A["📄 Metka źródłowa w,h"] --> B["Dwie osie: a,b"]
 B --> C["Nowe w'=aw, h'=bh"]
 C --> D["Pole: mnożnik ab"]
 C --> E["Proporcja: mnożnik a/b"]
 D --> F["Porównaj oddzielnie"]
 E --> F
 F --> G["Zapisz zakres i niepewność"]
```

Alternatywa tekstowa: najpierw ustal wymiary i ich osie. Następnie ustal dwa mnożniki. Oblicz nowe wymiary, pole oraz proporcję. Porównaj obie własności oddzielnie. Jeśli brakuje wartości, nie odtwarzaj ich na podstawie wyglądu.

## ✍️ Przykład rozwiązany krok po kroku

Archiwum zawiera metkę K o wymiarach 6×4. Reprodukcja S powstała po zmianie obu osi dwukrotnie. Reprodukcja T powstała po zmianie szerokości trzykrotnie i wysokości do jednej trzeciej.

1. Źródło: P=24 kratek kwadratowych, R=6/4=1,5. Oznaczenie kratki kwadratowej odnosi się do pola, a nie długości.
2. S: w'=12, h'=8. Pole 96, proporcja 1,5. Mnożnik pola 4 i mnożnik proporcji 1. S jest podobna do K i ma większą powierzchnię.
3. T: w'=18, h'=4/3. Pole 24, proporcja 18/(4/3)=13,5. Mnożnik pola 1, proporcji 9. T zachowuje pole, nie zachowuje proporcji. Ułamek w wysokości jest dozwolony w papierowym modelu.
4. Odwrotność: z T umiemy odzyskać 18/3=6 oraz (4/3)/(1/3)=4, bo znamy oba mnożniki. Gdyby etykietka zawierała jedynie P=24, nie ustalilibyśmy, czy źródłem było 6×4, 8×3 lub jeszcze inny prostokąt.
5. Krótki wpis: „S ma zgodne proporcje z K; T ma zgodne pole z K. T nie jest kopią podobną. Obie rekonstrukcje są możliwe tylko w zadanym modelu z zapisanymi mnożnikami”.

Zauważ, że nie obliczaliśmy skali z samego odczucia szerokości. Zależność między opisami została określona na podstawie fikcyjnych danych wejściowych. Dla realnej grafiki obserwator może nie znać mechanizmu powstania reprezentacji. Wtedy nie wydaje orzeczenia o jej źródle.

## 🛠️ Stacja 1. Trzy kopie o różnych własnościach

Załóż, że wystawa używa czterech wersji metki A, wszystkie odnoszą się do jednego projektu i są zapisane w tej samej orientacji. Oryginał ma 8×6. B jest kopią o mnożnikach 2 i 2. C ma mnożniki 2 i 1/2. D ma mnożniki 1 i 3. Zamiast oceniać ilustracje wzrokowo, przygotuj kartę porównawczą.

1. Wypisz wymiary, pole i proporcje wszystkich czterech metek. Jeśli proporcja jest ułamkiem, nie zaokrąglaj przed porównaniem.
2. W osobnej kolumnie zapisz zgodność pola oraz zgodność proporcji każdej kopii z A: tak lub nie. Wyjaśnij różnicę w dwóch zdaniach.
3. Organizator twierdzi, że podobna metka zawsze ma to samo pole. Z kontrprzykładu B ułóż grzeczne, precyzyjne sprostowanie zawierające dwie liczby.
4. Narysuj A i C na osobnych siatkach lub zapisz pary wymiarów. Nazwij, która oś została powiększona, a która zmniejszona. Dopisz, czy identyczność pola wystarczy, by uznać metki za zamienne.

## 🧮 Stacja 2. Ten sam obszar, wiele proporcji

Do katalogu wpłynęło pięć karteczek o polu 36. Uporządkowane wymiary są następujące: K 6×6, L 9×4, M 12×3, N 18×2, O 4×9. Projektant chce z K uzyskać każdą kopię przez skalowanie dwóch osi. Wymiary i kierunki są podane, żaden obrót nie ma miejsca.

1. Przelicz mnożniki szerokości i wysokości dla L, M, N oraz O względem K. Sprawdź iloczyn każdej pary mnożników.
2. Oblicz proporcje oraz uporządkuj metki według R rosnąco. Nie sortuj według pola, bo pola się nie różnią.
3. Wyjaśnij, dlaczego pary L oraz O mają ten sam obszar i odwrotne proporcje, ale ich wpisy w katalogu nie są identyczne. Rozważ osobno możliwość obrotu i warunek zachowania orientacji.
4. Wymyśl jeszcze dwa dodatnie zestawy wymiarów o polu 36. Jeden ma zawierać ułamkową długość. Zapisz, czy pole pozwala ustalić konkretną proporcję.

## 🔄 Stacja 3. Odwrócenie i zmiana wersji

Pracownia ma metkę X, której wymiary zaginęły, ale znana jest wersja Y: 15×8. Y otrzymano przez mnożniki a=3, b=2. Następnie z Y wykonano Z przez a=1/5, b=3/2. To wyłącznie model geometryczny: wszystkie metki pozostają rozciągnięciami osiowymi.

1. Odzyskaj X z Y, zapisując odwrotności mnożników i sprawdzając wynik przez przejście w przód.
2. Oblicz wymiary Z. Wyznacz łączny mnożnik szerokości oraz wysokości od X do Z i potwierdź zgodność obu sposobów liczenia.
3. Oblicz cztery wielkości: pole X, pole Z, mnożnik pola X→Z oraz mnożnik proporcji X→Z. Uzasadnij niezgodność jednej lub obu własności.
4. Druga pracownia opisuje Z jako kopię Y uzyskaną przez jednolitą skalę 1/5. Wskaż przedmiot pomyłki i popraw opis bez zmiany danych.

## 🧠 Stacja 4. Brakująca skala i granica odtworzenia

W pudełku pozostała tylko metka P: 10×4. Wiadomo, że szerokość papierowego pierwowzoru podwojono, ale mnożnika wysokości nie zapisano. Nie wolno zakładać, że skale były takie same. Dwa świadectwa podają różne możliwości: wysokość źródłowa miała wynosić 2 albo 8 jednostek. Żadne nie ma potwierdzenia.

1. Ustal jednoznacznie szerokość pierwowzoru. Dla obu możliwych wysokości oblicz odpowiedni mnożnik pionowy.
2. Oblicz pole oraz proporcję obu możliwych pierwowzorów. Wykaż, że identyczna metka P może pochodzić z dwóch różnych opisów.
3. W osobnym wariancie wiadomo dodatkowo, że pierwowzór miał takie samo pole jak P. Ustal wówczas jego wysokość i odpowiedni mnożnik pionowy. Wskaż, jakie założenie stało się nową informacją.
4. Przygotuj dwuwierszowy komunikat archiwisty: odtworzenie pewne oraz nieustalone w wersji bez dodatkowej informacji. Nie wybieraj wygodniejszego wariantu bez podstawy.

## 🧾 Stacja 5. Własny kontrprzykład i audyt karty

Katalog zawiera notatkę: „Każda kopia w naszej kolekcji o takim samym polu jak oryginał zachowuje jego kształt, ponieważ powierzchnia jest miarą całej figury”. Napisz korektę opartą na prostych liczbach, nie na intuicji. Przyjmij metkę 5×3. Potem przyjmij inną metkę o tej samej proporcji, ale innym polu.

1. Zaproponuj dodatnie a oraz b tak, aby a·b=1 i a≠b. Oblicz wynikową parę wymiarów i sprawdź oba kryteria. Wybierz inne wartości niż we wcześniejszych stacjach.
2. Zbuduj metkę podobną do 5×3, ale o odmiennym polu. Pokaż, że ta konstrukcja obala wniosek w przeciwnym kierunku.
3. Wymyśl krótką etykietę z polami „wymiary źródła”, „mnożniki”, „wymiary kopii”, „pole”, „proporcja”, „ograniczenie”. Wypełnij ją dla jednego z własnych przykładów.
4. Napisz podsumowanie, które poda granicę stosowania modelu: co rzeczywiście wynika z wpisu, a czego nie odtwarza on o rozmieszczeniu znaków, sposobie powstania grafiki lub znaczeniu przedstawienia.

## 🎮 Interaktywna pracownia

Pakiet [Dwie osie skali](../h5p/5_5_praktyka_dwie_osie_skali.h5p) zawiera autorską planszę z czterema punktami odkrywania, cztery fazy obrazowe, krótki nierozpętlony GIF i trzy pytania z informacją zwrotną. Alternatywa bez animacji: źródło 4×2, kopia 8×4 (pole 32, R=2), 8×1 (pole 8, R=8), powrót do 4×2. Uczeń może przejść po kolei po opisach statycznych zamiast oglądać ruch. Pakiet jest szkicem repozytorium i został sprawdzony statycznie, nie zaimportowano go ani nie sprawdzono renderu w Moodle.

## 📚 Źródła matematyczne i dalsza nauka

- [Michigan State University, Connected Mathematics: Stretching and Shrinking](https://connectedmath.msu.edu/families/helping-with-math/7-3-stretching-and-shrinking.aspx) — EN, publiczne objaśnienie podobieństwa i skali pól, bez wskazanej daty. Źródło teorii. Własna generalizacja na dwie osie wynika z iloczynu i ilorazu boków.
- [University of Delaware, The Parameters of Transformational Geometry](https://www1.udel.edu/artsci/DTI/units/2011/03/Units/11.03.04.pdf) — EN, 2011, materiał dydaktyczny o dylatacji, podobieństwie i polu, wyłącznie link.
- [ORE, Z matematyką za pan brat](https://ore.edu.pl/wp-content/uploads/phocadownload/EFS/Kurkiewicz_matematyka.3.pdf) — PL, materiał programowy E. Kurkiewicz, rozdział o figurach podobnych. Licencję konkretnego dokumentu należy zweryfikować przed wykorzystaniem fragmentów.
- [Khan Academy — Scale factors and area](https://en.khanacademy.org/math/7th-grade-illustrative-math/unit-1-scale-drawings/lesson-6-scaling-and-area/v/scale-factors-and-area) — EN, wideo, publiczna karta materiału bez potwierdzonej daty ani licencji konkretnego nagrania; punkt wyjścia do porównania jednolitej skali.
- [Fundacja Edukacja dla Przyszłości — Skalowanie a pole powierzchni](https://www.youtube.com/watch?v=P6dvIoUudVk) — PL, około 2018, opis wskazuje CC BY-NC-SA, wideo do powtórki skalowania; link bez pobierania.
- [Pi-stacja — Skala na planach i mapach #4](https://www.youtube.com/watch?v=2rNJHer4tno) — PL, około 2018, film o odczytywaniu skali; status licencji sprawdzić przed użyciem poza linkiem.

Wideo zweryfikowano na poziomie publicznych metadanych 27.12.2026, nie odtwarzano. Brak trafnych, pewnych zasobów w pozostałych językach nie jest powodem do wstawiania przypadkowych odnośników. Żadne z tych źródeł nie stanowi dowodu klinicznego. Grafika i animacja w pakiecie zostały wykonane od podstaw.

Przejdź do [klucza](5_5_praktyka_dwie_osie_skali_klucz.md) i [samosprawdzenia](5_5_praktyka_dwie_osie_skali_samosprawdzenie.md).
