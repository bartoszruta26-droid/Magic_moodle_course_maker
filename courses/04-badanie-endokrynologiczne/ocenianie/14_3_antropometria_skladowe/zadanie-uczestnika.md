# 14.3. Zadanie oceniane: antropometria — analiza składowych BMI i WHtR

🧮 **Cel:** oblicz dwa wskaźniki antropometryczne ze spójnych kart danych, rozróżnij wynik pochodny od pomiaru, wskaż ograniczenia interpretacji oraz przygotuj odtwarzalną notatkę. Czas 50 minut, kalkulator lub kartka. Oddaj arkusz obliczeń z uzasadnieniem. Rubryka zadania jest oddzielona od zestawu 12 pytań testowych. Wszystkie dane są wymyślone. Nie ważymy uczestników, nie mierzymy ich wzrostu ani talii, nie fotografujemy nikogo, nie wydajemy zaleceń i nie ustalamy rozpoznań. Stacja ocenia rachunek i jakość opisu, nie kwalifikacje medyczne.

## Teoria

BMI jest stosunkiem masy do kwadratu wysokości ciała. Jego jednostka to kg/m². WHtR jest stosunkiem obwodu talii do wysokości ciała. Obie długości muszą mieć tę samą jednostkę, która następnie się skraca. Współczynnik jest bezwymiarowy. Do BMI potrzebujemy masy i wzrostu, do WHtR talii i wzrostu. Nie da się przeliczyć jednego wskaźnika na drugi bez dodatkowych informacji. Błąd wspólnego pola wzrostu może wpłynąć na oba wyniki.

Wzrost zapisany w centymetrach przeliczamy przed podstawieniem do BMI na metry. Dla WHtR możemy obie składowe zapisać równie dobrze w centymetrach lub metrach. Nieznanej jednostki nie zgadujemy tylko dlatego, że wynik po takim zgadywaniu wygląda znajomo. Brak odczytu nie jest zerem. Mianownik obu wzorów musi być dodatni. Jeśli składowe pochodzą z różnych dat albo kart, wynik może być formalnie obliczalny, ale nie opisuje automatycznie spójnego zdarzenia. W tej stacji bieżące wskaźniki liczymy tylko z kompletu danych bieżących; inne rachunki oznaczamy jako hipotetyczne.

BMI nie jest bezpośrednim pomiarem masy tłuszczu, mięśni ani wody. WHtR jest dodatkowym oszacowaniem adipositas centralnej, a nie ilością tłuszczu trzewnego w kilogramach. NICE NG246 zaleca uwzględnianie WHtR w określonych zastosowaniach, m.in. dla dorosłych z BMI poniżej 35 kg/m² [1]. CDC i polskie NCEŻ podkreślają ograniczenia samego BMI [2, 4]. Dwa jednakowe wskaźniki nie dowodzą identyczności budowy ciała, czynności hormonalnej ani ryzyka zdrowotnego.

W przypadku dzieci i młodzieży arytmetyczny wzór BMI jest taki sam, ale sposób odniesienia do danych rozwojowych wymaga właściwego wieku, płci wykorzystywanej przez siatkę oraz źródła odniesienia, np. WHO dla 5–19 lat [3]. Dorosła kategoria liczbowa nie może być automatycznie przypisywana dziecku. Podanie poprawnego wyniku arytmetycznego i stwierdzenie, że brakuje informacji do dalszego odniesienia do siatki, nie jest sprzecznością.

## Przykład rozwiązany

Karta A: masa 72 kg, wzrost 180 cm, talia 90 cm. Przeliczamy wzrost na 1,80 m. BMI = 72/(1,80 × 1,80) = 72/3,24 ≈ 22,22 kg/m². WHtR = 90/180 = 0,50. Można to sprawdzić w metrach: 0,90/1,80 = 0,50. Zmiana jednostki obu długości nie zmienia wyniku. Użycie 90 cm i 1,80 m bez konwersji dawałoby liczbę 50, ale nie prawidłowy współczynnik bezwymiarowy.

Karta B: masa 50 kg, wzrost 150 cm, talia 75 cm. BMI = 50/(1,50 × 1,50) = 50/2,25 ≈ 22,22 kg/m². WHtR = 75/150 = 0,50. Obie karty mają te same wskaźniki przy różnych masach i wymiarach. Nie dowodzi to identyczności składu tkanek. Gdy ktoś przepisze z A do B wzrost 180 cm, z pozostałymi danymi B, otrzyma BMI około 15,43 i WHtR około 0,417. Oba wyniki mogą wyglądać rachunkowo spójnie, ale są efektem nieuprawnionego mieszania kart. Kontrola typowego zakresu liczby nie wystarcza do wykrycia każdego błędu źródłowego.

## 🗺️ Mapa pracy z kartą

```mermaid
flowchart TD
 A["Karta: identyfikator, data, masa, wzrost i talia"] --> B{"Jednostki i pochodzenie jasne?"}
 B -->|Nie| C["Zgłoś rozbieżność lub brak, nie zgaduj"]
 B -->|Tak| D["Ujednolić jednostki, zachować oryginał"]
 D --> E["Oblicz BMI i WHtR oddzielnie"]
 E --> F["Zapisz wynik z precyzją i ograniczeniem"]
 F --> G["Sprawdź zakres interpretacji i warunki porównania"]
 G --> H["Przekaż neutralny opis, bez rozpoznania"]
```

Alternatywa: najpierw sprawdź identyfikator, datę, masę, wzrost, talię oraz jednostki i pochodzenie danych. Jeśli istnieje rozbieżność lub brak, zaznacz to bez zgadywania. Gdy dane są spójne, ujednolić jednostki, zachowując oryginał. Oblicz oba wskaźniki oddzielnie, zapisz precyzję i ograniczenia, sprawdź zakres interpretacji i przekaż neutralny opis. Nie jest to algorytm kliniczny.

## ✍️ Zadanie samodzielne

Karty C1–C3 to odrębne modele geometryczne, nie rzeczywiste osoby. Karty D1 i D2 odnoszą się do dwóch dat jednego fikcyjnego rekordu, ale druga zawiera niepełne dane źródłowe. Karta E dotyczy fikcyjnego małoletniego i braku informacji potrzebnych do odniesienia do siatki. W żadnej karcie nie podano danych o składzie ciała ani badań hormonalnych.

| Karta | Masa (kg) | Wysokość | Talia | Kontekst |
|---|---:|---|---|---|
| C1 | 64 | 160 cm | 80 cm | kompletna |
| C2 | 81 | 1,80 m | 90 cm | kompletna |
| C3 | 81 | 180 cm | 99 cm | kompletna |
| D1 | 80 | 2,00 m | 100 cm | dzień pierwszy, warunki zapisane |
| D2 | 82 | brak aktualnego wyniku | 100 cm | dzień drugi, brak opisu metody talii |
| E | 40 | 140 cm | brak | model w wieku 11 lat, płeć referencyjna niepodana |

**A. Rachunek.** Wyznacz BMI i WHtR w C1, C2 i C3. Wypisz liczniki, mianowniki i jednostki przed zaokrągleniem. BMI podaj do dwóch miejsc dziesiętnych, WHtR do trzech; użyj pełnej dokładności odczytów. Wyjaśnij różnicę między jednostką kg/m² a współczynnikiem bezwymiarowym.

**B. Wynik pochodny.** Porównaj C1 z C2, a następnie C2 z C3. Czy identyczny BMI musi oznaczać identyczny obwód talii? Czy identyczne BMI i WHtR dowodzą identyczności wszystkich danych? Napisz co najmniej cztery zdania z odniesieniem do konkretnych liczb. Wskaż jedną rzecz, której nie można ustalić na temat stanu hormonalnego z tych kart.

**C. Brak i porównywalność.** Oblicz oba wskaźniki D1. Dla D2 raport X automatycznie przenosi wzrost 2,00 m z D1 i oznacza BMI jako 20,50 kg/m² oraz WHtR jako 0,500, bez wzmianki o pochodzeniu wzrostu. Raport Y pozostawia bieżące wskaźniki bez wyniku i zachowuje datowane dane źródłowe. Wskaż lepszy raport według reguły tej stacji, uzasadnij różnicę między hipotetycznym rachunkiem a udokumentowaną bieżącą obserwacją. Co utrudnia dodatkowo porównanie talii?

**D. Populacja i język.** Oblicz BMI karty E, wskaż brakujące dane do odniesienia do właściwej siatki i wyjaśnij, dlaczego na podstawie samego wskaźnika nie można nadać dziecku kategorii dorosłych. Napisz notatkę dla instruktora bez etykiet oceniających wygląd, zachowanie lub wartość osoby.

**E. Krytyczna lektura.** Z opisu filmu NHS [5] oraz dokumentu NICE [1] ustal, jakie dwie długości wchodzą do WHtR i dlaczego zapis jednostki jest ważny. Wskaż różnicę między celem materiału wideo a funkcją wytycznych. Nie musisz odtwarzać filmu ani stosować instrukcji na sobie.

## 📚 Źródła

1. NICE, [Identifying and assessing overweight, obesity and central adiposity, NG246](https://www.nice.org.uk/guidance/ng246/chapter/Identifying-and-assessing-overweight-obesity-and-central-adiposity), Wielka Brytania, 2025 z poprawkami, angielski, wytyczne; zakres stosowania i wspólne jednostki WHtR.
2. CDC, [About Body Mass Index](https://www.cdc.gov/BMI/about/index.html), USA, strona edukacyjna dostępna 25.12.2026, angielski; wzór i ograniczenia.
3. WHO, [BMI-for-age (5–19 years)](https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators/bmi-for-age/), międzynarodowe, odniesienie z 2007 r., angielski; odrębne siatki dla wieku i płci. Nie odczytuj rzeczywistych przypadków na potrzeby zajęć.
4. NCEŻ, [Wskaźnik BMI – przydatne czy przestarzałe narzędzie?](https://ncez.pzh.gov.pl/zdrowe-odchudzanie/wskaznik-bmi-przydatne-czy-przestarzale-narzedzie/), Polska, 2026, polski, edukacja zdrowotna instytucji publicznej; kontekst ograniczeń.
5. 📺 NHS, [How to measure your waist](https://www.youtube.com/watch?v=dwk8sVCKuio), Wielka Brytania, angielski, film edukacyjny ok. 2024 r.; temat i metadane zweryfikowane, pełnego odtworzenia ani praw do ponownego użycia nie potwierdzono. Tylko link, materiał do oceny komunikacji, nie powtarzania instrukcji pomiarowej. Zob. również [stronę NHS o antropometrii u dorosłych](https://www.nhs.uk/conditions/overweight-and-obesity/). Nie uzupełniano bibliografii o niepotwierdzone materiały z innych regionów.

Źródła sprawdzono 25.12.2026. Ocena kliniczna wymaga aktualnych wytycznych, nadzoru i kompetencji. Zajęcia nie nadają takich uprawnień.
