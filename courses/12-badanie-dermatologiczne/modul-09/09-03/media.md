# 9.3. Rozmowa, zgoda i skierowanie

[Spis](../../course.md) · [Wykład](rozdzial.md) · [OSCE](praktyka.md) · [Quiz](quiz.xml)

## Filmy do dyskusji

30.12.2026 sprawdzono tytuły, adresy i dostępne opisy w indeksie stron źródłowych. Język według metadanych. Nie przeprowadzono pełnego odsłuchu ani testu odtwarzania z Polski. Korzystaj z odsyłaczy u wydawców. Nie potwierdzono otwartych licencji na kopiowanie, osadzanie lub tłumaczenie. Bilibili zastrzega zgodę autora na ponowną publikację. Przed zajęciami uprzedź o tematyce intymnej i umożliw pracę z kartą tekstową. Nie zbieraj historii zdrowia uczestników.

| Język lub kontekst | Nagranie | Zadanie |
|---|---|---|
| PL | [Poznaj prawa pacjenta — prawo do intymności i godności](https://www.youtube.com/watch?v=j_dyRSyt2KQ) | Zaproponuj neutralne pytanie o obecność obserwatora. |
| RU, Правовые вопросы медицины | [Ситуация №18 — zgoda na konkretną interwencję](https://rutube.ru/video/d46dc9feaa4666d0997bef89561ba76e/) | Jak sprawdzić, co obejmuje zgoda? Nie przenoś rosyjskich reguł prawnych do Polski. |
| EN, uczelnia, U of M Center for Bioethics | [Informed Consent: Beyond “Consenting” the Patient](https://www.youtube.com/watch?v=xvAy9rQZ-f4) | Jak sprawdzisz zrozumienie propozycji bez presji? |
| Hindi, dr Chandni Sehgal | [हर मरीज को अस्पताल में अपने ये अधिकार जरूर पता होने चाहिए](https://www.youtube.com/watch?v=3zPESieLWMQ) | Ułóż prostą wypowiedź o prawie do zadawania pytań. |
| Afryka, Ghana Health Service | [The Patient’s Charter](https://www.youtube.com/watch?v=5vGIKLGwq5I) | Wskaż dwie czynności organizacyjne chroniące prywatność. |
| Chiny, Bilibili | [医患沟通 — komunikacja kliniczna](https://www.bilibili.com/video/BV1ov41zgEC6/) | Przećwicz reakcję na milczenie po propozycji dotyku. |
| NGO, Lichen Sclerosus Support Network, EN | [Vulva Checks for Vulvar Cancer](https://www.youtube.com/watch?v=ufB25GcOG04) | Wyjaśnij różnicę między zauważeniem zmiany a rozpoznaniem histologicznym. |

## Źródła kliniczne i organizacyjne

- [Rzecznik Praw Pacjenta — godność i intymność](https://www.gov.pl/web/rpp/prawo-pacjenta-do-godnosci-i-intymnosci--szacunek-ktory-nalezy-sie-kazdemu-pacjentowi) — stacje 1 i 2.
- [GMC — Intimate examinations and chaperones](https://www.gmc-uk.org/cdn/documents/intimate-examinations-and-chaperones_pdf-58835231.pdf) — wzorzec komunikacji brytyjskiej, nie źródło polskiego prawa.
- [NICE NG12 — podejrzenie nowotworu](https://www.nice.org.uk/guidance/ng12/resources/suspected-cancer-recognition-andreferral-pdf-1837268071621) — stacja 3, skierowanie według miejscowej procedury.
- [EAU — zakażenia urologiczne, zgorzel Fourniera](https://uroweb.org/guidelines/urological-infections/chapter/the-guideline) — stacja 4.

## Materiały własne

![Cztery decyzje w badaniu](schemat.svg)

[Animacja](animacja.h5p) stopniowo odsłania plan rozmowy. [Infografika](infografika.h5p) pokazuje wszystkie kroki jednocześnie. Oba pakiety zawierają treść dla H5P.Image 1.1 bez kodu biblioteki. Wymagają jej instalacji w środowisku docelowym. Po imporcie sprawdź animację do końca, czytelność na telefonie i tekst alternatywny. W stanie nagłym nie czekaj na zakończenie badania.

[Źródło Mermaid](decyzja.mmd)

```mermaid
flowchart TD
 A["Wywiad i ocena ogólna"] --> B{"Podejrzenie stanu nagłego?"}
 B -->|Tak| C["Natychmiast wezwij pomoc"]
 B -->|Nie| D{"Uzgodniono zakres?"}
 D -->|Tak| E["Oglądaj za zgodą"]
 D -->|Nie| F["Uszanuj odmowę"]
 E --> G{"Wycofanie zgody?"}
 G -->|Tak| H["Zatrzymaj badanie i zapewnij prywatność"]
 G -->|Nie| I["Zapisz wynik i ograniczenia"]
 H --> I
 F --> I
 I --> J{"Niewyjaśnione owrzodzenie sromu?"}
 J -->|Tak| K["Pilna diagnostyka specjalistyczna"]
 J -->|Nie| L["Oceń inne wskazania i ustal dalszą opiekę"]
```
