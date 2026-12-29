# 7.2. Ocena ogniska – materiały do ćwiczeń

[Wykład](rozdzial.md) · [Warsztaty](praktyka.md) · [Quiz Moodle XML](quiz.xml)

## Dwie granice ruchu

[Animacja H5P](animacja.h5p) pokazuje najpierw poślizg skóry nad guzkiem, następnie ruch guzka nad podłożem. Śledź brązowy znacznik skóry i zielony owal względem żółtego punktu na podstawie. [Infografika H5P](infografika.h5p) przedstawia oba wyniki końcowe. To dwa niezależne modele. Odległości są umowne.

![Dwie próby ruchomości](schemat.svg)

Pakiety zawierają odpowiednio GIF i PNG oraz wymagają biblioteki H5P.Image 1.1 na platformie. Kontrola techniczna obejmuje integralność ZIP, oba dokumenty JSON i odczyt obrazów. Po imporcie sprawdź, czy animacja przechodzi kolejno przez obie próby i kończy się planszą zgodną z SVG. Nie potwierdzono uruchomienia na docelowej platformie. Quiz importuj osobno do banku pytań jako Moodle XML.

[Źródło Mermaid](schemat.mmd)

```mermaid
flowchart TD
 A["Wywiad i oglądanie"] --> B{"Tętnienie lub ostre zagrożenie?"}
 B -->|Tak| C["Bez manipulacji. Pilna pomoc"]
 B -->|Nie| D{"Zgoda i bezpieczny kontakt?"}
 D -->|Tak| E["Opisz opór, granice i dwa ruchy"]
 D -->|Nie| F["Zapisz ograniczenia"]
 E --> G{"Wzrost, nawrót lub głęboka masa?"}
 F --> G
 G -->|Tak| H["Pilna diagnostyka lekarska"]
 G -->|Nie| I["Uzgodnij ocenę i kontrolę z prowadzącym"]
```

## Filmy do krytycznej analizy

29 grudnia 2026 r. sprawdzono publiczne tytuły, opisy i dostępne informacje o wydawcach. Języki określono na podstawie metadanych. Nie potwierdzono pełnej ścieżki dźwiękowej ani odtwarzania w każdym regionie. Materiały udostępniono wyłącznie jako odsyłacze. Nie zakłada się licencji na kopiowanie. W ćwiczeniach wykorzystaj modele, bez gromadzenia danych osób występujących w nagraniach.

| Język i pochodzenie | Publikacja | Zadanie |
|---|---|---|
| PL, WirtualnaKlinika TV | [Jak usunąć tłuszczaka?](https://www.youtube.com/watch?v=0ZLUsWQBJVY) | Zanim rozważysz usunięcie, wymień dwie cechy wymagające dalszej diagnostyki. |
| RU, Medical center – OK CENTRE | [Что такое липома и как от нее избавиться?](https://www.youtube.com/watch?v=Nzj69tRfoGo) | Oddziel opis wyglądu od proponowanego rozpoznania. |
| EN, MBBS Lectures by Dr Zeenat | [Examination of Swelling/Lump](https://www.youtube.com/watch?v=SQP9R-YaTyI) | Porównaj sposób oceny spoistości i ruchomości z rubryką OSCE. |
| Hindi, Care Well Medical Centre | [लिपोमा क्या होता है](https://www.youtube.com/watch?v=aL7DjmH5kIA) | Sformułuj po polsku pytanie o tempo wzrostu. Wyjaśnij ograniczenia oceny dotykiem. |
| EN, Afryka, Wydział Nauk o Zdrowiu University of Pretoria, RPA | [Hand Hygiene – Alcohol Based Rub](https://www.youtube.com/watch?v=LoKmAGpVFeI) | Materiał przygotowawczy. Wskaż moment higieny przed kontaktem i po nim. |
| ZH, Chiny, Bilibili, publikacja popularnonaukowa | [脂肪瘤 – objawy i USG](https://www.bilibili.com/video/BV1cf4y1n7ZA/) | Wypisz dwie informacje, których nie uzyskasz z samego oglądania. Nie potwierdzono afiliacji autora. |
| EN, organizacja pozarządowa Sarcoma UK | [Measuring and tracking a lump](https://www.youtube.com/watch?v=DqosEY0DPT0) | Przygotuj dwa porównywalne pomiary na modelu. Nie odkładaj konsultacji rosnącej zmiany do następnego pomiaru. |

### Źródła kliniczne do omówienia

- [DermNet – torbiel naskórkowa](https://dermnetnz.org/topics/epidermoid-cyst) – związek ze skórą i ruch nad podłożem.
- [ACEP – ocena ropnia](https://www.acep.org/sonoguide/procedures/abscess-evaluation) – różnicowanie zbiornika i zmiany naczyniowej.
- [NICE NG12, sekcja 1.11](https://www.nice.org.uk/guidance/ng12/resources/suspected-cancer-recognition-and-referral-pdf-1837268071621) – pilna diagnostyka rosnącego guzka i postępowanie przy niejednoznacznym USG.
