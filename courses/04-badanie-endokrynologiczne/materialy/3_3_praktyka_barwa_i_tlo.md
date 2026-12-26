# 3.3. Praktyka formująca: barwa próbki, tło i język obserwacji

🎨 **Cel:** odróżnić wartość przypisaną umownej próbce, wygląd postrzegany w danym otoczeniu i nazwę wybraną przez obserwatora. Samodzielny materiał dodatkowy do tematu 3.3 (kompetencja opisu kolorytu i zróżnicowania cech). Pracujemy na prostokątach, wydrukowanych symbolach i całkowicie fikcyjnych wypowiedziach. Nie analizujemy zdjęć ludzi ani skóry, nie obserwujemy ciała uczestników, nie wykonujemy badania, nie uczymy rozpoznawania przyczyn zmian skórnych, nie tworzymy skal klinicznych. Wszystkie liczby poniżej to wartości w abstrakcyjnym modelu, a nie parametry kolorymetryczne rzeczywistych tkanek. 

## 📖 Wprowadzenie

Barwa jest doświadczeniem wzrokowym zależnym m.in. od właściwości bodźca i warunków jego oglądania. CIE w opisie modelu wyglądu barwy uwzględnia określone warunki obserwacji [1]. Dlatego różnica między dwoma opisami barwnymi może mieć wiele znaczeń: zmienić się mogła sama prezentacja, jej otoczenie, sposób opisania przez obserwatora albo kilka tych elementów naraz. W ćwiczeniu nie rekonstruujemy modelu CIE, nie podejmujemy oceny prawidłowości wzroku. Zamiast tego używamy siatki jawnych danych, aby nie mylić wyglądu z wartością źródłową. 

Przykładowy środkowy prostokąt może otrzymać identyczny kod w dwóch grafikach, a mimo to otaczający go ciemny lub jasny obszar może zmienić jego postrzegany wygląd. Nie trzeba sprawdzać tego na własnym wzroku, żeby poprawnie rozwiązać nasze zadanie. Można korzystać z kodów i opisów. Uczestnik, który nie rozróżnia części barw, nie jest w żaden sposób oceniany z ich nazywania. W3C WAI zwraca uwagę, że użycie wyłącznie koloru jako nośnika informacji może tworzyć barierę dostępności [2]. Warto zatem dołączyć etykietę tekstową, symbol i jawne warunki prezentacji.

| Pojęcie | Znaczenie w grze |
|---|---|
| Kod próbki | zdefiniowana liczba lub symbol przypisany jednemu prostokątowi |
| Tło | osobna wartość otaczająca prostokąt |
| Relacja | różnica kodu próbki i kodu tła w naszym modelu |
| Relacja wyglądu | zapisane słowa fikcyjnego obserwatora |
| Etykieta dokumentu | tekst lub symbol ułatwiający odniesienie do próbki |

W dalszej grze liczby od 0 do 10 reprezentują wyłącznie uporządkowane stopnie umownej skali planszy. Odejmowanie pozwala pokazać różnicę w tej skali, ale nie jest pomiarem kontrastu percepcyjnego, nie oznacza liniowej relacji z fizyczną luminancją i nie jest wskaźnikiem medycznym. Ważne słowo „relacja”: różnica dwóch kodów może zmienić się, choć kod próbki pozostanie taki sam.

![Dwie identyczne próbki na różnych tłach, z opisem tekstowym](3_3_praktyka_barwa_i_tlo.svg)

*Rycina 1. Autorska demonstracja geometryczna. W obu panelach centralny kwadrat ma ten sam kod RGB; tła są różne. Nie przedstawia skóry lub narządu.*

```mermaid
flowchart LR
 A["Kod próbki"] --> C["Prezentacja"]
 B["Tło i warunki widoku"] --> C
 C --> D["Opis obserwatora"]
 A --> E["Etykieta i źródło"]
 D --> F["Raport ograniczony do danych"]
 E --> F
```

Alternatywa: wartość próbki i otoczenie współtworzą prezentację. Opis obserwatora zapisujemy oddzielnie od identyfikatora oraz źródła danych. Twierdzenie o zmianie próbki wymaga informacji o próbce, nie tylko o nazwie wrażenia.

## 🔢 Rozwiązany przykład

Karta K1 ma próbkę o kodzie 5 na tle 2. Karta K2 tę samą próbkę o kodzie 5 na tle 8. Różnica próbka minus tło wynosi w K1 +3, w K2 −3. Bezwzględna różnica obu kodów jest taka sama, 3. To nie jest twierdzenie o identyczności kontrastu wizualnego obu kart, tylko o wyniku odejmowania na naszej umownej skali. Fikcyjna osoba A opisuje próbkę K1 jako „jaśniejszą”, K2 jako „ciemniejszą”. Osoba B opisuje obie jako „szare”. 

Poprawny raport: „Kod próbki jest identyczny na obu kartach, zmienia się kod tła. Różnica kodów ma przeciwne znaki. A opisała wygląd odmiennie, B użyła tej samej nazwy. Nie ustalamy, czy któraś osoba widzi prawidłowo, i nie wnioskujemy o rzeczywistej zmianie cechy biologicznej”. Zgodność słów B nie oznacza, że jej doświadczenie było identyczne, ponieważ jedno słowo może obejmować wiele odcieni. Rozbieżność opisu A również nie dowodzi zmiany kodu próbki. 

## ✍️ Stacja A. Ta sama próbka, trzy tła

| Karta | Kod próbki | Kod tła | Nazwa podana przez fikcyjną osobę |
|---|---:|---:|---|
| A1 | 6 | 1 | jasna |
| A2 | 6 | 6 | podobna do tła |
| A3 | 6 | 9 | ciemna |
| A4 | 4 | 1 | jasna |

Oblicz różnice próbka minus tło i bezwzględne różnice dla czterech kart. Wskaż pary o identycznym kodzie próbki, a także pary o takiej samej nazwie, lecz innym kodzie. Zapisz, czy opisy „jasna” i „ciemna” są w tym zadaniu wartością źródłową próbki. Wyjaśnij różnicę między zerową różnicą kodów w A2 i nieznaną różnicą w przypadku braku kodu tła. Nie interpretuj żadnych wartości jako cech skóry.

## ✍️ Stacja B. Niewidoczna zmiana, widoczna relacja

Dostarczono dwie pary kart. B1: pierwsza próbka 3 na tle 1, druga 7 na tle 5. B2: pierwsza próbka 5 na tle 2, druga 5 na tle 8. W B1 fikcyjny obserwator użył dwukrotnie słowa „jaśniejsza od tła”; w B2 podał kolejno „jaśniejsza” i „ciemniejsza”. 

Wyznacz różnice kodów, zmiany kodu próbki oraz zmiany kodu tła. Wskaż, gdzie stabilna relacja ukrywa zmianę obu poziomów, a gdzie zmiana relacji nie wynika ze zmiany samej próbki. Sformułuj dwa zdania do opisu B1 i B2. Czy stabilna nazwa relacyjna stanowi dowód niezmienności kodu próbki? Czy zmieniona nazwa relacyjna stanowi dowód zmiany próbki? Przygotuj kontrprzykłady z danych.

## ✍️ Stacja C. Granica etykiety językowej

W słowniku figur obserwator O stosuje trzy nazwy: X, Y, Z. Jego karta edukacyjna jawnie mówi, że X oznacza kody 0–3, Y kody 4–6, a Z kody 7–10. To arbitralna reguła gry, która nie ma żadnego znaczenia klinicznego. Obserwator P stosuje dwie nazwy: L kody 0–5, M kody 6–10. Otrzymałeś kody 2, 4, 5, 6, 8. 

Przyporządkuj każdemu kodowi obie etykiety i zbuduj tabelę krzyżową. Wskaż jedną parę kodów różną dla P, a jednakową dla O, oraz jedną parę jednakową dla P, a różną dla O. Czy etykieta Y pozwala odzyskać konkretny kod? Napisz, dlaczego proste przetłumaczenie Y na L jest niepoprawne. Wykorzystaj wyłącznie definicje gry, nie twórz rzeczywistych kategorii barwy ciała.

## ✍️ Stacja D. Nieznane otoczenie

Karta D1 zawiera kod próbki 7, tło 2; D2 ten sam kod próbki 7, lecz brak kodu tła; D3 inny kod próbki, oznaczony jako brak danych, przy tle 2. D4 podaje „próbka wygląda ciemniej niż tło”, bez wartości liczbowych i bez identyfikatora. 

W każdej sytuacji opisz, czy możliwe jest obliczenie różnicy kodów. Jeżeli w D2 tło może mieć dowolny kod od 0 do 10, podaj najniższą i najwyższą możliwą różnicę. Analogicznie wyznacz granice różnicy dla D3. Wyjaśnij, dlaczego granica możliwej różnicy nie jest jej pomiarem. Odróżnij relację opisaną słownie od odtworzenia konkretnych liczb. Których kart nie można porównywać jako dwóch stanów tej samej próbki? 

## ✍️ Stacja E. Dostępny opis dwukanałowy

Na planszy E kategoria X jest oznaczona zielonym prostokątem, Y czerwonym, Z szarym, a brak informacji pustym prostokątem. Nie ma napisów, wzorów, legendy ani podpisu. Osoba korzystająca z wersji monochromatycznej nie może odczytać całego kodu. Zaproponuj zestaw etykiet i symboli niezależnych od koloru, osobno oznacz brak danych. 

Utwórz trzy przykładowe wiersze z warunkiem prezentacji i źródłem, tak aby osoba czytająca sam tekst wiedziała, która kategoria była zadana, a która nie została odnotowana. Nie odgaduj kategorii z koloru po wydruku czarno-białym. Wyjaśnij zaletę rozwiązania bez podawania norm klinicznych ani twierdzenia, że sam symbol zapewnia pełną zgodność ze standardem dostępności.

## ✍️ Stacja F. Ostrożny wspólny raport

Otrzymujesz opis trzech kart modelu T. W T1 kod próbki i tła podano jako 4 i 2. W T2 podano 4 i 8; osoba A mówi „ciemniejsza niż poprzednia”, osoba B „taki sam odcień”. W T3 kod próbki 6, tło nieznane, obserwator A mówi „jaśniejsza niż poprzednia”. Autor notatki stwierdza „w T2 i T3 potwierdzono zmiany rzeczywistej barwy i prawidłowości wzroku obserwatorów”.

Sformułuj nową wersję notatki, oddzielając dane źródłowe, warunki tła, wypowiedzi obserwatorów i granice wniosku. Oblicz dostępne różnice kodów. Wskaż, gdzie kod próbki zmienił się w porównaniu z T1, gdzie nie, a gdzie nie można ustalić relacji z tłem. Nie oceniaj zdrowia ani kompetencji A i B. 

## 🎮 Interakcja

[H5P: barwa i tło](../h5p/3_3_praktyka_barwa_i_tlo.h5p) — cztery hotspoty, cztery fazy, oryginalny GIF bez dźwięku, trzy pytania i feedback. Pakiet do recenzji, nie zaimportowano do Moodle. Tekstowy odpowiednik: porównaj dwa identyczne centralne kody na różnych tłach, odróżnij relację od wartości próbki, zapisz odmienny opis obserwatora i dodaj kod tekstowy. Następnie wykonaj zadania A–F, [samosprawdzenie](3_3_praktyka_barwa_i_tlo_samosprawdzenie.md) i sprawdź [klucz](3_3_praktyka_barwa_i_tlo_klucz.md).

## 🌍 Źródła

1. [CIE: Colour Appearance Model CIECAM16](https://cie.co.at/publications/cie-2016-colour-appearance-model-colour-management-systems-ciecam16), opis modelu zależności wyglądu od warunków patrzenia, 2022 (strona wydawnictwa), angielski.
2. [W3C WAI: Understanding Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color), zasada unikania koloru jako jedynego kodu; stosowana tu do planszy edukacyjnej, nie do diagnostyki.
3. [How do we perceive color?](https://www.youtube.com/watch?v=k9iV6gBjhgs), Harvard Online, Bevil Conway, USA, angielskojęzyczny opis, 04.12.2017.
4. [Colors appear to change — Simultaneous Contrast](https://www.youtube.com/watch?v=arel9RkSJj8), Interaction Design Foundation, Joanne Eckstut, angielskojęzyczny opis, 29.03.2024, region niepotwierdzony.
5. [Color Perception in 5 minutes](https://www.youtube.com/watch?v=cM2wvHtVcM8), Graphics in 5 Minutes, angielskojęzyczny opis, 02.10.2024, region niepotwierdzony.

Sprawdzono publiczne metadane 26.12.2026; język audio, odtwarzanie i licencje filmów niepotwierdzone. Nie skopiowano filmu, dźwięku ani grafiki. Wszystkie ćwiczenia dostępne bez wideo i rozpoznawania barw.