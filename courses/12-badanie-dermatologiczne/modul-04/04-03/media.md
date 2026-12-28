# 4.3. Intymność – materiały do warsztatu

[Teoria](rozdzial.md) · [Stacje OSCE](praktyka.md) · [Quiz XML](quiz.xml) · [Animacja H5P](animacja.h5p) · [Infografika H5P](infografika.h5p) · [Mermaid](schemat.mmd)

![Uzgodnij zakres, sprawdź kontakt, odsłoń fragment i przerwij na sygnał.](schemat.svg)

**Ćwiczenie z animacją.** Przed kolejnym podświetleniem wypowiedz jedno zdanie, które skierujesz do badanego. Przy ostatnim polu natychmiast zatrzymaj demonstrację. Sygnał obowiązuje od początku, również przed odsłonięciem. Jeśli ruch przeszkadza, użyj statycznej planszy. Obie wersje przekazują te same informacje.

```mermaid
flowchart TD
 A["Wyjaśnij cel i oceń stan"] --> B{"Nagłe zagrożenie?"}
 B -->|Tak| C["Wezwij pomoc i zapewnij osłonę"]
 B -->|Nie| D["Ustal role, zakres i sygnał"]
 D --> E{"Kontakt i zgoda na etap?"}
 E -->|Nie| F["Odłóż etap i ustal dalszy plan"]
 E -->|Tak| G["Odsłoń uzgodniony fragment"]
 G --> H{"Sygnał przerwy lub utrata kontaktu?"}
 H -->|Tak| I["Przerwij i osłoń"]
 I --> J{"Pacjent chce ponownie omówić badanie?"}
 J -->|Tak| D
 J -->|Nie| F
 H -->|Nie| K["Zakończ, osłoń i opisz zakres"]
```

## Filmy społecznościowe

28 grudnia 2026 r. sprawdzono publicznie indeksowane tytuły i opisy publikacji YouTube. Języki wskazano na podstawie metadanych. Nie potwierdzono każdej ścieżki audio, napisów ani odtwarzania w każdym regionie. Materiały służą analizie komunikacji. Zagranicznych zasad prawnych nie przenoś na warunki polskie. Nie kopiowano filmów i nie potwierdzono licencji na ich redystrybucję.

| Kontekst i język | Publikacja | Zadanie |
|---|---|---|
| Polska, PL | [Poznaj prawa pacjenta – prawo do intymności i godności](https://www.youtube.com/watch?v=j_dyRSyt2KQ) | Wskaż dwie sytuacje, w których parawan nie zapewni pełnej prywatności. |
| Materiał rosyjskojęzyczny, RU | [Центр аккредитации по качеству в здравоохранении – Получение информированного согласия](https://www.youtube.com/watch?v=SCXactb5Yn8) | Odróżnij przekazanie informacji od uzyskania decyzji. |
| EN | [Medscape – Should You Have a Chaperone in the Exam Room](https://www.youtube.com/watch?v=Qc36W0q9Jpg) | Ułóż neutralne pytanie o asystę i osobne o obecność bliskiego. |
| Indie, hindi | [Busy birthing – dr Chandni Sehgal o prawach pacjenta](https://www.youtube.com/watch?v=3zPESieLWMQ) | Wybierz jedno prawo i pokaż, jak wyjaśnić je bez prawniczego słownictwa. |
| Afryka, RPA, EN | [eNCA – Rahima Moosa Hospital i prawa pacjentów](https://www.youtube.com/watch?v=C1EdvDY2Lvg) | Omów, jak w trudnych warunkach lokalowych chronić widoczność pola i poufność rozmowy. |
| Chiny, Hongkong i Shenzhen, chiński | [HOY 78 / Cable News – zgoda na dostęp do dokumentacji](https://www.youtube.com/watch?v=HNcXjFkSHNc) | Porównaj zgodę na dostęp do danych z decyzją o odsłonięciu skóry. Dlaczego wymagają osobnych ustaleń? |
| Uczelnia, USA, EN | [University of Minnesota Center for Bioethics – Informed Consent](https://www.youtube.com/watch?v=xvAy9rQZ-f4) | Zaproponuj sposób sprawdzenia zrozumienia dostępnych alternatyw. |
| NGO, Wielka Brytania, EN | [Social Care Institute for Excellence – Dignity in care: privacy](https://www.youtube.com/watch?v=-XJvPQJNH-0) · [organizacja](https://www.scie.org.uk/) | Przenieś jedną zasadę ochrony prywatności z opieki codziennej do badania fałdu skórnego. |

## Źródła kliniczne i zawodowe

- [Rzecznik Praw Pacjenta – godność i intymność](https://www.gov.pl/web/rpp/prawo-pacjenta-do-godnosci-i-intymnosci--szacunek-ktory-nalezy-sie-kazdemu-pacjentowi) oraz [zasady obecności osoby bliskiej](https://www.gov.pl/web/rpp/prawo-do-poszanowania-intymnosci-i-godnosci). Podstawa omówienia stacji 2 w Polsce.
- [General Medical Council – Intimate examinations and chaperones](https://www.gmc-uk.org/cdn/documents/intimate-examinations-and-chaperones_pdf-58835231.pdf#page=6). Brytyjskie wskazówki organizacyjne dotyczące zapowiadania czynności i reagowania na dyskomfort.
- [NHS – necrotising fasciitis](https://www.nhs.uk/conditions/necrotising-fasciitis/). Uzasadnienie natychmiastowej pomocy w wariancie alarmowym stacji 3.

## Odbiór techniczny

Pakiety treści wymagają zainstalowanej biblioteki H5P.Image 1.1. Animacja zawiera GIF z czterema klatkami po 2,4 s, infografika PNG. Oba obrazy mają 800 × 480 pikseli i tekst alternatywny. Sprawdzono ZIP, CRC, JSON, ścieżki obrazów i dekodowanie klatek. Po imporcie testowym sprawdź podświetlanie czterech kolejnych pól i nieruchomą wersję w drugim pakiecie. Quiz Moodle XML zawiera sześć pytań jednokrotnego wyboru z informacją zwrotną. Po imporcie sprawdź liczbę pytań oraz punktację 1 lub 0. Nie przeprowadzono importu w LMS.
