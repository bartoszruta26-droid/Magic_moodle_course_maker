# 111.1 — zadanie oceniane: wynik względny, częstość porównawcza i wybór zdarzenia

Powiązanie: [lekcja 111.1, pracownia III](../../111_1_specjalizacja_naturopatia_lecznicza.md). Czteroletni kurs naturopaty, specjalizacja 111. Materiał do recenzji. Jest to zadanie z krytycznej lektury publicznej informacji i matematyki, nie sprawdzian uprawnień medycznych. Wszystkie liczby odnoszą się wyłącznie do fikcyjnych papierowych kart archiwum wystawy; nie opisują pacjentów, produktów ani jakiegokolwiek działania zdrowotnego.

## 🎯 Cel i organizacja

Po rozwiązaniu zadania potrafisz zestawić częstość zdarzenia w dwóch grupach, obliczyć różnicę w punktach procentowych oraz iloraz częstości, wyjaśnić znaczenie częstości w grupie porównawczej i rozróżnić zdarzenie od jego logicznego dopełnienia. Nauczysz się rozpoznawać, kiedy chwytliwe hasło informacyjne pozostaje matematycznie możliwe, ale nie przekazuje pełnego obrazu. Przećwiczysz również przypadek, w którym iloraz nie jest określony, gdy mianownikiem jest zero, oraz sytuację braku części obserwacji.

Czas przewidziany przez prowadzącego: 60–80 minut. Materiały: kartka, kalkulator lub ręczne obliczenia, papierowe tabele poniżej i publiczne odsyłacze. Nie korzystamy z własnych kart medycznych, nie pytamy rodziny o choroby, nie sprawdzamy preparatów na sobie ani na innych. Nie wprowadzamy liczb do kalkulatorów klinicznych. Zadanie nie służy obliczaniu rzeczywistego prawdopodobieństwa choroby ani skuteczności terapii. W przypadku rzeczywistych nagłych objawów należy wezwać właściwą pomoc, w Polsce 112 lub 999; zadanie edukacyjne nie może opóźniać pomocy.

## 🧠 Pojęcia potrzebne do wykonania zadania

W lekcji 111.1 omówiono różnicę pomiędzy odsetkiem, różnicą bezwzględną i ilorazem częstości. W tej pracowni zwracamy uwagę nie tylko na wynik rachunku, lecz także na to, którą własność liczono i co stanowi odniesienie. Przyjmijmy, że badanym zdarzeniem jest otrzymanie przez kartę czerwonej naklejki. W grupie A obliczamy częstość pA = liczba kart czerwonych / wszystkie karty objęte kompletną obserwacją. W grupie B analogicznie pB. Różnica pA − pB przedstawia zmianę bezwzględną; gdy częstości wyrażono jako procenty, różnicę zapisujemy w punktach procentowych. Iloraz pA / pB ma sens liczbowy, gdy pB jest większe od zera. Względna zmiana względem B to (pA − pB) / pB.

To są trzy uzupełniające się sposoby przedstawienia danych. Duża zmiana względna nie musi oznaczać równie dużej zmiany bezwzględnej. Na przykład przejście od jednej karty na sto do dwóch kart na sto oznacza podwojenie częstości, ale zmianę o jedną kartę na sto. Jeżeli grupa porównawcza ma częstość równą zero, nie dzielimy przez zero i nie opisujemy ilorazu jako wartości liczbowej.

Drugą ważną zasadą jest wybór zdarzenia. W kompletnym zapisie z dwiema wykluczającymi się kategoriami „czerwona” i „bez czerwonej” ich częstości dopełniają się do jedności. Różnica bezwzględna zmieni znak po zamianie kategorii, ale iloraz dla kategorii dopełniającej nie jest po prostu odwrotnością ilorazu dla kategorii pierwotnej. Wniosek zależy również od tego, które zdarzenie jest korzystne i dlaczego. Przy braku informacji nie wolno zastępować statusu „nieznany” statusem „bez naklejki”.

W materiałach prozdrowotnych warto poszukiwać zarówno liczby zdarzeń i grup porównawczych, jak i źródłowej definicji wyniku. Nie wolno przenosić wyniku dotyczącego jednej cechy na twierdzenie o leczeniu nieocenianej choroby. GIS i WHO zwracają uwagę na bezpieczeństwo produktów oraz konieczność dowodów odpowiadających określonym zastosowaniom. Kurs nie uprawnia do doboru preparatów, diagnozy ani modyfikowania opieki.

## 📚 Rozwiązany przykład przygotowawczy

W pierwszym fikcyjnym archiwum 20 ze 100 kart A i 10 ze 100 kart B mają naklejkę czerwoną. Częstość wynosi odpowiednio 20% oraz 10%. Różnica wynosi 10 punktów procentowych; iloraz A/B wynosi 2, a względna zmiana to 100%. W kompletnym zbiorze bez czerwonej naklejki pozostaje 80 ze 100 kart A i 90 ze 100 kart B. Teraz różnica wynosi −10 punktów procentowych, a iloraz wynosi 80/90, czyli około 0,889. Względne zmniejszenie wynosi około 11,1%. Oba opisy korzystają z tych samych kart i są prawidłowe, ponieważ dotyczą odmiennych zdarzeń. Nie należy utożsamiać podwojenia częstości pierwszej kategorii ze zmniejszeniem o połowę drugiej kategorii.

W raporcie źródłowym napisz: „W grupie A czerwone oznaczenie miało 20/100 kart, wobec 10/100 w grupie B. Różnica wyniosła 10 punktów procentowych, iloraz 2. Dla kategorii bez czerwonego oznaczenia wyniki wyniosły 80/100 i 90/100. Ocena znaczenia wymaga znajomości celu oznaczenia i sposobu zbierania danych”. Nie oceniaj, czy czerwona naklejka jest korzystna, ponieważ scenariusz tego nie definiuje.

~~~mermaid
flowchart TD
    A["Wybierz dokładnie opisane zdarzenie"] --> B["Sprawdź zakres i kompletność obu grup"]
    B --> C["Oblicz odsetek A i B"]
    C --> D["Różnica w punktach procentowych"]
    C --> E{"Czy odsetek B jest większy od zera?"}
    E -->|"Tak"| F["Iloraz A do B"]
    E -->|"Nie"| G["Iloraz nieokreślony"]
    D --> H["Opisuj ten sam wynik, grupę i okres"]
    F --> H
    G --> H
~~~

Alternatywa: wybierz zdarzenie i sprawdź kompletność odpowiednich grup. Oblicz ich częstości, różnicę bezwzględną oraz, jeśli częstość porównawcza nie jest zerem, iloraz. Jeżeli jest zerem, nie przypisuj ilorazowi wartości. Wszystkie wnioski ogranicz do opisanego wyniku i okresu.

## ✍️ Część oceniana

### A. Dwa archiwa, identyczny iloraz (3 pkt)

| Archiwum | Grupa A czerwone / wszystkie | Grupa B czerwone / wszystkie |
|---|---|---|
| P | 30/100 | 15/100 |
| Q | 6/200 | 3/200 |

Oblicz dla P i Q oba odsetki, różnicę w punktach procentowych, iloraz A/B i względną zmianę względem B. Następnie dla każdego archiwum przelicz różnicę na liczbę kart na sto przy założeniu opisanych częstości. Porównaj znaczenie hasła „dwa razy częściej” dla tych archiwów. Nie uśredniaj ilorazów ani nie łącz grup archiwów w jeden zbiór, ponieważ nie ma informacji o ich zgodności.

### B. Dopełnienie zdarzenia (3 pkt)

W archiwum R z kompletnymi, rozłącznymi kategoriami w A czerwonych jest 60/100, w B 40/100. Oblicz różnicę i iloraz dla czerwonych, następnie dla kart bez czerwonego oznaczenia. Podaj względną zmianę w każdym przypadku, używając B jako odniesienia. Napisz, czy zamiana zdarzenia automatycznie odwraca iloraz. Czy na podstawie samych tabel wolno określić, która grupa jest „lepsza”? Uzasadnij.

### C. Zero a brak danych (3 pkt)

W archiwum S zapisano 4/50 czerwonych w kompletnej grupie A i 0/50 w kompletnej grupie B. Oblicz oba odsetki, różnicę oraz opisz status ilorazu. W drugim fikcyjnym zestawie T w A istnieje 50 kart, z czego 4 czerwone, 36 bez czerwonego oznaczenia i 10 o nieznanym statusie; w B wszystkie 50 jest potwierdzone jako bez czerwonego oznaczenia. Podaj częstość czerwonych wśród 40 kart o znanym statusie A oraz najmniejszy i największy możliwy odsetek czerwonych wśród wszystkich 50 kart A. Wyjaśnij różnicę między granicami logicznymi a niepewnością statystyczną. Nie przypisuj nieznanym kartom określonej kategorii.

### D. Redakcja informacji (3 pkt)

Autor fikcyjnego plakatu pisze: „Dwa razy większy wynik, więc program działa dla wszystkich. Nie odnotowano problemów, więc jest całkowicie bezpieczny”. Pod plakatem przedstawiono wyłącznie czerwone naklejki z archiwum Q; nie zdefiniowano znaczenia tej kategorii, nie podano informacji o innych wynikach, sposobie losowania ani sposobie odnotowywania niekorzystnych zdarzeń. Napisz poprawiony komunikat o maksymalnie sześciu zdaniach, zawierający odsetki, różnicę i iloraz, zakres wniosku oraz co najmniej dwa istotne braki. Wskaż, czy można na tej podstawie sugerować skuteczne leczenie albo zastępowanie opieki. W ostatnim zdaniu podaj neutralne pytanie do osoby odpowiedzialnej za weryfikację informacji.

## 📎 Forma oddania

Odpowiedzi uporządkuj według liter A–D. Przy każdym liczniku wskaż mianownik, znak i jednostkę różnicy. Jeśli wynik zaokrąglasz, podaj wartość przybliżoną. Podpisy nie mogą zawierać realnych danych. Dołącz jednostronicowy opis popełnionych trudności i sposobu ich wyjaśnienia. Klucz oraz zasady oceny znajdują się w osobnym pliku przeznaczonym dla prowadzącego.

### Źródła i materiały uzupełniające

- Cochrane, [Handbook, rozdział 6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06) — definicje miar względnych i bezwzględnych; [rozdział 14](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14) — znaczenie częstości bazowej i prezentacji wyników.
- WHO, [Global Traditional Medicine Strategy 2025–2034](https://www.who.int/teams/who-global-traditional-medicine-centre/traditional-medicine-strategy-2025-2034), międzynarodowe ramy bezpieczeństwa i oceny dowodów, a nie potwierdzenie wszystkich metod.
- GIS, Polska, [Suplementy diety to nie leki](https://www.gov.pl/web/gis/suplementy-diety-to-nie-leki), rozróżnienie produktu i leczenia.
- NCCMT/CCNMO, Kanada, [Relative Risk — easy to calculate and interpret](https://www.youtube.com/watch?v=z6gW2-7Gjs0), materiał edukacyjny, 4.07.2016, język angielski.
- WHO, globalny kanał edukacyjny, [Traditional, complementary and integrative medicine strengthens health systems](https://www.youtube.com/watch?v=XRjZSD7HIfo), 17.12.2025, materiał związany z międzynarodowym szczytem w Indiach i potrzebą dowodów oraz bezpieczeństwa.

Sprawdzono adresy i publiczne opisy 25.12.2026. Filmów nie oglądano w całości ani nie kopiowano. Wymagana recenzja materiału i potwierdzenie renderowania w Moodle; nie wykonywano importu.
