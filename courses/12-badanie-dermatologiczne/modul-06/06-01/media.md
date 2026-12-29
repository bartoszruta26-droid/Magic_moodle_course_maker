# 6.1. Zmiany płaskie i lite — atlas ćwiczeniowy

[Wykład](rozdzial.md) · [Stacje OSCE](praktyka.md) · [Quiz Moodle XML](quiz.xml) · [Animacja](animacja.h5p) · [Infografika](infografika.h5p) · [Mermaid](schemat.mmd)

![Schemat przekrojów. Plama zmienia barwę, grudka tworzy małą wyniosłość, blaszka ma szeroką podstawę, guzek sięga w głąb.](schemat.svg)

Modele bez skali. Kolor wyróżnia profil, nie odwzorowuje pigmentacji ani granic histologicznych. Przed czwartą klatką przewidź, jak duża część guzka może pozostać niewidoczna od góry. W wersji statycznej zasłoń dolny rząd i porównaj dwa górne profile.

```mermaid
flowchart TD
 A["Oceń stan ogólny"] --> B{"Bezpośrednie zagrożenie?"}
 B -->|Tak| C["Przerwij badanie i wezwij pomoc"]
 B -->|Nie| D{"Bezpieczny dotyk za zgodą?"}
 D -->|Nie| E["Opisz widok i ograniczenia"]
 D -->|Tak| F{"Masa w głębi?"}
 F -->|Tak| G["Guzek lub guz — zmierz oba zasięgi"]
 F -->|Nie| H{"Tylko zmiana barwy?"}
 H -->|Tak| I["Plama"]
 H -->|Nie| J["Sprawdź litą podstawę i zlewanie grudek"]
 E --> K["Oceń dynamikę i pilność konsultacji"]
 G --> K
 I --> K
 J --> K
```

## Filmy społecznościowe, uczelniane i organizacji pozarządowych

Sprawdzono publiczne karty publikacji, tytuły, wydawców i dostępne opisy. Języki wskazano na podstawie metadanych, bez pełnego odsłuchu. Odsyłacze prowadzą do wydawców. Nie potwierdzono otwartych licencji do kopiowania filmów. Nie pobieraj nagrań ani kadrów do dokumentacji. Zadania wykonaj na modelach. Materiały o czerniaku służą ocenie pilności, a nie stawianiu rozpoznań z filmu.

| Pochodzenie i język | Film | Zadanie |
|---|---|---|
| Polska, PL | [Akademia Czerniaka — Jak powstaje czerniak?](https://www.youtube.com/watch?v=q3isdfo8Yfo) | Oddziel zmianę koloru od zmiany profilu. Jak zapytasz o ewolucję? |
| Kazachstan, RU | [24kz — Меланома: как распознать опасные родинки?](https://www.youtube.com/watch?v=DTdbpdcTCrE) | Zapisz po polsku dwa określenia wyglądu bez sugerowania rozpoznania. |
| Materiał międzynarodowy, EN | [JJ Medicine — Describing Skin Lesions](https://www.youtube.com/watch?v=Ijae4iURrDI) | Zestaw macule, patch, papule i plaque z polskimi nazwami. Które terminy odnoszą się do płaskiej zmiany? |
| Indie, hindi | [Swasthya Plus Hindi — मेलेनोमा: लक्षण और उपचार](https://www.youtube.com/watch?v=Wo1J-SSxEo8) | Wyjaśnij, dlaczego mała średnica nie wystarcza do uspokojenia rozmówcy. |
| Afryka, RPA, EN | [Cancer Association of South Africa — CANSA Melanoma awareness](https://www.youtube.com/watch?v=E4BP578bYWk) | Opracuj krótkie wezwanie do konsultacji bez przytaczania historycznych statystyk. |
| Chiny, ZH | [刘俊华医美整形 — 恶性黑色素瘤，黑色素痣，黑色素瘤鉴定](https://www.bilibili.com/video/BV1wM411D7mD/) | Wypisz cechę widoczną na obrazie i dwie cechy wymagające dotyku lub wywiadu. |
| Uczelnia, USA, EN | [University of California Television — When is a Spot More than a Spot?](https://www.youtube.com/watch?v=XG2kyy31AVc) | Ułóż pytanie, które odróżnia czas zauważenia od czasu wzrostu. |
| Organizacja pozarządowa, USA, EN | [American Academy of Dermatology — How to Use the ABCDEs to Detect Melanoma](https://www.youtube.com/watch?v=l0Q2Y5G9Kig) | Porównaj ABCDE z EFG z wykładu. Które cechy są ważne dla spoistej różowej wyniosłości? |

## Kontrola kliniczna

- [DermNet — terminologia](https://dermnetnz.org/topics/terminology). Stacje 1–3. Oceniaj profil, powierzchnię, rozmiar i warstwę dominującą.
- [NICE NG12, punkty 1.11.4–5](https://www.nice.org.uk/guidance/ng12/resources/suspected-cancer-recognition-andreferral-pdf-1837268071621#page=36). Niewyjaśniona rosnąca masa u dorosłego wymaga pilnej diagnostyki.
- [DermNet — ABCDEFG](https://dermnetnz.org/topics/abcdes-of-melanoma). Stacja 4A, ograniczenia samej oceny koloru.
- [NHS — meningitis](https://www.nhs.uk/conditions/meningitis/). Stacja 4B, brak wysypki ani wczesne blednięcie nie wykluczają ciężkiego zakażenia.

## Import i kontrola prowadzącego

Pakiety treści wymagają biblioteki H5P.Image 1.1 na platformie. Animacja zawiera zapętlony GIF z czterema etapami. Infografika PNG przedstawia cały układ bez ruchu. Obie wersje mają tekst alternatywny i nie przyznają punktów. Po imporcie testowym sprawdź kompletność planszy, ruch kolejnych klatek, skalowanie na telefonie i odczyt opisu. Quiz wczytaj osobno jako Moodle XML. Oczekiwany wynik to dziesięć pytań jednokrotnego wyboru z losowaniem kolejności odpowiedzi, po jednym punkcie i z komentarzem do każdej opcji.
