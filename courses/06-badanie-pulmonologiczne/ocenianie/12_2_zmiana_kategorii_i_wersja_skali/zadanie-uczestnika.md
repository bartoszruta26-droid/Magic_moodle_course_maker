# 12.2 — zadanie oceniane: kategorie uporządkowane, macierz przejść i wersja klasyfikacji

Powiązanie z [lekcją 12.2 — Klasyfikacje i skale kliniczne](../../12_2_klasyfikacje_i_skale_kliniczne.md), w szczególności pracowniami A–C: wersja, odrębne osie oceny, kompletność i porównywalność. Uzupełnia ją o analizę rozkładu kategorii oraz zmianę przypisania bez zmiany danych źródłowych. **80 minut; sześć zadań, 12 pkt.** Wszystkie karty i wartości są fikcyjne. Nie stosujemy rzeczywistych skal klinicznych, nie kopiujemy pytań kwestionariuszy, nie przeprowadzamy badań na uczestnikach ani nie podejmujemy decyzji klinicznych. 

## 📘 Wprowadzenie

Klasyfikacja i skala pomiarowa to nie zawsze to samo. Klasyfikacja może porządkować różnego rodzaju informacje, np. nazwy udokumentowanych stanów, bez przypisywania im porządku liczbowego. Skala może porządkować natężenia odpowiedzi na zdefiniowane pytanie. Nie wszystkie uporządkowane kategorie są równymi odcinkami. Przypisanie im numerów 1, 2 i 3 może służyć ewidencji, ale nie dowodzi, że różnica między kategoriami 1 i 2 ma identyczną wielkość jak różnica między 2 i 3.

WHO określa ICD jako międzynarodową klasyfikację wspierającą systematyczne rejestrowanie i porównywanie informacji o zdrowiu. Osobną sprawą jest wybór właściwej wersji i wdrożenie jej w systemie dokumentacji. W dokumentach WHO o wdrożeniu i mapowaniu zwraca się uwagę na kontrolowanie powiązań pomiędzy klasyfikacjami, cel mapowania i możliwość weryfikacji danych źródłowych. Zbieżność nazwy nie jest automatycznie podstawą do przypisania równoważności. FDA w dokumencie o przedstawianiu wyników raportowanych przez uczestników badań opisuje m.in. prezentację rozkładów i zmian kategorii odpowiedzi. Jest to kontekst badań klinicznych, nie samodzielna metoda decyzji terapeutycznej.

W naszym ćwiczeniu oznaczenia L, M i H są całkowicie abstrakcyjnymi kategoriami kolejności, a nie stopniami duszności, choroby, ryzyka ani funkcji oddechowej. Nie określają klinicznych progów. Przyjmujemy umowny kierunek L < M < H tylko po to, aby rozpoznać zmianę kategorii w tabeli. Dla kategorii porządkowych można policzyć, ilu obiektom przypisano inny poziom, ale nie zawsze wolno interpretować różnicę numerów jako miarę wielkości zmiany zjawiska.

Rozróżniamy trzy typy pytań:
- jakie są liczebności w poszczególnych kategoriach w każdym terminie?
- które **te same obiekty** zmieniły przypisanie kategorii i w jakim kierunku?
- czy zmiana przypisania wynika z nowej informacji o obiekcie, innej reguły klasyfikacji, poprawienia wcześniejszego zapisu lub braku podstaw porównywalności?

Porównanie rozkładów bez stabilnych identyfikatorów obiektów odpowiada na pierwsze, ale nie drugie pytanie. Nawet przy takich samych rozkładach w dwóch terminach wszystkie obiekty mogą zmienić kategorię albo żaden może jej nie zmienić. Brak identyfikatora lub niezweryfikowana wersja reguły nie są dowodem braku zmiany. Zapis U oznacza nieznaną kategorię, a nie poziom L. Nie umieszczamy U w porównaniach kierunku, ale zachowujemy je w raporcie jako ograniczenie kompletności.

### Przykład rozwiązany (niepunktowany)

Zespół analizuje sześć papierowych kart. W t0 opisano A=L, B=L, C=M, D=M, E=H, F=H. W t1 opisano A=M, B=M, C=H, D=H, E=L, F=L. Wszystkie przypisania są kompletne i zgodne z tą samą dydaktyczną wersją v1. W obu terminach rozkład wynosi 2 L, 2 M i 2 H. Jeżeli porównamy tylko marginesy, różnica liczby kart w każdej kategorii wynosi zero.

Macierz przejść pozwala zobaczyć, co stało się z kartami:

| t0 → t1 | L | M | H | Razem |
|---|---:|---:|---:|---:|
| L | 0 | 2 | 0 | 2 |
| M | 0 | 0 | 2 | 2 |
| H | 2 | 0 | 0 | 2 |
| Razem | 2 | 2 | 2 | 6 |

Na przekątnej znajduje się zero kart bez zmiany przypisania. Cztery karty zmieniły kategorię w górę, dwie w dół. Udział zmienionych wynosi 6/6 = 100%. Nie jest to dowód poprawy lub pogorszenia zdrowia. W modelu nie przypisano kategoriom takiego znaczenia. Gdyby t1 zawierało dla każdego identyfikatora tę samą kategorię co t0, rozkłady byłyby takie same również w takim wariancie, ale macierz miałaby wartości wyłącznie na przekątnej i wskaźnik zmiany wynosiłby 0/6.

### Wersja reguły jako osobna zmienna

Wyobraźmy sobie kartę Z z źródłowym symbolem s. W fikcyjnym katalogu v1 symbol s mapowano do M, w v2 do H. Przejście M → H może zajść nawet bez zmiany symbolu s. Przykład pokazuje, dlaczego raport musi mieć osobne pola: identyfikator obiektu, dane źródłowe, wersja reguły, wynik, data zdarzenia i data sporządzenia zapisu. Nie jest to instrukcja mapowania ICD ani zmieniania obowiązujących kodów. Rzeczywistą klasyfikację oraz możliwość jej porównania ustalają kompetentne osoby zgodnie z odpowiednią dokumentacją.

```mermaid
flowchart TD
 A["Dwa terminy fikcyjnych danych"] --> B["Sprawdź identyfikatory kart i wersję reguły"]
 B --> C{"Czy para jest porównywalna i kompletna?"}
 C -->|Tak| D["Wprowadź do macierzy przejść"]
 C -->|Nie| E["Zapisz przyczynę wyłączenia z porównania"]
 D --> F["Policz przekątną i kierunki kategorii"]
 E --> G["Raportuj pokrycie wszystkich kart"]
 F --> G
 G --> H["Oddziel zmianę reguły od zmiany informacji źródłowej"]
```

**Alternatywa tekstowa:** po zestawieniu dwóch terminów sprawdź tożsamość kart oraz wersję i zakres reguły. Kompletne porównywalne pary wpisz do macierzy przejść, pozostałe opisz jako nieporównywalne lub niepełne. Policz przekątną i kierunki, raportując mianownik i zasięg porównania. Zmianę reguły przedstaw oddzielnie od zmiany danych źródłowych.

## 📝 Część oceniana

### 1. Marginesy a pary (2 pkt)

| Karta | t0 | t1 |
|---|---|---|
| A | L | M |
| B | L | L |
| C | M | H |
| D | M | M |
| E | H | L |
| F | H | H |
| G | H | U |
| H | U | L |

Kategorie A–F są porównywalne w tej samej wersji v1. Dla G i H nie ma pełnej pary. Zlicz rozkłady kategorii w t0 i t1 wśród wszystkich znanych zapisów (pokaż również U), następnie tylko w zbiorze par A–F. Wyjaśnij różnicę mianowników. Nie dopisuj brakujących zapisów.

### 2. Macierz przejść (2 pkt)

Utwórz macierz L/M/H dla sześciu porównywalnych par. Policz liczby i udziały bez zmiany, zmienionych w górę i zmienionych w dół; podaj pokrycie par w całym zbiorze. Porównaj z rozkładami kategorii wyliczonymi w zadaniu 1. Czy identyczny rozkład dla A–F oznacza identyczność przypisań każdej karty?

### 3. Zmiana wersji i przyczyna (2 pkt)

Karta J ma źródłowy symbol s w t0 i t1; v1 przypisuje M, v2 przypisuje H. Karta K ma źródłowy symbol t w t0, u w t1; obie wersje przypisują t i u do L. Karta L ma tylko zapis t0 M i t1 H, ale nie ma źródłowych symboli ani informacji o wersjach. Dla każdej karty opisz osobno zmianę źródła, zmianę przypisania i znaczenie informacji o regule. Wyjaśnij, dlaczego nie wolno włączać J–L automatycznie do macierzy z zadania 2.

### 4. Więcej informacji nie oznacza większej liczby zmian (2 pkt)

Zespół odnajduje poprawnie zidentyfikowany zapis G: w t1 kategoria H, ta sama reguła v1. H pozostaje U w t0. Zaktualizuj macierz i podaj udział kart ze zmianą w porównywalnych parach oraz pokrycie w całym zbiorze. Podaj powód zmiany mianownika i zapisz wersje raportu bez usuwania pierwszej. Czy z nowych danych wynika, że zmieniła się kategoria G?

### 5. Granice skali i komunikacja (2 pkt)

Recenzent przypisał kategoriom L/M/H liczby 1/2/3. Twierdzi, że przejście L → H oznacza dokładnie dwa razy większą zmianę niż L → M. Oceń twierdzenie. Następnie inna osoba proponuje dodać do kategorii H liczbę z niepowiązanego raportu R i wyciągnąć kliniczne rozpoznanie. Wskaż odrębne błędy: brak podstawy interwałowej, brak porównywalności narzędzi i przekroczenie granic wnioskowania. Nie odtwarzaj żadnej rzeczywistej skali.

### 6. Raport profesjonalny (2 pkt)

Przygotuj 100–150 słów do fikcyjnego prowadzącego, odnosząc się do zadań 1–4. Podaj rozkłady par, pokrycie, kierunki i zmianę mianownika, co najmniej jedną różnicę wersji, stan H oraz ograniczenie interpretacji. Uwzględnij, że w rzeczywistej sytuacji ciężkiej nagłej duszności lub innego bezpośredniego zagrożenia nie wolno czekać na uzupełnienie klasyfikacji; w Polsce właściwe numery alarmowe to 112 lub 999. Nie formułuj zaleceń klinicznych ani nie próbuj samodzielnie ustalać kodu rozpoznania.

## 🌍 Materiały źródłowe

1. WHO, [International Classification of Diseases](https://www.who.int/standards/classifications/classification-of-diseases/), EN, cele klasyfikacji.
2. WHO, [ICD Implementation](https://www.who.int/standards/classifications/classification-of-diseases/icd-implementation), EN; znaczenie ścieżki wdrożenia.
3. WHO, [WHO-FIC terminology mapping guide](https://cdn.who.int/media/docs/default-source/classification/who-fic-network/whofic_terminology_mapping_guide.pdf?download=true), EN, 2021; mapowanie pojęć, nie automatyczna substytucja.
4. FDA, [Submitting Patient-Reported Outcome Data in Cancer Clinical Trials](https://www.fda.gov/media/173581/download#page=25), EN, 2023; metodologia prezentacji kategorii odpowiedzi, nie narzędzie pulmonologiczne.
5. Polska, Centrum e-Zdrowia, [Odpowiedzi na często zadawane pytania ICD-11](https://www.cez.gov.pl/sites/default/files/paragraph.attachments.field_attachments/2024-06/Odpowiedzi%20na%20najcz%C4%99%C5%9Bciej%20zadawane%20pytania_0.pdf), PL, 2024; historyczny kontekst przygotowań, nie aktualne rozstrzygnięcie terminu wdrożenia.
6. Czechy, ÚZIS, [MKN-11](https://www.uzis.cz/index.php?pg=registry-sber-dat--klasifikace--mezinarodni-klasifikace-nemoci-mkn-11), CS; kontekst organizacyjny.
7. Słowacja, NCZI, [Slovensko v spolupráci s WHO pripravilo národnú verziu MKCH](https://www.nczisk.sk/Documents/aktuality/tlacove_spravy/2024/TS_Slovensko_spolupraci_WHO_pripravilo_narodnu_verziu_MKCH_12072024.pdf), SK, 12.07.2024; przekład i przygotowanie wdrożenia.
8. PAHO/WHO, [Transition to ICD-11](https://www.paho.org/en/civil-registration-and-vital-statistics-crvs/transition-icd-11), EN; Ameryki, odrębne ścieżki wdrożeniowe.
9. WHO, oficjalny YouTube, [Release of International Classification of Diseases. ICD-11](https://www.youtube.com/watch?v=-iNwUnGD7sY), EN, 2018. Sprawdzono publiczny opis i wydawcę, nie odtwarzano nagrania ani nie ustalano praw do kopiowania.
10. Polska, [Wezwanie na ratunek](https://pacjent.gov.pl/aktualnosc/wezwanie-na-ratunek), PL, 2020; numery alarmowe.

Sprawdzenie 25.12.2026; nie zweryfikowano odpowiednich materiałów RU/ZH w tym przebiegu, nie zastępujemy ich niepewnymi treściami. Pakiet wymaga recenzji klinicznej i dydaktycznej przed publikacją. 
