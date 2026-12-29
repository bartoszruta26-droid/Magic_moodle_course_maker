# 6.3. Zmiany wtórne — materiały do pracy

[Wykład](rozdzial.md) · [Trzy stacje OSCE](praktyka.md) · [Quiz Moodle XML](quiz.xml)

![Przekrój przez skórę z łuską, strupem i owrzodzeniem](schemat.svg)

Zakryj podpisy. Wskaż, na którym obrazie można ocenić utratę skóry właściwej. Na pozostałych nazwij materiał powierzchniowy. Rysunki są umowne, nie odwzorowują skali ani kolorów klinicznych.

[Mermaid do edycji](schemat.mmd)

```mermaid
flowchart TD
 A{"Gwałtowne pogorszenie lub ból nieproporcjonalny?"} -->|Tak| B["Przerwij ćwiczenie. Natychmiastowa ocena"]
 A -->|Nie| C{"Co pokrywa powierzchnię?"}
 C -->|Płatki| D["Opisz łuskę"]
 C -->|Zaschnięty wysięk| E["Opisz strup bez odrywania"]
 C -->|Brak| F{"Czy widać ubytek?"}
 D --> F
 E --> F
 F -->|Nie widać dna| G["Nie przypisuj głębokości"]
 F -->|Tak| H["Oceń widoczne warstwy i brzegi"]
 F -->|Nie| I["Porównaj bruzdy i granice dawnej rany"]
 I --> J{"Rosnący krwawiący ubytek w wywiadzie?"}
 H --> J
 G --> J
 J -->|Tak| K["Pilna ocena lekarska"]
 J -->|Nie| L["Udokumentuj opis i ograniczenia"]
```

## Dwa zadania H5P

- [Animacja](animacja.h5p) — obserwuj sześć klatek. Wskaż moment, w którym zmiana po prawej przekracza ramkę. Czas animacji nie odzwierciedla tempa gojenia.
- [Infografika](infografika.h5p) — porównaj końcowe obrysy. Wybierz tę wersję również wtedy, gdy chcesz uniknąć ruchu.

Pakiety zawierają autorskie ilustracje oraz pytania z informacją zwrotną. Wymagają zainstalowanych bibliotek H5P.TrueFalse 1.8 i H5P.Image 1.1 z zależnościami. Po imporcie testowym sprawdź ruch GIF, odczyt tekstu alternatywnego, ponowienie i oba komunikaty. W animacji punkt daje „Prawda”, w infografice „Fałsz”. Quiz XML importuj oddzielnie do banku pytań Moodle. Zawiera dziewięć pytań jednokrotnego wyboru.

## Filmy do porównania języka opisu

29 grudnia 2026 r. potwierdzono adresy, tytuły i opisy w indeksie wyszukiwarki. Próba bezpośredniego otwarcia stron zwróciła błędy. Odtwarzanie, pełna treść i dostępność regionalna pozostają niepotwierdzone. Języki podano według opisów publikacji. Linki prowadzą do serwisów zewnętrznych. Bez kopiowania, osadzania nagrań ani założenia otwartej licencji. Nie wykonuj demonstracji zabiegowych na podstawie filmu.

| Pochodzenie i język | Materiał | Zadanie |
|---|---|---|
| Polska, PL | [MedPlanetaTV — Blizny po cesarskim cięciu](https://www.youtube.com/watch?v=g7g5pIKlO4g) | Oddziel opis wyglądu od promocji produktu obecnej w opisie filmu. |
| Materiał rosyjskojęzyczny, RU | [Александра Гонт — Келоидные рубцы](https://www.youtube.com/watch?v=kGqRlNVCAlg) | Zapisz polski odpowiednik terminu i pytanie o pierwotny uraz. |
| Hindi | [Sahi Medical Info — dr Varun Prabha](https://www.youtube.com/watch?v=851ikpBt-IY) | Jaką informację o granicach rany warto zebrać przed rozmową o leczeniu? |
| Afryka, Kenia, EN | [The HealthWise — Moses Kihuga](https://www.youtube.com/watch?v=vd4raXkIChw) | Wyjaśnij różnicę między czynnikiem ryzyka a cechą widoczną podczas badania. |
| Chiny, chiński | [Bilibili — 董雷, 瘢痕疙瘩](https://www.bilibili.com/video/BV19C4y1P78D/) | Wskaż termin oznaczający bliznowiec. Nie wyprowadzaj wskazań do leczenia z tytułu. |
| Uczelnia, USA, EN | [UCLA Health — Andrew Vardanian, Scar and Keloid Management](https://www.youtube.com/watch?v=rJSnC2pHoJ4) | Przygotuj dwa pytania o dojrzewanie blizny i funkcję. |
| Organizacja pozarządowa, USA, EN | [American Academy of Dermatology — Proper Wound Care](https://www.youtube.com/watch?v=eTc7Ocg20Lo) | Wyjaśnij, dlaczego porad o drobnych ranach nie można automatycznie stosować do niedokrwionej stopy. |

## Źródła kliniczne do sprawdzenia odpowiedzi

- [MSD Manual — morfologia](https://www.msdmanuals.com/professional/dermatologic-disorders/approach-to-the-dermatologic-patient/description-of-skin-lesions) — łuska, strup i głębokość ubytku.
- [NICE NG152](https://www.nice.org.uk/guidance/ng152/resources/leg-ulcer-infection-antimicrobial-prescribing-pdf-66141836924101#page=5) i [NICE NG19](https://www.nice.org.uk/guidance/ng19/resources/visual-summary-pdf-6954030109#page=1) — zakażenia owrzodzeń goleni i pilność oceny stopy cukrzycowej.
- DermNet — [bliznowce](https://dermnetnz.org/topics/keloid-and-hypertrophic-scar), [lichenizacja](https://dermnetnz.org/topics/lichen-simplex), [owrzodzenie Marjolina](https://dermnetnz.org/topics/marjolin-ulcer).
