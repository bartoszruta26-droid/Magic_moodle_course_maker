# 12.9. Zadanie uczestnika: skala i strefa agregacji — MAUP

**Zadanie oceniane do modułu 12.9 „Zanieczyszczenia środowiskowe i zaburzenia hormonalne”.** Wyłącznie autorska papierowa plansza ze sztucznymi liczbami bez jednostek fizycznych. Nie przedstawia rzeczywistej mapy środowiska, pomiarów ekspozycji, danych ludzi, toksyn, substancji, wyników zdrowotnych, zaleceń ani kryteriów diagnostycznych. Nie uczymy interpretowania realnego narażenia lub podejmowania decyzji medycznych. Kompetencją jest krytyczne odróżnienie zmiany danych od zmiany sposobu ich przestrzennego podsumowania. Przed wykorzystaniem w kursie wymagana jest recenzja dydaktyczna.

## 🎯 Cel pojęciowy

W naukach geograficznych problem modyfikowalnych jednostek przestrzennych nazywa się MAUP (modifiable areal unit problem). Wynik podsumowania przestrzennego może zależeć od tego, jak podzielono ten sam obszar. Wyróżnia się między innymi efekt skali: zmianę liczby lub wielkości grup wynikającą z uogólnienia jednostek, oraz efekt strefowania: zmianę ich konfiguracji przy zachowaniu porównywalnej skali. Podstawowe dane pozostają identyczne, lecz przedstawione średnie mogą wygładzić różnice lub przenieść położenie opisanej cechy. Problem nie dotyczy jedynie błędnych rachunków, lecz także znaczenia jednostek. 

W tym ćwiczeniu nie przedstawiamy zjawisk środowiskowych. Wyobrażamy sobie papierową wystawę, której cztery kwadratowe pola noszą identyfikatory A, B, C, D. Każde ma abstrakcyjną liczbę znaków. Pola mają jednakową umowną powierzchnię, chyba że określono inaczej. Podsumowania odnoszą się do znaków na papierze, nie stężeń, dawek lub narządów. Konstruujemy dwa sposoby grupowania: wiersze lub kolumny. Grupowanie musi obejmować wszystkie pola dokładnie raz, nie pomijać i nie dublować kart. Jeżeli warunek nie jest spełniony, nie nazywamy wyniku pełnym podsumowaniem tej samej planszy.

| Pole | Góra/lewo | Góra/prawo | Dół/lewo | Dół/prawo |
|---|---:|---:|---:|---:|
| Id | A | B | C | D |
| Znaki | 8 | 8 | 2 | 2 |

Wiersze grupują A+B oraz C+D. Kolumny grupują A+C oraz B+D. Średnie wierszy to osiem i dwa, natomiast kolumn pięć i pięć. Suma czterech pól wynosi dwadzieścia niezależnie od sposobu poprawnego rozłącznego grupowania. Jednocześnie rozstęp średnich grup może się zmienić. Nie zmieniono żadnej wartości źródłowej; zmieniono tylko granice grup. Jeżeli połączymy całość w jedną grupę, zostanie jedna średnia pięć. Taki wynik nie informuje, że każde pole ma wartość pięć. Informację o zróżnicowaniu wewnątrz grup częściowo utracono.

Ważne: równość wartości podsumowania nie jest równoznaczna z równością wszystkich danych wewnętrznych ani gwarancją ich odtworzenia. Przy nierównych liczebnościach lub powierzchniach nie można bez sprawdzenia definicji interpretować prostej średniej grup jako średniej wszystkich elementów. W tej lekcji wyliczamy wyłącznie średnią liczb na polach o znanym układzie; nie stosujemy modelu do realnych ekspozycji.

```mermaid
flowchart TD
 A["📄 Cztery pola źródłowe"] --> B["Grupowanie wierszami"]
 A --> C["Grupowanie kolumnami"]
 A --> D["Jedna większa grupa"]
 B --> E["Średnie grup vs suma całości"]
 C --> E
 D --> E
 E --> F["Granice wniosku i utrata szczegółów"]
```

Alternatywa: z jednej planszy można utworzyć grupy wierszowe, kolumnowe lub jedną większą grupę. Suma pełnej planszy pozostaje ta sama, lecz średnie grup i widoczne różnice mogą się zmienić. Diagram nie przedstawia rzeczywistego obszaru.

[Autorska infografika SVG](mapa_skali_i_strefy.svg) · [Interaktywna mapa H5P](../../h5p/12_9_mapa_skali_i_strefy.h5p). Cztery odkrywane pola pokazują dane źródłowe, zmianę stref, zmianę skali i granicę wniosku. Pakiet zawiera cztery nieruchome slajdy, jednorazową animację i dwa pytania z feedbackiem. Jest dodatkowym ćwiczeniem, nie zastępuje odpowiedzi uzasadnionych. Nie importowano go ani nie testowano jego renderowania w Moodle.

## 🧩 Rozwiązany przykład

W nowej kartonowej planszy cztery pola mają liczby A=9, B=5, C=1, D=5. Grupowanie wierszowe daje średnie siedem i trzy, ponieważ w górze jest dziewięć i pięć, a w dolnej części jeden i pięć. Grupowanie kolumnowe daje pięć i pięć. Każda para obejmuje dwa pola. Suma całości wynosi dwadzieścia, a średnia wszystkich pól pięć. Rozstęp średnich grup zmienia się z czterech do zera, natomiast rozstęp czterech pól źródłowych pozostaje osiem. 

Jeżeli widoczna jest tylko para średnich pięć i pięć, nie da się ustalić, czy w każdym polu było pięć, czy też liczby w obrębie grup różniły się. Podsumowanie grupowe utraciło tę informację. Wniosek „wszystkie pierwotne pola są jednakowe” jest zatem nieuzasadniony. Można stwierdzić wyłącznie, że przy danym grupowaniu średnie tych dwóch grup są równe. Nie oceniamy na tej podstawie żadnych cech środowiskowych lub zdrowotnych.

## Sześć stacji do wykonania

### 1. Ta sama plansza, dwie strefy

Na papierze widnieje tabela A=10, B=6, C=2, D=6, w takim samym geometrycznym układzie jak w części teoretycznej. Oblicz sumy i średnie grup wierszowych, następnie grup kolumnowych, a na końcu sumę i średnią całej planszy. Policz rozstęp średnich obu sposobów grupowania. 

Zapisz, czy zmieniła się liczba grup, czy ich skład. Wskaż, który rodzaj efektu MAUP ilustruje ten przykład. W osobnej kolumnie wpisz, jakie informacje pozostały niezmienne mimo innego grupowania. Przygotuj zdanie, które odróżni zmianę granic opisowej strefy od zmiany liczb w polach. Nie nazywaj grupy o większej średniej obszarem rzeczywistego ryzyka, ponieważ wszystkie wartości są wymyślonymi znakami. 

### 2. Zmiana skali i wygładzenie

Plansza Q zawiera cztery pola: A=12, B=8, C=4, D=0. Najpierw porównaj ją, gdy każde pole stanowi własną jednostkę. Następnie utwórz dwie grupy wierszowe. Na końcu połącz całość w jedną grupę. Uzupełnij tabelę: liczba jednostek, średnie poszczególnych jednostek, rozstęp tych średnich oraz średnia całej planszy. 

Wyjaśnij, dlaczego mniejsza liczba jednostek powoduje utratę informacji o rozkładzie w tym konkretnym przykładzie. Nie twierdź, że każde możliwe grupowanie zawsze redukuje każdy rodzaj zmienności lub że istnieje jedna najlepsza skala. Powiedz, którego podsumowania dotyczy zaobserwowana zmiana. Jeżeli odbiorca otrzymał tylko ostatnią środkową liczbę, podaj dwa różne przykłady czterech liczb, które mogłyby dać tę samą średnią. Nie odtwarzaj rzekomych danych źródłowych z uniwersalnej reguły.

### 3. Nierówne liczebności grup

Rozszerzona fikcyjna plansza ma sześć pól A–F o liczbach odpowiednio 4, 8, 8, 8, 8, 8. Podzielono ją abstrakcyjnie na dwie rozłączne grupy: G1 obejmuje tylko A, G2 pozostałe pięć pól. Oblicz średnie obu grup, zwykłą średnią tych dwóch średnich oraz średnią wszystkich sześciu pól. Oblicz także średnią ważoną średnich grup, nadając wagom wartości odpowiadające liczbie pól w każdej grupie.

Zapisz obie interpretacje: średnia dla dwóch grup, każda traktowana równo, oraz średnia dla sześciu pól, każde traktowane równo. Dlaczego mogą się różnić, choć obie opierają się na tych samych liczbach? Wskaż, która odpowiada pytaniu o typowe pole w tym modelu, a która typowej grupie. Nie stosuj tych rachunków do realnej powierzchni, populacji lub wyników środowiskowych. W tym zadaniu pola mają jednakową umowną wielkość.

### 4. Podsumowanie nie pozwala odzyskać wartości pól

Dwie plansze P i R przedstawiono już tylko w formie dwóch średnich wierszowych, po dwa pola w grupie. Obie mają średnią górnego wiersza osiem i dolnego cztery. Zaproponuj dwie różne hipotetyczne tablice czterech liczb naturalnych, które dają takie wyniki. Następnie oblicz dla własnych tablic średnie kolumnowe i porównaj je. 

Zapisz oddzielnie, jakie informacje można odzyskać z każdej średniej, jeśli liczba pól w grupie jest znana, a jakiej informacji nie można ustalić. Nie twierdź, że jedna z zaproponowanych tablic jest rzeczywistą pierwotną planszą. Oznacz je jako kontrprzykłady możliwości. Wskaż, dlaczego do ponownego strefowania potrzebne byłyby źródłowe wartości lub inne odpowiednie informacje. Nie wykonuj interpolacji ani nie odtwarzaj rzeczywistych danych przestrzennych.

### 5. Pełne pokrycie a pozorna zgodność

Plansza W ma pola A=3, B=7, C=9, D=1. Karta grupowania X wymienia (A,B) oraz (C,D). Inna karta Y wymienia (A,B) oraz (B,D). Obie posiadają dwa wiersze po dwa wymienione symbole. Sprawdź, czy obie obejmują każde z czterech pól dokładnie raz. Wskaż ewentualne powielenie i pominięcie. Oblicz sumę wartości zgodnie z każdą kartą i porównaj z sumą pełnej planszy. 

Nie określaj Y jako alternatywnego poprawnego strefowania tej samej planszy tylko dlatego, że dwa wiersze mają jednakową liczebność. Wyjaśnij, dlaczego najpierw sprawdzamy sposób pokrycia, a potem interpretujemy średnie. Przygotuj krótką notatkę o błędzie dokumentacyjnym w Y, bez zgadywania, która grupa miała zawierać pominięte pole. Nie zmieniaj źródłowych liczb. Wariant rozszerzony: jeżeli pominięte C i powielone B przypadkiem mają tę samą wartość, czy suma może pozostać taka sama mimo błędu? Uzasadnij na własnym fikcyjnym przykładzie.

### 6. Synteza dwóch raportów

Dwa fikcyjne raporty opisują planszę czteropolową. Pierwszy podaje średnie wierszowe trzy i dziewięć, drugi średnie kolumnowe sześć i sześć. Każdy raport obejmuje po dwa rozłączne pola w grupie, ale nie dołączono pierwotnych wartości. 

Sprawdź, czy oba raporty są arytmetycznie zgodne w zakresie sumy i średniej całej planszy. Następnie zaproponuj jedną hipotetyczną planszę, która mogłaby spełniać jednocześnie oba warunki. Wykaż, że nie jest to jedyna możliwość, proponując drugą. W notatce końcowej oddziel „zgodność sumy” od „odtworzenia danych źródłowych”. Nie ogłaszaj, że jeden raport jest fałszywy dlatego, że rozstęp średnich grup jest różny. Określ, czego brakuje, aby zweryfikować rzeczywiste pochodzenie raportów, jeżeli byłaby to praca inna niż fikcyjna karta. Nie odszukuj danych rzeczywistych, nie wykonuj badań, nie przesyłaj żadnych informacji poza ćwiczenie.

## Źródła i materiały

- [UCGIS GIS&T Body of Knowledge, Problems of Scale and Zoning](https://gistbok-ltb.ucgis.org/current/concept/FC-07-026), EN, rozróżnienie skali i strefowania, podręcznik pojęciowy.
- [Openshaw S, The Modifiable Areal Unit Problem in Multivariate Statistical Analysis](https://journals.sagepub.com/doi/abs/10.1068/a231025), 1991, EN, pierwotne badanie wrażliwości analiz na podział jednostek; nie odtwarzamy jego danych.
- [Esri GIS Dictionary, Modifiable Areal Unit Problem](https://support.esri.com/en-us/gis-dictionary/modifiable-areal-unit-problem), EN, definicja.
- [Jason Villafranca, RVAnnexed: MAUP Scale](https://www.youtube.com/watch?v=cZdlxDx4Nvs), University of Richmond Spatial Analysis Lab, 29.09.2017, EN, USA, przykład dydaktyczny skali.
- [RVAnnexed: Zone Effect](https://www.youtube.com/watch?v=u6u6zM1p498), University of Richmond Spatial Analysis Lab, 01.11.2017, EN, USA, omówienie stref.
- [Maggie Mateu, How to Mop the MAUP?](https://www.youtube.com/watch?v=7mt-lpyM1HM), atopia, 2024 według metadanych (dokładna data niepotwierdzona), EN według opisu, dodatkowe tło pojęciowe.

Publiczne tytuły i opisy zweryfikowano 27.12.2026. Nagrania nie zostały odtworzone ani skopiowane, nie potwierdzono ponownego użycia licencji. Brak trafnych potwierdzonych źródeł RU/ZH/JA w tym przebiegu. Wszystkie grafiki pakietu są oryginalnymi diagramami kartonowej planszy, a nie mapami lub obrazami rzeczywistymi.
