# 5.2. Rozmieszczenie — materiały do ćwiczeń

[Wykład](rozdzial.md) · [OSCE](praktyka.md) · [Quiz Moodle XML](quiz.xml) · [Animacja](animacja.h5p) · [Infografika](infografika.h5p) · [Mermaid](schemat.mmd)

![Jednolita plama, ciągła obrączka i łuk z oddzielnych grudek](schemat.svg)

## Dwie aktywności H5P

- **Animacja.** Przy stałej skali średnica jednolitego ogniska wynosi kolejno 20, 32, 44 i 56 mm. Opisz zmianę w czasie bez przypisywania przyczyny. Te cztery liczby są też tekstowym odpowiednikiem animacji. Nie określają typowej szybkości wzrostu ani progu diagnostycznego.
- **Infografika.** Przed odpowiedzią zasłoń podpisy na planszy. Opisz ciągłość obwodu i porównaj wnętrze z otoczeniem. Rysunki są umowne, ich kolor nie stanowi wzorca klinicznego.

Każde archiwum zawiera własny obraz oraz jedno pytanie z informacją zwrotną. Wymaga dostępnych H5P.MultiChoice 1.16, H5P.Image 1.1 i ich zależności. Importuj osobno do banku zawartości. W podglądzie sprawdź cztery fazy GIF co 2,4 s, stałą planszę PNG, odpowiedzi 0/1 i 1/1 oraz ponowienie. Plik quiz.xml importuje się osobno w formacie Moodle XML do banku pytań. Oczekiwany wynik to osiem pytań jednokrotnego wyboru.

## Publiczne filmy do analizy krytycznej

Sprawdzenie z 28.12.2026 obejmuje publiczne metadane, kanały i opisy. Języki według publikacji. Nie potwierdzono pełnej ścieżki audio ani odtwarzania we wszystkich regionach. Wykorzystaj odsyłacze bez pobierania lub ponownej publikacji. Nie potwierdzono otwartych licencji nagrań. Nie przenoś do ćwiczeń wizerunków, porad terapeutycznych ani statystyk z filmów.

| Materiał | Język i pochodzenie | Zadanie |
|---|---|---|
| [Rumień po kleszczu](https://www.youtube.com/watch?v=825EtnOg7f4) | PL, Bartosz Czekala, kanał popularnonaukowy | Rozróżnij brak wysypki od braku przejaśnienia. Porównaj z NICE NG95. |
| [Опоясывающий лишай](https://www.youtube.com/watch?v=GFdOKu4BSlk) | RU, kanał Доктор Лисенкова | Ułóż pytanie o kolejność bólu i wysypki. Zaznacz sytuację wymagającą pilnej oceny oka. |
| [Is it ringworm?](https://www.youtube.com/watch?v=y-X_fWIGBZQ) | EN, American Academy of Dermatology, USA | Wypisz cechy brzegu, które pomagają opisać podejrzenie dermatofitozy. |
| [Ringworm — दाद](https://www.youtube.com/watch?v=dlteqbEo8Zg) | Hindi, Tata 1mg, Indie, dr Ramanjit Singh | Porównaj opis świądu z cechami widocznymi na skórze. |
| [Melanoma awareness](https://www.youtube.com/watch?v=E4BP578bYWk) | EN, Cancer Association of South Africa, RPA, NGO | Wyjaśnij różnicę między asymetrią jednej zmiany a asymetrycznym zajęciem kończyn. |
| [带状疱疹疫苗 需要接种吗？](https://www.youtube.com/watch?v=iNo5ZQbQZTU) | Chiński, CCTV, Chiny | Oddziel temat profilaktyki półpaśca od oceny aktywnej wysypki. Jakiej informacji o lokalizacji brakuje do oceny pilności? |
| [Skin self exam — People of Colour](https://www.youtube.com/watch?v=3oS1zZaph1E) | EN, Bournemouth University, Wielka Brytania, projekt finansowany przez Cancer Research UK | Wskaż dwie okolice, których nie można uznać za oszczędzone bez obejrzenia. |

## Jak uzasadnić decyzję

Weryfikuj wnioski w źródłach klinicznych. [DermNet o nadwrażliwości na światło](https://dermnetnz.org/topics/photosensitivity) pomaga interpretować granice osłon. Porównaj [grzybicę skóry gładkiej](https://dermnetnz.org/topics/tinea-corporis) i [ziarniniaka obrączkowatego](https://dermnetnz.org/topics/granuloma-annulare). Przy powiększającej się plamie sprawdź [NICE NG95](https://www.nice.org.uk/guidance/ng95/chapter/Recommendations), a przy zmianach na twarzy [NHS — półpasiec](https://www.nhs.uk/conditions/shingles/).

```mermaid
flowchart TD
 A["Wywiad i ocena pilności"] --> B{"Ból oka i pogorszenie widzenia przy wysypce?"}
 B -->|Tak| C["Natychmiastowa pomoc okulistyczna"]
 B -->|Nie| D["Po wykluczeniu innych zagrożeń porównaj strony"]
 D --> E{"Granica pasuje do osłony?"}
 E -->|Tak| F["Odtwórz ubiór, kontakt i światło"]
 E -->|Nie| G["Sprawdź przebieg i dynamikę"]
 F --> H["Opisz brzeg, środek i pola nieocenione"]
 G --> H
```
