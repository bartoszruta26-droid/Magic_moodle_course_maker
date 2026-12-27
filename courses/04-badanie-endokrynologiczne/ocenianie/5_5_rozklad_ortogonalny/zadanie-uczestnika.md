# 5.5. Zadanie oceniane: współrzędne w ortogonalnej bazie i pozostałość

## 🎯 Zakres i cel

Program 5.5 obejmuje pojęcia dotyczące reprezentacji informacji w metodach obrazowych. Niniejsze niezależne zadanie sprawdza wyłącznie matematyczną umiejętność rozkładania fikcyjnego wektora względem podanych ortogonalnych wzorców i określania, jaką informację zachowuje taki rozkład. Nie uczymy się działania aparatu, uzyskiwania obrazów, obróbki sygnału, częstotliwości, parametrów urządzeń, protokołów MRI, wnioskowania klinicznego, diagnozowania ani rzeczywistych procedur. Nie korzystamy z obrazów pacjentów lub innych rzeczywistych materiałów. Każdy numer w zadaniu jest umowną współrzędną na papierowej karcie z matematycznego katalogu; nie ma jednostki fizycznej. Nie należy przenosić liczbowych ilustracji na żadne badanie. Pakiet oceniany odnosi się do elementarnego rachunku, nie do formalnych uprawnień klinicznych.

Po wykonaniu zadania uczestnik powinien potrafić:
- sprawdzić, czy dwa podane niezerowe wzorce są ortogonalne;
- wyznaczyć współczynniki rozkładu względem ortogonalnych wzorców, uwzględniając ich długości;
- odtworzyć pełny zapis wektora, jeżeli wzorce tworzą pełną bazę;
- odróżnić rzut na rozpiętą podprzestrzeń od pełnego wektora i obliczyć pozostałość;
- rozpoznać, dlaczego prosta formuła odczytywania współczynników nie działa dla dowolnych nieortogonalnych wzorców;
- określić granicę możliwego odtwarzania, gdy zachowano tylko część współczynników.

## 📖 Pojęcia i oznaczenia

W fikcyjnej kartotece każdy wektor jest uporządkowaną listą liczb: na przykład (2,1) oznacza pierwszy wpis równy 2 i drugi równy 1. Nie są to dane pomiarowe ani współrzędne obiektu rzeczywistego. Dwa trzywyrazowe wektory porównujemy wyłącznie przy zachowaniu tego samego porządku składowych.

Iloczyn skalarny dwóch dwuelementowych wektorów jest sumą iloczynów odpowiadających sobie współrzędnych. Jeśli x=(a,b), y=(c,d), to x·y=ac+bd. Analogicznie dla trzech wpisów dodajemy trzy odpowiadające sobie iloczyny. Jeśli dwa niezerowe wektory mają iloczyn skalarny zero, są ortogonalne według tego zwykłego iloczynu skalarnego. W przypadku dwóch lub większej liczby wzorców ortogonalność w zbiorze oznacza, że każda odrębna para ma zerowy iloczyn skalarny.

Długość wektora do kwadratu jest jego iloczynem skalarnym z samym sobą. Dla wzorca u=(1,1) mamy u·u=2, dla v=(2,0) mamy v·v=4. Oba są niezerowe, ale nie mają długości 1. Wektor niezerowy zawsze ma dodatnią długość do kwadratu. Wzorzec zerowy nie może być członem bazy; iloczyn skalarny wektora zerowego z każdą kartą jest zero, ale nie dostarcza on niezależnego kierunku rozkładu.

Jeżeli niezerowe wzorce u oraz v są ortogonalne i w=(αu+βv), to w·u=α(u·u) oraz w·v=β(v·v). Składnik z innym wzorcem znika dzięki ortogonalności. Otrzymujemy zatem α=(w·u)/(u·u) i β=(w·v)/(v·v). To jest istotna właściwość, której dotyczy ćwiczenie. Nie jest to miara podobieństwa opisu ani porównanie cechy dwóch obserwacji. Wyznaczamy współczynniki rekonstrukcji konkretnego wektora. Dla wzorców o długości jednostkowej mianownik wynosi 1; wtedy wystarcza sam iloczyn skalarny. Dla wzorców o dowolnych różnych długościach potrzebny jest odpowiedni dzielnik.

Jeżeli dwa wzorce u,v rozpinają cały zbiór wektorów dwuelementowych, odtworzone αu+βv jest dokładnie równane w. W zbiorze wektorów trójelementowych dwa niezerowe ortogonalne wzorce nie stanowią pełnej bazy całej przestrzeni. Można obliczyć część p=αu+βv, a potem pozostałość r=w−p. Zależność w=p+r odzyskuje pełną listę. Dla rozpatrywanego ortogonalnego zestawu r jest ortogonalna do obu wzorców. Nie znaczy to, że jej współrzędne są zerowe. Odtworzenie części p nie musi być identyczne z w.

| Zapis | Znaczenie |
|---|---|
| w·u | suma iloczynów odpowiadających współrzędnych |
| u·u | kwadrat długości wzorca |
| α | współczynnik wzorca u w rzucie |
| p | część odtwarzana z zachowanych wzorców |
| r | różnica w−p, poza wybraną podprzestrzenią |

Współczynniki zależą od wybranej bazy oraz jej skali. Dwa różne zestawy współczynników mogą reprezentować ten sam w, jeśli należą do różnych baz. Również dwie różne karty w mogą mieć te same współczynniki w częściowej reprezentacji, gdy różnią się pozostałością. Oba fakty wymagają zachowania opisu bazy i zakresu rekonstrukcji.

![Cztery pola: karta, wzorce, współczynniki i pozostałość](../../materialy/5_5_rozklad_ortogonalny.svg)

```mermaid
flowchart TD
 A["Wektor w i wzorce"] --> B["Sprawdź ortogonalność i niezerowość"]
 B --> C["Oblicz współczynniki"]
 C --> D["Odtwórz część p"]
 D --> E["Pozostałość w minus p"]
```

Alternatywa: najpierw sprawdź warunki dotyczące wzorców, potem oblicz współczynniki z iloczynów skalarnych i kwadratów długości. Odtwórz sumę wzorców, porównaj ją z pierwotną kartą i zapisz pozostałość. [Ćwiczenie H5P](../../h5p/5_5_rozklad_ortogonalny.h5p) przedstawia cztery pola odkrywania, fazy i animację bez dźwięku oraz wybory z wyjaśnieniami. Papierowa wersja jest równoważna dydaktycznie.

## 📝 Przykład rozwiązany

W fikcyjnej kartotece wybieramy u=(1,1), v=(1,−1), w=(6,2). Obliczamy u·v=1−1=0, u·u=v·v=2. Iloczyny w·u=8 i w·v=4 dają współczynniki α=4, β=2. Odtworzenie αu+βv=(4,4)+(2,−2)=(6,2), dokładnie w. Pozostałość jest (0,0). Zwróć uwagę, że w·u=8 nie jest współczynnikiem α, ponieważ wzorzec nie ma długości jednostkowej. 

Teraz w fikcyjnej kartotece trójelementowej mamy u=(1,1,0), v=(1,−1,0), w=(6,2,7). Iloczyny i współczynniki pozostają takie same. Część odtworzona p=(6,2,0), ale pozostałość r=(0,0,7). Iloczyny r·u oraz r·v wynoszą zero. Mimo zgodności obu odczytów nie odzyskaliśmy trzeciej współrzędnej z tych dwóch wzorców. Jeśli zostanie zachowany tylko α=4 i β=2, można odtworzyć p, lecz nie pełne w bez dalszej informacji. Wektor (6,2,−5) dałby dokładnie te same współczynniki, ale inną pozostałość.

## 🔎 Kontrola wyniku bez ponownego rozwiązywania całego zadania

W tym zestawie każda rekonstrukcja jest sprawdzalna przy pomocy kilku odrębnych pytań. Po pierwsze, czy podano wszystkie wzorce i ich właściwą kolejność? Po drugie, czy każdy współczynnik został przypisany właściwemu wzorcowi? Po trzecie, czy obliczona suma rzeczywiście ma współrzędne deklarowane w odpowiedzi? Po czwarte, jeśli użyto bazy niepełnej, czy zapisana pozostałość wraz z sumą daje źródłową kartę? Każde z tych pytań ma inną rolę. Dodatkowe sprawdzenie r·u i r·v potwierdza ortogonalność pozostałości do wykorzystanych wzorców, ale nie potwierdza kompletności oryginalnego zapisu, gdy sam wektor wejściowy jest nieznany.

Warto zauważyć, że długość wektora odtwarzanego zależy łącznie od długości wzorców i wielkości ich współczynników. Dla pary ortogonalnej kwadrat długości p jest sumą kwadratów długości składników αu i βv. Jeżeli wzorce są jednostkowe, stanowi to sumę kwadratów samych współczynników; w przeciwnym razie każdy jest ważony odpowiednim kwadratem długości wzorca. Nie jest potrzebne zapamiętywanie tego jako dodatkowej reguły. Rozpisanie iloczynu skalarnego p·p pokaże, że dwa składniki mieszane wynoszą zero. W stacji 2 użyj tej dodatkowej kontroli, by zweryfikować odtworzoną listę. Nie jest to fizyczna energia ani charakterystyka badania: tylko tożsamość w zwykłej przestrzeni liczb.

## 🧩 Sześć stacji ocenianych

Wykorzystuj tylko tabelki i rachunek pisemny. Przy każdym zadaniu podaj obliczenia oraz uzasadnij, jaki typ informacji odtworzyłeś. Nie wprowadzaj rzeczywistych danych, materiałów lub urządzeń.

### Stacja 1. Warunek ortogonalności

Rozważ trzy pary wzorców: A: (1,2), (2,−1); B: (2,1), (1,1); C: (0,0), (1,−1). Dla każdej oblicz iloczyn skalarny wzorców oraz ich kwadraty długości. Wskaż parę, w której oba wzorce są niezerowe oraz ortogonalne. Czy zerowy iloczyn w parze C wystarcza do zastosowania wzoru na współczynnik? Wyjaśnij działanie mianownika. Dla pary B wskaż, dlaczego nie wolno po prostu przyjąć wzoru α=(w·u)/(u·u) jako dokładnego współczynnika rozkładu w pełnej bazie tej pary. Nie obliczaj przybliżeń rzeczywistych sygnałów; chodzi wyłącznie o algebraiczne założenia.

### Stacja 2. Baza pełna o nierównych długościach

Weź u=(2,0), v=(0,3) oraz w=(8,−6). Sprawdź ortogonalność, policz oddzielnie kwadraty długości i iloczyny w z oboma wzorcami. Wyznacz α i β. Następnie odtwórz w z otrzymanych współczynników, wykaż zgodność obu współrzędnych. Porównaj to z błędnym przepisaniem samych dwóch iloczynów skalarnych jako współczynników. Ustal, jaki wektor zostałby wówczas otrzymany. Uzasadnij, dlaczego mianowniki 4 i 9 są częścią wzoru, a nie dodatkowym dowolnym przelicznikiem.

### Stacja 3. Zmiana skali wzorca

Wektor w=(5,1) rozkładamy najpierw względem u=(1,1), v=(1,−1), a potem względem U=2u, V=3v. Oblicz współczynniki dla każdej pary. Porównaj je oraz odtworzone wektory. Czy identyczny wektor wejściowy musi mieć identyczne współczynniki w obu systemach? Wyjaśnij na podstawie rekonstruowania sumy. Następnie zastąp U wzorcem −2u, zostawiając V bez zmiany. Sprawdź, jaki współczynnik zmieni znak. Zaznacz, że wektor w nie został zmieniony, tylko jego reprezentacja.

### Stacja 4. Podprzestrzeń i pozostałość

Dane są u=(1,1,0), v=(1,−1,0), w=(9,3,−4). Ustal współczynniki, odtworzoną część p i pozostałość r. Sprawdź oba iloczyny skalarne r·u, r·v. Czy ortogonalność pozostałości oznacza, że można odrzucić ją jako nieważną część katalogu? Wykaż, jak połączenie p i r daje pełny w. Podaj jeszcze jeden wektor o tych samych współczynnikach i innej pozostałości. W raporcie nazwij dokładnie, które dwie składowe pierwotnej karty odzyskano, a której nie można ustalić na podstawie samych współczynników.

### Stacja 5. Nieortogonalne wzorce

Weź u=(1,0) i v=(1,1), w=(4,2). Oblicz iloczyn u·v. Najpierw rozwiąż równanie w=αu+βv przez porównanie obu współrzędnych. Następnie sprawdź, jaki wynik otrzymałby ktoś, kto bez sprawdzenia ortogonalności użył α=(w·u)/(u·u) i β=(w·v)/(v·v). Odtwórz wektor z błędnie otrzymanych współczynników i porównaj z w. Wyjaśnij, dlaczego prosta ekstrakcja z pojedynczego iloczynu skalarnego zawiodła w tej parze, mimo że oba wzorce są niezerowe i mają różne kierunki. Nie próbujemy automatycznego dopasowania; wykorzystujemy wyłącznie dwa równania pisemne.

### Stacja 6. Niedostarczona składowa pełnej bazy

W fikcyjnym katalogu podano pełną bazę u=(1,1,0), v=(1,−1,0), t=(0,0,2). Etykieta współczynników ma trzy pola α,β,γ. Pierwsze dwa wynoszą 5 i 1, trzecie oznaczono znakiem zapytania. Sprawdź ortogonalność wszystkich par. Odtwórz część wyznaczoną przez α i β; zapisz rodzinę pełnych wektorów w zależności od γ. Wybierz dwie różne liczby γ i oblicz odpowiadające im w. Następnie rozważ przypadek, w którym dostarczono dodatkową informację w·t=12. Odzyskaj γ i cały wektor. Zapisz krótki raport odróżniający stan przed uzyskaniem dodatkowego zapisu od stanu po jego dostarczeniu.

## 📚 Źródła i materiały uzupełniające

- MIT OpenCourseWare, [Lecture 26: The Projection Formula](https://live.ocw.mit.edu/courses/res-18-011-algebra-i-student-notes-fall-2021/mit18_701f21_lect26.pdf), USA, EN, 2021: formuła rzutu względem bazy ortogonalnej.
- MIT OpenCourseWare, [Orthogonal Vectors and Subspaces](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/orthogonal-vectors-and-subspaces/), USA, EN, 2011: pojęcia algebraiczne.
- Khan Academy, [Introduction to orthonormal bases](https://www.youtube.com/watch?v=7BFx8pt2aTQ), USA, EN, ok. 2009, dzień niepotwierdzony; wprowadzenie do pojęcia ortonormalnej bazy.
- MatesTodoLoCura, [Base ortogonal y combinación lineal](https://www.youtube.com/watch?v=SaovlxC1wiM), ES, 06.04.2020, afiliacja i region niepotwierdzone; uzupełnienie matematyczne.
- NPTEL, Indian Institute of Science, Bengaluru, [Lec 19 Construction of Orthogonal Basis](https://www.youtube.com/watch?v=joUxO822okk), Indie, metadane EN, 22.07.2025; wykład o konstrukcji baz, rozszerzenie dla chętnych.

Publiczne metadane sprawdzono 27.12.2026. Nie potwierdzono odtwarzania, napisów, dostępu regionalnego ani otwartej licencji filmów. Nie kopiowano grafik, treści nagrań ani muzyki. Oryginalny diagram i animacja odnoszą się wyłącznie do fikcyjnego katalogu. H5P nie był testowany w działającym Moodle.