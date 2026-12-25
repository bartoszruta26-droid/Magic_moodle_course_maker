# Zadanie oceniane 11.6 — ANC: łączna kategoria i podgrupy rozmazu w dokumentacji

## 🎯 Cel i organizacja

Czas: 45 minut. Materiały: karta uczestnika, kalkulator lub arkusz tekstowy. Zadanie uzupełnia [11.6. Pacjent immunoniekompetentny](../../11_6_pacjent_immunoniekompetentny.md). Po zaliczeniu uczestnik potrafi odróżnić łączny odsetek neutrofilów od odsetków grup składowych, wykazać błąd podwójnego liczenia komórek pałeczkowatych, zachować jednostkę ANC, nazwać brak informacji o zakresie kategorii i odróżnić pojedynczy parametr od pełnej oceny odporności. Zadanie sprawdza teorię i praktyczną dokumentację.

**Granice bezpieczeństwa:** wszystkie karty, liczby, daty i opisy są całkowicie fikcyjne. Nie odpowiadają ludziom, nie są normami ani progami klinicznymi. Nie pobieramy ani nie analizujemy rzeczywistej krwi, nie pytamy uczestników o historię leczenia lub odporność. Nie wyznaczamy ryzyka zakażenia, stopnia neutropenii, wskazań do profilaktyki lub pilności u osób rzeczywistych. Nie podejmujemy decyzji o leczeniu, szczepieniu czy zmianie immunosupresji. Zadanie uczy dokumentacji. W prawdziwej sytuacji ostrego zagrożenia nie należy czekać na uzupełnienie rozmazu; potrzebna jest odpowiednia pomoc zgodnie z profesjonalnym planem opieki.

## 🧠 Wprowadzenie

Neutrofile należą do leukocytów i uczestniczą w obronie organizmu, m.in. poprzez rozpoznawanie i usuwanie drobnoustrojów oraz współpracę z innymi mechanizmami odporności. Zmiana liczebności neutrofilów może mieć znaczenie dla oceny ryzyka zakażeń, lecz nie opisuje całego układu odpornościowego. Limfocyty uczestniczą w innych mechanizmach, wytwarzaniu odpowiedzi swoistej i regulacji; zaburzenia odporności humoralnej, komórkowej lub wrodzonej mogą przebiegać w różny sposób. Konsensus CHEST dotyczący pozaszpitalnego zapalenia płuc u osób z immunoniekompetencją podkreśla potrzebę rozróżnienia czynników wpływających na charakter ryzyka [1]. Nie każdy rodzaj immunosupresji można opisać wynikiem ANC. NCI wyjaśnia znaczenie bezwzględnej liczby neutrofilów w kontekście leczenia przeciwnowotworowego [2].

ANC (absolute neutrophil count) opisuje liczbę neutrofilów w jednostce objętości krwi, nie całkowity zasób tych komórek w organizmie i nie bezpośrednią miarę ich funkcji. Jeżeli raport podaje całkowitą liczebność leukocytów (WBC) i odsetek neutrofilów, można wykonać obliczenie matematyczne pod warunkiem zgodności danych. W klasycznym raporcie rozdzielającym odsetek neutrofilów segmentowanych (segs) i pałeczkowatych (bands), odsetki tych rozłącznych kategorii sumuje się. Materiał szkoleniowy CDC oraz karta Oncology Nursing Society przedstawiają tę zależność [3, 4]. Nie stanowią one instrukcji wykonywania oznaczenia.

Nie każdy raport posiada ten sam sposób prezentacji. Jedna tabela może wymieniać segmentowane i pałeczkowate osobno, druga łączny udział obejmujący obie grupy. Jeśli łączny udział już zawiera pałeczkowate, dodanie ich po raz drugi do łącznej kategorii daje błędny, zawyżony rachunek. **Suma nadrzędna nie jest trzecią podgrupą.** Nie należy też automatycznie doliczać wszystkich innych niedojrzałych granulocytów lub przekładać jednego rodzaju kategorii na inny bez zrozumienia definicji stosowanej w raporcie. W przypadku nieznanej definicji najpierw potrzebna byłaby weryfikacja dokumentu przez właściwą pracownię.

W papierowym modelu przyjmujemy jawnie: WBC w ×10⁹/l mnożymy przez odsetek/100, uzyskując ANC w ×10⁹/l. Mnożenie wyniku przez 1000 daje liczbę komórek/µl. Sumowanie dwóch odsetków ma sens tylko wtedy, gdy są one rozłączne, odnoszą się do wszystkich leukocytów i tego samego materiału. Obliczenie z raportu może mieć inną precyzję niż wartość bezpośrednio podana w raporcie laboratoryjnym. Nie zastępujemy wyniku oficjalnego samodzielnym rachunkiem.

```mermaid
flowchart TD
A["Papierowy raport neutrofilów"] --> B["Sprawdź identyfikator próbki i definicję odsetka"]
B --> C{"Łączny udział czy rozłączne podgrupy?"}
C -->|Łączny| D["Nie dodawaj ponownie składników"]
C -->|Rozłączne| E["Zsumuj tylko wskazane składniki raz"]
C -->|Nie wiadomo| F["Zachowaj brak definicji"]
D --> G["Oblicz fikcyjne ANC przy zgodnych danych"]
E --> G
F --> H["Opis ograniczeń i kontekstu"]
G --> H
H --> I["Nie rozpoznawaj zakażenia ani nie zmieniaj leczenia"]
```

Alternatywa tekstowa: sprawdź identyfikator próbki i definicję odsetka. Dla kategorii łącznej nie dodawaj ponownie jej składników; dla podgrup rozłącznych zsumuj je jeden raz. Jeśli zakres jest niejasny, zachowaj brak. Oblicz liczbę z odpowiednich jednostek wyłącznie w modelu. Nie przypisuj rozpoznania ani leczenia.

## 🔎 Przykład rozwiązany (nieoceniany)

Raport E: WBC=5 ×10⁹/l, segmentowane 30%, pałeczkowate 10%, kategorie rozłączne i z jednej próbki. ANC według modelu wynosi 5×0,40=2 ×10⁹/l, czyli 2000 komórek/µl. Drugi wydruk E-1 podaje „neutrofile łącznie 40%, w tym pałeczkowate 10%”. Wciąż jest to ta sama wartość 2 ×10⁹/l, ponieważ 10% jest już zawarte w kategorii 40%. Błędne działanie 5×0,50=2,5 ×10⁹/l włącza ten sam składnik dwa razy. Nie oznacza różnicy biologicznej, jedynie błąd interpretacji struktury tabeli. Nie określamy klinicznego znaczenia żadnej z liczb.

## 📝 Część oceniana (20 punktów)

Wszystkie odsetki o jawnej definicji odnoszą się do WBC danej próbki. „W tym” oznacza podzbiór już zawarty w nadrzędnym polu. „Oddzielnie” oznacza rozłączne kategorie. Kartka pomocnicza bez identyfikatora nie jest potwierdzonym wynikiem tej samej próbki.

| Karta | Identyfikator | WBC [×10⁹/l] | Zapis rozmazu |
|---|---|---:|---|
| A | P1 | 4 | segmentowane 35%, pałeczkowate 5%, oddzielnie |
| B | P1 | 4 | neutrofile łącznie 40%, w tym pałeczkowate 5%; kopia sformatowana |
| C | P2 | 6 | neutrofile 50%, pałeczkowate 10%, brak definicji pierwszego pola |
| D | P3 | 3 | segmentowane 50% z P3; na oddzielnej kartce pałeczkowate 10% bez identyfikatora |
| E | P4 | 4 | neutrofile łącznie 40%; brak informacji o innych grupach odporności |
| F | P5 | 4 | neutrofile łącznie 40%; opisano zmianę kontekstu terapii względem P4, bez szczegółów |

**Zadanie 1 (4 punkty).** Oblicz ANC dla A w ×10⁹/l oraz komórkach/µl. Następnie oblicz ANC dla B. Ile odrębnych oznaczeń dokumentują A i B? Uzasadnij.

**Zadanie 2 (4 punkty).** W karcie B ktoś dodał 40%+5% przed mnożeniem WBC. Oblicz wartość otrzymaną tą błędną metodą, wskaż różnicę względem poprawnego modelu i opisz, dlaczego wystąpiła. Nie interpretuj żadnej wartości klinicznie.

**Zadanie 3 (4 punkty).** W C rozważ dwa hipotetyczne znaczenia liczby 50%: łączny udział lub odsetek segmentowanych raportowany oddzielnie. Oblicz dwa warunkowe wyniki. Czy możesz wybrać jeden jako zatwierdzony ANC? Jakiej definicji brakuje?

**Zadanie 4 (4 punkty).** Czy można zsumować podgrupy w D i nazwać wynik oznaczeniem z P3? Wyjaśnij różnicę między nieznanym identyfikatorem i zerowym odsetkiem. Sporządź zapis ograniczenia bez zgadywania wartości.

**Zadanie 5 (4 punkty).** Porównaj E i F: rachunek ANC, różnica kontekstu, brak innych danych o odporności. Napisz notatkę, która wiernie zachowa fakty oraz nie ustali ryzyka zakażenia, rozpoznania lub decyzji o terapii. Wskaż dwie informacje, których nie zawiera karta, a które mogą być istotne przy profesjonalnej interpretacji.

## 📚 Materiały

1. [CHEST, konsensus dotyczący CAP u osób immunoniekompetentnych, 2020](https://journal.chestnet.org/article/S0012-3692%2820%2931681-0/fulltext) — odmienność kontekstów odporności.
2. [NCI, definicja ANC](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/absolute-neutrophil-count) i [informacja o zakażeniach podczas leczenia](https://www.cancer.gov/about-cancer/treatment/side-effects/infection) — podstawy pojęcia.
3. [CDC, materiał szkoleniowy obejmujący obliczenie ANC](https://www.cdc.gov/nhsn/pdfs/training/2019/clabsi-508.pdf) — wyłącznie rachunek.
4. [Oncology Nursing Society, karta klinicznych obliczeń ANC](https://www.ons.org/sites/default/files/2023-05/Huddle%20Card_Clinical_Calc_ANC%20%281%29.pdf) — warunek odrębnych podgrup.
5. 🇵🇱 [Narodowy Instytut Onkologii, informator dla pacjentów o leczeniu systemowym](https://krakow.nio.gov.pl/leczenie-systemowe-informator-dla-pacjenta/) oraz 🇺🇸 [Fred Hutch, materiał edukacyjny o neutropenii](https://www.youtube.com/watch?v=H16yIhTbh8c) — regionalne przykłady komunikacji. Sprawdzono dostępne opisy 25.12.2026, pełnego filmu nie oglądano. Nie kopiujemy slajdów, dźwięku ani nagrań. Materiały nie zastępują indywidualnych zaleceń specjalisty.

**Zapamiętaj:** poprawnie policzony ANC nie rozstrzyga sprawności całej odporności. W raporcie zawsze pozostaje informacja o tym, co obejmuje kategoria i czego nadal nie wiadomo.
