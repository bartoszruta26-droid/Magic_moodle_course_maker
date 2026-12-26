# 1.10. Praktyka formująca: przestrzeń, gęstość i zapas w modelu środowiska

> Materiał dodatkowy, nieoceniany, do samodzielnej pracy z tematem wpływu środowiska na układ hormonalny. Wszystkie liczby, żetony, pola i scenariusze są wymyślone. Nie oznaczają żadnej substancji, rzeczywistej ekspozycji, dawki, wyniku biologicznego ani klinicznego. Ćwiczenie nie jest oceną ryzyka ani wskazaniem, jak prowadzić badanie, zbierać próbki, zmieniać środowisko lub decydować o postępowaniu zdrowotnym. Pracujemy na kartce, bez substancji, urządzeń i osób.

## 🎯 Dlaczego uwzględniamy odrębne przedziały?

Środowisko, o którym mówimy w endokrynologii, nie jest jednorodną przestrzenią. EEA [1] opisuje przemieszczanie się związków pomiędzy różnymi elementami środowiska, a EPA [2] objaśnia pojęcie podziału między fazami i rozróżnienia ilości od koncentracji. Tutaj cel jest węższy: nauczyć się poprawnie czytać bardzo prosty model przestrzenny, zanim uznamy, że jedno zestawienie opisuje cały obszar. Żetony w modelu nie reprezentują żadnej konkretnej substancji. Wielkość obszaru nie jest objętością rzeczywistego płynu. Przykładowy stosunek gęstości nie jest współczynnikiem chemicznym. Zależności i wartości są umowne; służą wyłącznie ilustracji różnicy między ilością, koncentracją, udziałem i zasięgiem. 

Po wykonaniu stacji odróżnisz:
- zapas symboli w danym polu od zagęszczenia liczonego na jednostkę modelowej przestrzeni;
- stosunek zagęszczeń dwóch pól od udziału wszystkich żetonów w jednym polu;
- jednolitą średnią krajobrazu od średniej ważonej jego częściami;
- redystrybucję przy zachowanym zapasie od zmiany zapasu;
- wynik dotyczący części modelu od wniosku o pełnym modelu, gdy pozostaje obszar nieopisany.

Nie zakładamy, że większa gęstość znaczy większy efekt biologiczny. Nie ma w kartach danych o organizmach, oddziaływaniach, spożyciu, czasie kontaktu ani przemianach chemicznych. Nawet przy znajomości wszystkich pól nie można wyprowadzić takiego wniosku. Zwiększenie liczby pól w rysunku nie dodaje informacji biologicznej, tylko zmienia opis modelu.

![Autorska infografika: zapas, powierzchnia, gęstość i porównanie pól](1_10_praktyka_pola_i_zapas.svg)

```mermaid
flowchart TD
A["Zapas S: liczba żetonów"] --> C["Gęstość D = S / wielkość pola"]
B["Rozmiar pola P"] --> C
A --> E["Udział w zapasie modelu"]
C --> F["Porównanie gęstości"]
B --> G["Ważenie przy agregacji"]
```

Alternatywa: wielkość pola oraz liczba żetonów pozwalają obliczyć ich zagęszczenie D. Liczba żetonów w relacji do sumy daje udział. Wielkość pola pozwala wyznaczyć wagę przy łączeniu zagęszczeń. To trzy odrębne odpowiedzi.

## 📝 Przykład rozwiązany: dwa różne pytania o ten sam rysunek

Na papierze widzimy dwa rozłączne pola A i B, każde zaznaczone prostokątem. A zajmuje 2 kratki, B 6 kratek. W A narysowano 10 identycznych żetonów, w B 18. Dla A gęstość wynosi 5 żetonów na kratkę, dla B 3. W A jest zatem wyższe zagęszczenie, ale B zawiera większą część wszystkich żetonów: 18 z 28. 

| Pole | Kratki P | Żetony S | D = S/P | Udział zapasu |
|---|---:|---:|---:|---:|
| A | 2 | 10 | 5 | 10/28 |
| B | 6 | 18 | 3 | 18/28 |
| Razem | 8 | 28 | 3,5 | 28/28 |

Prosta średnia z dwóch gęstości (5 + 3)/2 = 4 nie opisuje gęstości połączonego obszaru, gdyż obydwa pola mają różną wielkość. Dla połączenia 28/8 = 3,5. Możemy sprawdzić wynik, odtwarzając zapas z gęstości: 2 × 5 i 6 × 3. Nie jest to prognoza zachowania żadnej rzeczywistej substancji. To kontrola spójności trzech kolumn hipotetycznego rysunku.

Zadanie do samodzielnego przeformułowania: co jeśli chcemy ustalić średnią gęstość dwóch jednakowo ważonych opisów kategorii, niezależnie od ich rozmiaru? W takim przypadku 4 odpowiada temu innemu pytaniu. Nie zastępuje jednak fizycznego obszaru 28/8. Różne statystyki nie są błędne, jeśli właściwie nazwano ich cel.

## 🧩 Sześć stacji papierowych

W każdej stacji zachowaj jednostkę „żeton/kratkę” dla D; S to żetony, P to kratki. Nie wprowadzaj rzeczywistych wartości środowiskowych. Użyj tabeli trzech kolumn, szkicu prostokątów albo opisu słownego. Każda stacja ma dwie części: obliczenie lub rekonstrukcja i wyjaśnienie tego, do czego wynik się odnosi. Osobny klucz pozwala później porównać obie części.

### Stacja A — mniejsze pole, większe zagęszczenie

W wersji A1 papierowej planszy teren oznaczony cyfrą 1 ma trzy kratki i dziewięć żetonów; teren 2 ma dwanaście kratek i dwadzieścia cztery żetony. Tereny nie nachodzą na siebie. Ktoś pisze „w 1 jest więcej, bo ma wyższą gęstość”. Ktoś inny zaznacza „2 ma więcej żetonów, więc jest również bardziej zagęszczony”. Obie osoby korzystają z tych samych liczb.

1. Oblicz D dla każdego terenu i udział każdego w sumie. 
2. Narysuj dwa prostokąty o powierzchni proporcjonalnej do liczby kratek. Zapisz osobno pod każdym zarówno S, jak i D. 
3. Wyjaśnij różnicę między zdaniami obu osób i podaj wersję, która mówi dokładnie o jednej wybranej wielkości. 
4. Jeśli pole 2 podzielimy na cztery równe części, z których każda zawiera sześć żetonów, sprawdź, czy zmieni się S i D całego pola 2. Nie twórz nowej sumy doliczając części.

### Stacja B — ten sam stosunek, inna część zapasu

Plansze B1 i B2 mają różne rozmiary pól. W obu A ma gęstość 4, B gęstość 2. Na B1 oba pola mają po 5 kratek, na B2 A ma 2 kratki, B ma 8. Porównujemy wyłącznie idealne liczby z kart. 

1. Odtwórz zapasy osobno dla obu plansz.
2. Oblicz stosunek D A do D B oraz udział S A w sumie dla każdej planszy.
3. Napisz, czy stosunek 2:1 gwarantuje, że większość zapasu znajdzie się w A.
4. Wyobraź sobie trzecią planszę z A o 4 kratkach i B o 8 kratkach, nadal przy gęstościach 4 i 2. Wyjaśnij równość lub nierówność ilości w trzecim wariancie. Nie zmieniaj definicji stosunku, aby pasował do intuicji.

### Stacja C — agregacja krajobrazu o dwóch częściach

W tabeli C mamy trzy pola: L ma 1 kratkę i 8 żetonów; M ma 4 kratki i 12 żetonów; N ma 5 kratek i 10 żetonów. Współautor przygotował wykres z trzema słupkami o równej szerokości, a następnie uśrednił ich wysokości bez uwzględnienia szerokości części krajobrazu. 

1. Oblicz zagęszczenia L, M, N oraz średnią równoważonych kategorii.
2. Oblicz gęstość całej planszy, a następnie odtwórz ją przez ważenie poszczególnych gęstości rozmiarami pól.
3. W osobnym szkicu wykonaj słupki o szerokości 1, 4, 5 i wysokości odpowiedniego D. Porównaj ich pola powierzchni z liczbą żetonów.
4. Jeśli L i M połączymy w jeden obszar K, odtwórz D dla K oraz całej planszy K+N. Uzasadnij, czemu zmiana podziału nie zmieniła gęstości globalnej.

### Stacja D — przesunięcie żetonów bez zmiany ich sumy

Na papierze D0 pola A i B mają po cztery kratki. A ma 14 żetonów, B ma 2. Na D1 A ma 10 żetonów, B ma 6. Na D2 A ma 8, B ma 8. Rozmiary pól są stałe. Fikcyjna karta nie zawiera informacji o tym, kiedy i jak nastąpiło przesuwanie żetonów. Stan D2 nie zawiera opisu historii.

1. Oblicz D i sumę żetonów na każdej planszy.
2. Narysuj wykres kolejnych stanów, bez wnioskowania o zachowaniu pomiędzy stanami.
3. Zaproponuj alternatywną historię od D0 do D2, która nie przechodzi przez D1, ale zachowuje tę samą sumę.
4. W wariancie D3 A ma 8, B 7. Jak zapisać sumę i zmianę? Czy sama różnica dowodzi, dlaczego jeden żeton zniknął z widocznego modelu?

### Stacja E — nieopisany fragment planszy

Plansza składa się z A o trzech kratkach i sześciu żetonach, B o pięciu kratkach i dziesięciu żetonach oraz C o dwóch kratkach. Dokument C podaje tylko rozmiar; liczba żetonów pozostaje nieznana. Uczestnik chce podać globalne zagęszczenie jako 16/10, zakładając zero w C. 

1. Oblicz D opisanych pól razem i zaznacz brak C na szkicu odmiennym wzorem, nie samym kolorem.
2. W dwóch osobnych hipotetycznych uzupełnieniach C = 0 lub C = 8 oblicz gęstość całej planszy. Sam brak informacji nie wskazuje żadnego z tych wariantów.
3. Właściwie nazwij 16/8 i warunkową wartość 16/10. W opisie nie używaj wartości zero jako kodu braku.
4. Wymyśl jeszcze jeden stan C, w którym globalna gęstość jest równa gęstości A+B. Wyjaśnij, dlaczego jest to przykład możliwego uzupełnienia, nie wynik pomiaru.

### Stacja F — dwa zdania do raportu i cztery różne wielkości

Fikcyjna mapa F1 ma P o wielkości 2 z 8 żetonami, Q o wielkości 8 z 16 żetonami; mapa F2 ma P o wielkości 4 z 16 żetonami i Q o wielkości 6 z 12 żetonami. Wszystkie dane opisują całość poszczególnych plansz. Jeden autor zapisuje „udział P pozostaje stały, skoro zagęszczenie nie zmienia się”. Drugi przedstawia zagęszczenie globalne jako 3 w obu przypadkach, ponieważ uśrednił dwa D.

1. Oblicz S, D, udziały, rozmiary pól i gęstość globalną. 
2. Wskaż poprawne i niepoprawne elementy obu zdań autorów.
3. Przygotuj tabelę, w której da się zauważyć, które liczby pozostają stałe, a które zmieniają się mimo stałego stosunku D.
4. Napisz dwa zdania odnoszące się wyłącznie do modeli. Zakończ jednym zdaniem o granicach przenoszenia wniosków na rzeczywiste środowisko.

## 🔄 Materiały do pracy

[Klucz i samoocena](1_10_praktyka_pola_i_zapas_klucz.md) • [12 pytań samosprawdzenia](1_10_praktyka_pola_i_zapas_samosprawdzenie.md) • [Interaktywna mapa H5P](../h5p/1_10_praktyka_pola_i_zapas.h5p).

W H5P cztery punkty, cztery fazy odsłaniania autorskiej grafiki i trzy pytania z feedbackiem dotyczą rozmiaru, zapasu, zagęszczenia i ważenia. Animacja bez dźwięku. Alternatywa dostępna tekstowo w przykładzie, kluczu oraz opisach punktów. Pakiet sprawdzony statycznie, bez importu lub testu Moodle.

## Źródła i publiczne materiały edukacyjne

1. [EEA, Chemicals without borders](https://www.eea.europa.eu/en/analysis/publications/nym2/page005.html) – przegląd środowiskowych przedziałów i granic śledzenia dróg, EN.
2. [US EPA, Toxicology Handbook](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=20017TN8.TXT) – archiwalne objaśnienie pojęcia podziału między częściami środowiska, EN. Materiał terminologiczny, nie współczesna instrukcja postępowania.
3. [US EPA, Guidance for Reporting on Environmental Fate and Transport](https://www.epa.gov/pesticide-science-and-assessing-pesticide-risks/guidance-reporting-environmental-fate-and-transport) – źródło rozróżnienia stosunków koncentracji i ich jednostek, EN; ćwiczenia nie przenoszą współczynników ani wskazań z dokumentu.

| Film publiczny | Autor, data, język | Pytanie do pojęć |
|---|---|---|
| [Partition Constants](https://www.youtube.com/watch?v=JwcmWZVqegk) | NPTEL-NOC IITM, Indie, 30.01.2020, EN | Czym różnią się koncentracja i ilość? |
| [Soil-Air Partition Constants](https://www.youtube.com/watch?v=59mfGOm94bc) | NPTEL-NOC IITM, Indie, 30.01.2020, EN | Dlaczego określenie przedziału jest częścią opisu? |
| [Environmental fate and global distribution of PFAS](https://www.youtube.com/watch?v=lCrcc114gdI) | SCIEX, Cora Young (York University, Kanada), wystąpienie 9.03.2023, EN; wydawca komercyjny | Odróżnij termin „rozkład przestrzenny” od oceny zdrowotnej. |

Metadane i opisy sprawdzono 26.12.2026, nie pełne odtworzenie i nie licencję. Linki mają funkcję uzupełniającą i nie są poleceniem odtwarzania eksperymentów lub wnioskowania o zdrowiu. Nie kopiujemy oryginalnych grafik, nagrań, muzyki ani napisów. Grafika w tym pakiecie jest własna. Przegląd merytoryczny wymagany przed rzeczywistym wykorzystaniem dydaktycznym.
