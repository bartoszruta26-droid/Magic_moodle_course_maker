# 4.8. Praktyka formująca: liczba zdarzeń, odstęp i regularność szeregu symboli

🧭 **Cel:** udoskonalić opis czasowej struktury powtarzających się zjawisk, rozróżniając liczbę zdarzeń w oknie, rozkład odstępów, okres powtarzalnego wzoru oraz granice obserwacji. Materiał niezależny do kompetencji z programu 4.8 dotyczącej różnorodności ruchów mimowolnych. Wykorzystujemy wyłącznie fikcyjne ciągi znaków na papierze, nie obrazy ludzi, nie rzeczywiste ruchy i nie pomiary neurologiczne. Nie wykonujemy żadnych prób, nie wyznaczamy klinicznych częstotliwości, amplitud, kryteriów diagnostycznych ani zaleceń. Wszystkie czasy to umowne kratki osi modelowej. Materiał nie jest oceniany i można go wykonać bez dźwięku, muzyki, oglądania animacji lub ruchu własnego ciała.

## 📖 Wprowadzenie

Pojęcie powtarzalności może oznaczać wiele rzeczy. Na osi z symbolami można odnotować kilka zdarzeń w danym oknie, lecz sama ich liczba nie określa, w jakich odstępach występują. Ruch periodyczny w ogólnej fizyce oznacza powtarzanie się stanu co określony odstęp czasu [1]. W naszym prostym modelu powtarzalność można analizować w odniesieniu do kolejnych pozycji i ich wartości. Nie stosujemy tej definicji jako kryterium klinicznego drżenia lub innych ruchów. 

Jeśli zapisano zdarzenie w punktach 2, 4, 6 i 8, trzy odstępy wynoszą po 2. Jeśli natomiast cztery zdarzenia umieszczono w punktach 1, 2, 3 i 8, trzy odstępy mają wartości 1, 1 i 5. W obu przykładach liczba zdarzeń to cztery, ale regularność odstępów jest inna. Jeszcze innym pytaniem jest powtarzalność wzoru złożonego z dwóch różnych symboli. Jeśli na osi występuje A,B,A,B, to zdarzenia pojawiają się w każdej pozycji, a cały wzór A,B powtarza się co dwie pozycje. Nie wolno utożsamić odstępu między kolejnymi zdarzeniami z okresem wzoru, jeśli znaczenie mają również ich typy.

| Pojęcie | Definicja modelowa |
|---|---|
| Okno | przedział osi, w którym wszystkie pozycje są uwzględnione |
| Liczba zdarzeń | liczba znaków typu określonego w instrukcji |
| Odstęp | różnica dwóch kolejnych punktów wystąpienia |
| Wzór okresowy | ciąg powtarzający pełną sekwencję stanów |
| Pokrycie | część osi, dla której posiadamy zapis |

Można także porównywać znaki w pozycjach oddalonych o stałe k. NIST opisuje autokorelację jako narzędzie badania zależności między wartościami tej samej serii oddalonymi w czasie [2]. Nie wyprowadzamy autokorelacji do badań medycznych. Użyjemy prostszego, autorskiego wskaźnika zgodności znaków w parach o przesunięciu k, który nie jest współczynnikiem autokorelacji. Dla każdej dopuszczalnej pary przyznajemy zgodność, jeśli oba znaki są identyczne. Brak danych nie jest ani zgodnością, ani różnicą. Wniosek ograniczamy do skończonego papierowego ciągu.

![Oś regularna, skupiona, okno niepełne i pary przesunięte](4_8_praktyka_okno_i_okres.svg)

*Rycina 1. Autorski schemat umownych znaków. Nie przedstawia ruchu człowieka i nie wymaga odtwarzania dźwięku.*

```mermaid
flowchart TD
 A["Jawna oś i zakres okna"] --> B["Liczba zdarzeń"]
 A --> C["Wykaz kolejnych odstępów"]
 A --> D["Dopasowanie wzoru w parach"]
 B --> E["Opis z granicami"]
 C --> E
 D --> E
```

Alternatywa: najpierw ustalamy zakres osi. Następnie osobno zliczamy zdarzenia, obliczamy odstępy i porównujemy układ znaków. Te wielkości opisują różne cechy modelu.

## 🔢 Rozwiązany przykład

Okno obejmuje 12 kratek, od 0 do 11 włącznie; każda pozycja reprezentuje jedną umowną jednostkę. W L znaki X są w 1, 4, 7, 10. W M znaki X są w 1, 2, 3, 10. Obie karty mają 4 zdarzenia, zatem liczba zdarzeń na jednostkę okna wynosi 4/12 = 1/3. Odstępy L to 3, 3 i 3, odstępy M to 1, 1 i 7. Średnia odstępów obu kart to 3, ponieważ pierwszy i ostatni znak są w tych samych pozycjach. Jednak rozstęp odstępów w L jest zerowy, a w M wynosi 6. 

Poprawny opis: „W tym samym oknie i przy tej samej liczbie znaków L ma równe odstępy, a M zróżnicowane. Średnia odstępów nie ujawniła tej różnicy”. W L obserwowany układ jest zgodny ze wzorem co 3, ale skończone okno nie gwarantuje, że dalsze pozycje zachowają ten sam wzór. Nie oznaczamy L jako żadnej kategorii neurologicznej.

## ✍️ Stacja A. Liczba i położenie

| Karta | Okno | Pozycje X |
|---|---|---|
| A1 | 0–15 | 1, 5, 9, 13 |
| A2 | 0–15 | 1, 2, 3, 13 |
| A3 | 0–15 | 2, 6, 10, 14 |
| A4 | 0–7 | 1, 5 |

Podaj liczbę zdarzeń, liczbę par kolejnych zdarzeń, średnią odstępów, ich minimum i maksimum, a także liczbę zdarzeń przypadającą na jednostkę pełnego okna. Wskaż pary kart, które mają jednakową liczbę zdarzeń, ale różny układ, oraz karty o jednakowej liczbie zdarzeń na jednostkę okna mimo różnej liczby całkowitej. Zapisz, czy identyczność odstępów A1 i A3 gwarantuje identyczny moment pierwszego znaku. 

## ✍️ Stacja B. Powtarzalność pełnego wzoru

Ciąg B1: A B A B A B A B. Ciąg B2: A A B B A A B B. Ciąg B3: A A A A A A A A. Pozycje są równomiernie oddalone o jedną kratkę. W każdym przypadku pojawia się osiem znaków, ale mają różne typy i różną organizację. 

Dla każdego ciągu podaj najkrótszy dodatni całkowity okres wzoru zgodny z pełnym dostępnym ciągiem, przy założeniu, że badamy okresy 1, 2 i 4. Wyznacz także odsetek par o jednakowym znaku przy przesunięciu k=1 i k=2, gdzie porównujemy pozycję i z pozycją i+k bez zawijania końca. W B3 okres 1 jest dopuszczalny matematycznie, lecz nie ma zmienności; objaśnij różnicę między stałym stanem a oscylacją pomiędzy stanami. Nie stosuj klinicznych progów częstości ani gotowych klasyfikacji.

## ✍️ Stacja C. Niepełne pokrycie

Karta C zawiera zapis w dwunastu pozycjach: X, O, O, X, ?, O, ?, O, O, X, O, O. Symbol O oznacza jawną obserwację braku X, znak zapytania oznacza brak zapisu. Zlicz obserwowane X, znane O i pozycje nieznane. Podaj udział X wśród znanych pozycji i oba skrajne udziały w pełnym oknie, przy założeniu, że brakujące pozycje zawierać mogą tylko X albo O. 

Następnie zapisz ciąg w dwóch wariantach: wszystkie nieznane to O; wszystkie nieznane to X. W każdym wariancie wypisz odstępy kolejnych zdarzeń X. Wyjaśnij, dlaczego samo usunięcie znaków zapytania i przesunięcie reszty osi jest niepoprawne. Podejmij decyzję wyłącznie o opisie danych, nie o rzeczywistym badaniu. 

## ✍️ Stacja D. Regularna sekwencja z przesuniętym początkiem

| Karta | Pozycje X |
|---|---|
| D1 | 0, 3, 6, 9 |
| D2 | 1, 4, 7, 10 |
| D3 | 0, 3, 6, 10 |

Wszystkie należą do okna 0–11. Oblicz odstępy, a następnie porównaj pary D1–D2 i D1–D3. Czy identyczny odstęp oznacza identyczne położenie znaków? Ile znaków X pokrywa się dokładnie przy wspólnej osi każdej pary? W zadaniu pomocniczym D2 przesunięto o jedną kratkę w lewo i jawnie oznaczono jako nowy widok. Czy dopasowanie po takim przekształceniu dowodzi pierwotnej zgodności czasowej? Zachowaj dwie wersje opisu, z pełną informacją o przekształceniu osi.

## ✍️ Stacja E. Wzór i wspólny punkt odniesienia

Karta E1 podaje powtarzający się układ poziomów −2, 0, 2, 0, −2, 0, 2, 0. Karta E2 podaje −4, 0, 4, 0, −4, 0, 4, 0. Karta E3 podaje 1, 3, 5, 3, 1, 3, 5, 3. Wszystkie mają jednakowe odstępy pomiędzy pozycjami. 

Podaj najkrótszy okres wzoru w każdej karcie, minimum, maksimum i rozstęp. Porównaj E1 i E2, a następnie E1 i E3. Czy ten sam okres oznacza ten sam rozstęp? Czy przesunięcie wszystkich wartości o stałą zmienia rozstęp? Wskaż, której wielkości nie wolno utożsamiać z rzeczywistą amplitudą drżenia osoby. W zadaniu rozpatrywane są wyłącznie liczby na kartach, bez jednostek fizycznych.

## ✍️ Stacja F. Ostrożny wspólny raport

Otrzymujesz raport „Seria R z czterema znakami jest regularna. Seria S ma także cztery znaki, więc jest taka sama jak R. Seria T bez znaków na trzech widocznych pozycjach nie zawiera żadnych zdarzeń”. W materiałach R obejmuje 0–11, X w 1,4,7,10. S obejmuje to samo okno, X w 1,2,3,10. T obejmuje 0–11, ale tylko pozycje 0,1,2 są znane, wszystkie O. Reszta nie ma danych.

Napisz nową treść raportu z określonym zakresem obserwacji, liczbami zdarzeń, wykazem odstępów i granicą twierdzenia o T. Odpowiedź nie powinna zawierać nazw chorób, kwalifikowania rzeczywistej czynności lub domniemanej przyczyny. Jeśli chcesz wspomnieć o powtarzalności R, zaznacz, że dotyczy dostępnego okna.

## 🎮 Nauka interaktywna

[Storyboard czterech faz](4_8_praktyka_okno_i_okres_storyboard.md) jest **nieoperacyjną specyfikacją H5P**, nie plikiem do importu. W kursie nie potwierdzono żadnego kompatybilnego pakietu bogatego H5P. Oryginalny SVG i alternatywa tekstowa pozwalają wykonać wszystkie czynności bez animacji: nazwij okno, zlicz zdarzenia, porównaj odstępy i prześledź wzór w parach. Wykonaj [12 pytań samosprawdzenia](4_8_praktyka_okno_i_okres_samosprawdzenie.md), następnie skorzystaj z [klucza](4_8_praktyka_okno_i_okres_klucz.md).

## 🌍 Źródła

1. [OpenStax: Ruch harmoniczny](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/15-1-ruch-harmoniczny), polski podręcznik; ogólne pojęcia okresu i częstotliwości.
2. [NIST: Autocorrelation](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35c.htm), angielski, USA; kontekst zależności wartości przesuniętej w czasie, nie kopiujemy metody autokorelacji.
3. [Drgania, ruch drgający](https://www.youtube.com/watch?v=B4syQM4bTXw), Pi-stacja Fizyka / Katalyst Education, Polska, polski, 30.08.2021; opis licencji CC BY-NC-SA 4.0 całego filmu z ograniczeniem użycia elementów, tylko link.
4. [Introduction to Simple Harmonic Motion](https://www.youtube.com/watch?v=gKw5FJqeD_M), Oscar Gomis Hilario, UPV, Hiszpania, angielskojęzyczny tytuł/opis, 06.11.2014; ogólna fizyka.
5. [Periodic Motion](https://www.youtube.com/watch?v=kruIfteFwy8), The Physics Classroom, angielskojęzyczny opis, 29.11.2022, region niepotwierdzony.

Sprawdzono indeks publiczny 26.12.2026; język audio, odtwarzanie i licencje pozostałych filmów niepotwierdzone. Nie skopiowano mediów, filmu ani dźwięku; wszystkie diagramy są autorskie.