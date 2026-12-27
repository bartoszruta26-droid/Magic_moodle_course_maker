# 2.3. Funkcje skóry – materiały do stacji

[Wykład](rozdzial.md) · [OSCE](praktyka.md) · [Quiz Moodle XML](quiz.xml) · [Animacja H5P](animacja.h5p) · [Infografika H5P](infografika.h5p)

![Bariera – ustal ekspozycję. Splątanie po wysiłku w upale – wezwij pomoc i rozpocznij chłodzenie. Świąd – ustal pierwszy objaw.](schemat.svg)

Animacja kolejno wyróżnia trzy karty przez 1,6 s każdą. Po odtworzeniu nazwij pierwszą czynność w każdym przypadku. Wersja statyczna pozwala pracować bez limitu czasu.

```mermaid
flowchart TD
 A["Oceń kontakt i oddech"] --> B{"Splątanie po przegrzaniu?"}
 B -->|Tak| C["112 lub 999 i szybkie chłodzenie"]
 C --> D["Nadzoruj oddech i nie podawaj płynów doustnie"]
 B -->|Nie| E{"Inne zagrożenie życia?"}
 E -->|Tak| F["Wezwij pomoc i udziel pierwszej pomocy"]
 E -->|Nie| G{"Co dominowało na początku?"}
 G -->|Pieczenie dłoni| H["Odtwórz ekspozycję i mapę zmian"]
 G -->|Świąd| I["Ustal wygląd przed drapaniem i zbadaj czucie"]
 H --> J["Przekaż wynik i ograniczenia"]
 I --> J
```

Schemat dotyczy kart OSCE. Brak reakcji i brak prawidłowego oddechu wymagają natychmiastowej RKO i użycia dostępnego AED.

## Filmy do pracy krytycznej

27.12.2026 sprawdzono publiczne karty, tytuły i dostępne opisy filmów. Języki według publikacji, bez pełnego odsłuchu i kontroli napisów. Wyłącznie odsyłacze do wydawców. Nie potwierdzono licencji na kopiowanie. Autor materiału na Bilibili wyraźnie zastrzega dalszą publikację. Nie utrwalaj danych ani wizerunków. Materiały komercyjne służą ocenie argumentacji, bez rekomendacji produktów.

| Język i pochodzenie | Publikacja | Zadanie |
|---|---|---|
| PL, Polska, BasicLab Dermocosmetics, komercyjny | [Bariera hydrolipidowa](https://www.youtube.com/watch?v=qicj0bWU3oc) | Wskaż jedną obietnicę marketingową i zaproponuj mierzalny wynik do jej sprawdzenia. |
| RU, Pro You Professional, komercyjny | [Из чего состоит липидный барьер кожи?](https://www.youtube.com/watch?v=iY0KDCVhXxU) | Oddziel funkcję ceramidów od twierdzeń o skuteczności konkretnej formulacji. |
| Hindi, Indie, Medanta Patna | [त्वचा की एलर्जी](https://www.youtube.com/watch?v=BHXpMwuBttQ) | Które objawy mogą występować także przy podrażnieniu? |
| Suahili, Afryka, Citizen TV Kenya | [Jukwaa La Afya – Eczema](https://www.youtube.com/watch?v=Jh7qxm2tPLA) | Ułóż dwa pytania o wpływ wyprysku na pracę i sen. |
| ZH, Chiny, prof. Yang Xichuan, Bilibili | [湿热雨水天，小心皮肤病](https://www.bilibili.com/video/BV1zuGgzgE4w/) | Rozważ macerację i zakażenie przy świądzie stóp po zamoczeniu. Jakich danych brakuje? |
| EN, USA, University of California Television | [We Are Itching to Tell You About Pruritus](https://www.youtube.com/watch?v=DGuKw0tahBI) | Odróżnij przyczynę świądu od skutku drapania. |
| EN, USA, NGO National Eczema Association | [Eczema Education Webcast – Itch](https://www.youtube.com/watch?v=bMRSySz4q-8) | Zaproponuj sposób monitorowania nasilenia świądu i wybudzeń. |
| EN, Wielka Brytania, NGO British Red Cross | [Heat exhaustion – first aid](https://www.youtube.com/watch?v=_UT7PO_gd50) | Film dotyczy wyczerpania cieplnego. Porównaj z CDC i powiedz, co zmienia splątanie w stacji B. |

## Kontrola kliniczna

- [DermNet – funkcja bariery](https://dermnetnz.org/topics/skin-barrier-function) oraz [wyprysk z podrażnienia](https://dermnetnz.org/topics/irritant-contact-dermatitis) – wpływ pracy mokrej i uszkodzenia bariery.
- [CDC/NIOSH – choroby związane z gorącem](https://www.cdc.gov/niosh/heat-stress/about/illnesses.html) – udar cieplny również przy obfitym poceniu. W Polsce stosuj numery 112 lub 999.
- [European Guideline on Chronic Pruritus, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12529596/) – kolejność zmian, czas trwania, różnicowanie i monitorowanie dolegliwości.

## Weryfikacja przed użyciem

Pakiety treści wymagają zainstalowanej biblioteki H5P.Image 1.1. Animacja zawiera GIF, infografika PNG. U oznacza nieokreśloną licencję materiału własnego. Zweryfikowano ZIP, CRC, JSON, ścieżki i dekodowanie obrazów. Quiz jest osobnym plikiem XML do banku pytań. Po imporcie próbnym sprawdź animację trzech wyróżnień, tekst alternatywny, skalowanie, komentarz po błędzie i wynik 6/6. Nie przeprowadzono testu w Moodle.
