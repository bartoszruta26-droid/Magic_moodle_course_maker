# 2.2. Przydatki — materiały do pracy

[Wykład](rozdzial.md) · [Stacje OSCE](praktyka.md) · [Quiz Moodle XML](quiz.xml) · [Animacja H5P](animacja.h5p) · [Infografika H5P](infografika.h5p)

![Porównaj brzeg i środek ogniska, odróżnij pocenie od guzków, zmierz pasmo paznokcia w dwóch miejscach.](schemat.svg)

Animacja kolejno podświetla trzy pola przez 1,6 s każde. Przed zajęciami przeczytaj wersję statyczną. Po animacji odtwórz z pamięci po jednym pytaniu do każdej okolicy. Na stacji C użyj rysunku w skali z instrukcji, nie mierz grafiki ekranowej.

```mermaid
flowchart TD
 A{"Gwałtowne pogorszenie ze splątaniem?"} -->|Tak| B["Wezwij pomoc ratunkową"]
 A -->|Nie| C{"Który problem oceniasz?"}
 C -->|Włosy| D["Porównaj ujścia w środku i na brzegu"]
 C -->|Pacha| E["Sprawdź nawroty, ból i wyciek"]
 C -->|Paznokieć| F["Zmierz pasmo i ustal dynamikę"]
 D --> G{"Postęp z podejrzeniem bliznowacenia?"}
 G -->|Tak| H["Przyspiesz ocenę dermatologiczną"]
 G -->|Nie| I["Zapisz ograniczenia i plan kontroli"]
 E --> J["Oceń pilność zakażenia i możliwość HS"]
 F --> K{"Nowe poszerzające się pasmo?"}
 K -->|Tak| H
 K -->|Nie| I
```

Schemat dotyczy kart ćwiczeniowych. Inne niepokojące objawy, np. krwawiący guzek niszczący płytkę, również wymagają szybkiej oceny.

## Filmy do analizy krytycznej

27.12.2026 sprawdzono publiczne karty, tytuły i dostępne opisy. Bez pełnego odsłuchu i kontroli wszystkich napisów. Język według publikacji. Korzystaj z linków u wydawców. Nie potwierdzono licencji na kopiowanie nagrań. Materiały popularne i promocyjne służą analizie komunikacji, nie ustalaniu terapii. Nie zapisuj danych ani wizerunków osób z filmów.

| Pochodzenie i język | Film | Zadanie |
|---|---|---|
| Polska, PL, Medexpress, rozmowa z dermatolożką WUM | [Łysienie u kobiet](https://www.youtube.com/watch?v=2VXp3PMXIPY) | Zapisz dwa pytania odróżniające utratę objętości od wzmożonego wypadania. |
| Kanał Понятная трихология, RU | [МЫ ТЕРЯЕМ ВОЛОСЫ!?](https://www.youtube.com/watch?v=qwcQWTwIeSs) | Ułóż pytanie o powolne przerzedzenie mimo braku nasilonego wypadania. |
| Dr Aleksandra Brown, EN | [Hidradenitis Suppurativa](https://www.youtube.com/watch?v=ydyzDmcVtFI) | Wypisz cechę wykwitu i cechę przebiegu, porównaj z DermNet. |
| Indie, hindi, 1mg | [Hair fall – बाल झड़ना](https://www.youtube.com/watch?v=KemGpHbuI1w) | Oddziel opis objawu od porady domowej. Wskaż, czego brakuje do diagnozy. |
| Afryka, Kenia, Citizen TV Kenya, EN według tytułu | [Health and lifestyle – Hair loss](https://www.youtube.com/watch?v=Kkn3xErKSa4) | Przekształć temat programu w neutralne pytanie o wpływ fryzury na skórę głowy. |
| Chiny, ZH, Bilibili, wywiad z dermatolożką z pekińskiego szpitala Tsinghua Changgung | [清华长庚医院皮肤科段晓涵医生专访](https://www.bilibili.com/video/BV19oxjeFEU1/) | Oddziel kontekst promocji książki od twierdzeń wymagających potwierdzenia klinicznego. |
| Uczelnia, USA, UCLA Health, EN | [Hair Loss: Myths and Realities](https://www.youtube.com/watch?v=giBALq34cKs) | Wybierz jedno twierdzenie i zestaw je z aktualnym opisem trichoskopii. |
| NGO, Wielka Brytania, Alopecia UK, EN | [Talking About Alopecia](https://www.youtube.com/watch?v=ugiEmotMUj4) | Sformułuj krótkie wyjaśnienie dla klasy bez oceniania wyglądu. |

## Kontrola kliniczna

- [DermNet – trichoskopia](https://dermnetnz.org/topics/trichoscopy) i [łysienia bliznowaciejące](https://dermnetnz.org/topics/trichoscopy-of-localised-cicatricial-hair-loss) – ujścia i zapalenie okołomieszkowe.
- [DermNet – HS](https://dermnetnz.org/topics/hidradenitis-suppurativa) oraz [NHS – zakażenie skóry i objawy alarmowe](https://www.nhs.uk/conditions/cellulitis/) – odróżnij przewlekłe nawroty od nagłego pogorszenia.
- [DermNet – czerniak aparatu paznokciowego](https://dermnetnz.org/topics/melanoma-of-the-nail-unit) – poszerzanie pręgi i ograniczenia oceny wzrokowej.

## Kontrola techniczna

Oba pakiety zawierają własne ilustracje i wymagają H5P.Image 1.1 na serwerze. Licencja U oznacza nieokreślone warunki. Sprawdzono ZIP, CRC, oba JSON-y każdego pakietu, ścieżki i dekodowanie GIF oraz PNG 960 × 640. Quiz jest osobnym plikiem z sześcioma pytaniami jednokrotnego wyboru. Po imporcie próbnym sprawdź kolejność trzech wyróżnień, dostępność tekstu alternatywnego, skalowanie grafiki oraz punktację 6/6 i komentarze po błędzie. Nie wykonano testu w Moodle.
