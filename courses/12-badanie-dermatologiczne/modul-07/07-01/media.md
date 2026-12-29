# 7.1. Palpacja skóry – zestaw do zajęć

[Teoria](rozdzial.md) · [Warsztaty OSCE](praktyka.md) · [Quiz Moodle XML](quiz.xml)

## Materiały własne

[Animacja H5P](animacja.h5p) pokazuje cztery kolejne akcenty badania i planszę zbiorczą. [Infografika H5P](infografika.h5p) zawiera statyczną wersję do spokojnego czytania. Oba pakiety wymagają H5P.Image 1.1 na platformie. Animacja to pięcioklatkowy GIF odtwarzany jednokrotnie, infografika to PNG. Sprawdzono strukturę archiwów i dekodowanie obrazów. Import i odtwarzanie w docelowym LMS pozostają do sprawdzenia. Po imporcie porównaj końcową klatkę z [wersją SVG](schemat.svg). Quiz importuj osobno do banku pytań jako Moodle XML. Powinno pojawić się osiem pytań jednokrotnego wyboru z informacją zwrotną.

![Cztery etapy palpacji i ostrzeżenie o bólu](schemat.svg)

[Źródło diagramu](schemat.mmd)

```mermaid
flowchart TD
 A["Wywiad i oglądanie"] --> B{"Nagłe zagrożenie?"}
 B -->|Tak| C["Przerwij i wezwij pomoc"]
 B -->|Nie| D{"Zgoda i bezpieczny kontakt?"}
 D -->|Nie| E["Zapisz ograniczenia"]
 D -->|Tak| F["Lekki kontakt poza ogniskiem"]
 F --> G{"Ból narasta lub cofnięto zgodę?"}
 G -->|Tak| H["Przerwij i oceń pilność"]
 H -->|Zagrożenie| C
 H -->|Stabilnie| E
 G -->|Nie| I["Porównaj temperaturę i oceń wilgoć"]
 I --> J["Zapisz wynik i plan"]
 E --> J
```

## Filmy do analizy

Sprawdzenie 29 grudnia 2026 r. obejmuje publiczne metadane, tytuły i opisy publikacji. Nie potwierdzono odtwarzania w każdej lokalizacji ani całej ścieżki dźwiękowej. Języki według opisów publikacji. Filmy o higienie służą przygotowaniu do kontaktu. Nie zastępują demonstracji palpacji. Linki prowadzą do zewnętrznych serwisów. Nie zakłada się otwartej licencji ani zgody na kopiowanie.

| Język i pochodzenie | Publikacja | Zadanie |
|---|---|---|
| PL, Prevention & Infection Control | [Higiena rąk](https://www.youtube.com/watch?v=UCYsNIvKdzk) | Wskaż moment higieny przed kontaktem i po badaniu. |
| RU, szpital miejski w Kumiertau | [Гигиеническая обработка рук](https://www.youtube.com/watch?v=S0y8rnrvep4) | Sprawdź, czy demonstracja obejmuje kciuki i opuszki. |
| EN, Frank the Nursing Professor | [Skin Assessment](https://www.youtube.com/watch?v=GOjzCRV5XaA) | Rozdziel cechy widoczne od wymagających dotyku. |
| Hindi/urdu, Medical Ocean | [Assessment of skin, part 1](https://www.youtube.com/watch?v=zEJ5js9tcUQ) | Przygotuj słowniczek trzech cech skóry i ułóż pytanie o ból. |
| EN, Afryka, Wydział Nauk o Zdrowiu University of Pretoria, RPA | [Hand Hygiene – Alcohol Based Rub](https://www.youtube.com/watch?v=LoKmAGpVFeI) | Wyjaśnij, dlaczego przed oceną wilgotności dłonie powinny wyschnąć. |
| ZH, Chiny, nagranie szpitala Beijing Union Medical College Hospital według opisu na Bilibili | [北京协和医院七步洗手法](https://www.bilibili.com/video/BV1b7411p7xS/) | Porównaj mycie wodą i mydłem z demonstracją dezynfekcji z Pretorii. |
| EN, organizacja pozarządowa WaterAid | [Transforming health systems](https://www.youtube.com/watch?v=T3fe-wf7a5g) | Wymień dwa warunki organizacyjne bezpiecznego badania. |

## Podstawa kliniczna

- [Open RN – Integumentary Assessment](https://www.ncbi.nlm.nih.gov/sites/books/NBK593218/) – obserwacja skóry, temperatura i wilgotność.
- [CDC – środki ochrony](https://www.cdc.gov/infection-control/media/pdfs/strive-ppe101-508.pdf) – kontakt z uszkodzoną skórą i wydzieliną.
- [NICE NG141](https://www.nice.org.uk/guidance/ng141/resources/cellulitis-and-erysipelas-antimicrobial-prescribing-pdf-66141774778309) – ból niewspółmierny do obrazu i pilność oceny.
- [Society for Vascular Surgery – Acute Limb Ischemia](https://vascular.org/patients-and-referring-physicians/conditions/acute-limb-ischemia) – nagłe ochłodzenie i zaburzenia czucia.
