# 5.1. Przegląd systematyczny — materiały do pracy w parach

[Wykład](rozdzial.md) · [OSCE](praktyka.md) · [Quiz Moodle XML](quiz.xml) · [Animacja](animacja.h5p) · [Infografika](infografika.h5p) · [Mermaid](schemat.mmd)

![Cztery etapy przeglądu skóry](schemat.svg)

## Dwie aktywności H5P

1. **Animacja.** Przy każdym przesunięciu wyróżnienia wskaż na papierowym schemacie miejsce często pomijane. Następnie zdecyduj, co zrobić z niewidoczną potylicą. Alternatywą bez ruchu jest plansza SVG.
2. **Infografika.** Przeczytaj opis lokalizacji na stopie, odwróć planszę i zapisz stronę oraz parę palców. Wybierz odpowiedź, która nie wykracza poza dane z oglądania.

Obie aktywności mają po jednym pytaniu z komentarzem. Importuj osobno do banku zawartości z dostępnymi H5P.MultiChoice 1.16 i H5P.Image 1.1 oraz ich zależnościami. Pakiety zawierają własne obrazy i treść bez bibliotek. W podglądzie sprawdź zmianę wyróżnienia co 3,5 sekundy, komentarz po wyborze, ponowienie i wynik 1/1. Quiz XML importuj oddzielnie do banku pytań w formacie Moodle XML. Oczekiwany wynik importu to sześć pytań jednokrotnego wyboru.

## Filmy do krytycznego porównania

Sprawdzono publiczne metadane, kanały i opisy 28.12.2026. Nie zweryfikowano pełnej ścieżki dźwiękowej ani dostępności regionalnej. Język według publikacji. Linki prowadzą do serwisu YouTube. Nie potwierdzono licencji na ponowne rozpowszechnianie, więc materiałów nie kopiowano. Oglądaj wyłącznie w serwisie źródłowym. Nie wykorzystuj wizerunków do kart OSCE.

| Publikacja i język | Pochodzenie | Zadanie |
|---|---|---|
| [Czerniak skóry](https://www.youtube.com/watch?v=raO3feux83Q) · PL | Sage Medica, Piotrków Trybunalski | Odróżnij element profilaktyki od czynności wykonywanej podczas badania. |
| [Меланома кожи](https://www.youtube.com/watch?v=4qEQsePd7mk) · RU | Aleksandr Polew, rosyjskojęzyczny kanał dermatologa | Zapisz pytanie o ewolucję zmiany bez sugerowania diagnozy. |
| [Skin self exam](https://www.youtube.com/watch?v=dplpjmRcA9U) · EN | Bournemouth University, Wielka Brytania, projekt finansowany przez Cancer Research UK | Zaznacz okolice, których obejrzenie wymaga lustra lub pomocy. |
| [त्वचा के कैंसर](https://www.youtube.com/watch?v=-veV_h-iLuE) · hindi | Swasthya Plus Hindi, Indie, dr Kshitij Arun Manerikar | Oddziel objaw widoczny od informacji wymagającej wywiadu. |
| [Melanoma awareness](https://www.youtube.com/watch?v=E4BP578bYWk) · EN | Cancer Association of South Africa, NGO, RPA | Ułóż komunikat zachęcający do sprawdzania również podeszew. Pomiń historyczne statystyki. |
| [谨防一颗小痣变癌症](https://www.youtube.com/watch?v=bLYRIumUmA0) · chiński | Chiny, program CCTV财经, kanał 财经风云 | Przekształć tytuł w neutralne pytanie o zmianę wielkości lub barwy. |
| [How to perform a skin self-exam](https://www.youtube.com/watch?v=UnCUcFJJDSA) · EN | American Academy of Dermatology, USA, towarzystwo naukowe | Porównaj trasę samokontroli z badaniem wymagającym uzyskania zgody. |

**Omówienie.** Brak wzmianki w filmie o konkretnej okolicy nie oznacza, że można ją uznać za zbadaną. Porównaj odpowiedzi z [instrukcją AAD](https://www.aad.org/public/diseases/skin-cancer/find/check-skin) i [źródłami klinicznymi w wykładzie](rozdzial.md). O decyzjach ratunkowych rozstrzygają objawy i obowiązujące procedury, nie przekaz kampanii społecznej.

```mermaid
flowchart TD
 A["Wyjaśnij zakres"] --> B{"Zgoda i bezpieczna pozycja?"}
 B -->|Nie| C["Osłoń i zapisz ograniczenie"]
 B -->|Tak| D["Porównaj strony i sprawdź miejsca ukryte"]
 D --> E{"Zagrożenie życia?"}
 E -->|Tak| F["Przerwij i wezwij pomoc"]
 E -->|Nie| G{"Widać całe pole?"}
 G -->|Nie| C
 G -->|Tak| H["Opisz stronę, lokalizację i wygląd"]
 C --> I["Uzgodnij dalszy plan"]
 H --> I
```
