# 1.1. Bibliografia i praca z materiałami

## Źródła kliniczne

- [DermNet – Examination of the skin](https://dermnetnz.org/cme/principles/examination-of-the-skin). Wypisz cechy możliwe do oceny z odległości i te wymagające palpacji. Odnieś do stacji A.
- [Stanford Medicine 25 – Mastering the Skin Exam](https://stanfordmedicine25.stanford.edu/the25/skin-exams.html). Wybierz lekcję o terminologii. Zapisz jeden opis pozbawiony nazwy choroby.
- [NHS – Stevens-Johnson syndrome](https://www.nhs.uk/conditions/stevens-johnson-syndrome/). Do stacji B zaznacz objawy wymagające natychmiastowej oceny.
- [Pacjent.gov.pl – Kiedy wezwać karetkę](https://pacjent.gov.pl/print/pdf/node/2575). Przećwicz zgłoszenie po polsku.
- [GMC – Intimate examinations and chaperones](https://www.gmc-uk.org/cdn/documents/intimate-examinations-and-chaperones_pdf-58835231.pdf). Brytyjski materiał do ćwiczenia komunikacji. Stosuj lokalne procedury.
- [The Skin Cancer Foundation – Self-Exams](https://www.skincancer.org/early-detection/self-exams/). Materiał organizacji pozarządowej. Porównaj cele samokontroli i konsultacji lekarskiej.

## Filmy społecznościowe do analizy

Linki prowadzą do zewnętrznych publikacji. Dobór oparto na tytułach i opisach. Prowadzący przed projekcją sprawdza aktualność, język i dostępność napisów. Nie kopiuj nagrań ani zdjęć pacjentów do Moodle.

| Materiał YouTube | Zadanie |
|---|---|
| [Polska – Mapa skóry](https://www.youtube.com/watch?v=i6sj3k3cfkc) | Ułóż pytanie o zmianę zauważoną podczas samoobserwacji. |
| [Rosyjskojęzyczny wykład KazNMU – Морфологические элементы кожной сыпи](https://www.youtube.com/watch?v=ZOGUodrd8Y4) | Przygotuj słowniczek trzech wykwitów z odpowiednikami polskimi. |
| [Angielski – Dermatological examination, cutaneous semiology](https://www.youtube.com/watch?v=dbKxT8nKGIs) | Rozdziel opis widocznych cech od interpretacji. |
| [Hindi – Proper History Taking](https://www.youtube.com/watch?v=YeFLe4mZgGg) | Materiał ogólny. Przekształć pytanie o objaw w pytanie o czas trwania pojedynczego wykwitu. |
| [RPA – rozmowa z prof. Williem Visserem](https://www.youtube.com/watch?v=e3sJUHg78p0) | Wyjaśnij pacjentowi, po co zgłaszać zmianę, która nie boli. |
| [Tajwan – 黑色素瘤疾病衛教短片](https://www.youtube.com/watch?v=yFJgRlbSqhY) | Zapisz, jak zaproponować obejrzenie podeszew i paznokci. |
 
## Praca własna w Moodle

Zaimportuj oddzielnie animacja.h5p i infografika.h5p do banku zawartości z zainstalowanymi H5P.Column 1.22 oraz H5P.Image 1.1. Pakiety zawierają treść bez bibliotek. W animacji obserwuj moment zmiany decyzji. Otwórz wersję statyczną, jeśli wolisz pracę bez ruchu. Alternatywą jest diagram w rozdziale. Plik quiz.xml importuj w formacie Moodle XML do banku pytań. Po odpowiedzi uzasadnij wybór na przykładzie ze stacji A lub B.

## Stacja C. Od samoobserwacji do konsultacji

[Praktyka OSCE](praktyka.md) · [Przekrój decyzji w SVG](schemat.svg) · [Animacja](animacja.h5p) · [Infografika](infografika.h5p) · [Quiz Moodle XML](quiz.xml)

Poniższe filmy uzupełniają wcześniejszą listę. Sprawdzono adresy i publiczne opisy tych publikacji 27.12.2026. Języki według opisów. Nie oceniono pełnej treści ani napisów. Używaj filmów do ćwiczenia rozmowy, a wskazania kliniczne sprawdzaj w źródłach medycznych. Nie potwierdzono licencji na kopiowanie nagrań. Podano tylko odsyłacze.

| Język i źródło | Zadanie |
|---|---|
| [PL · YouTube, Dermatolog czy kosmetolog?](https://www.youtube.com/watch?v=eARzGHnFG4I) | Wyjaśnij, dlaczego zmieniające się ognisko wymaga oceny lekarskiej. |
| [RU · Бест Клиник, Прием дерматолога](https://www.youtube.com/watch?v=Kh4wB_3VTCc) | Ułóż osobne pytania o zgodę na oglądanie i dotyk. Oddziel fragmenty promocyjne. |
| [EN · Stanford Medicine 25, USA, uczelnia](https://www.youtube.com/watch?v=qI4E9JDs2Tw) | Opisz przygotowanie do oglądania. Które informacje wymagają jeszcze wywiadu? |
| [Hindi · dr Kshitij Arun Manerikar, Skin Cancer](https://www.youtube.com/watch?v=-veV_h-iLuE) | Zamień nazwę choroby na neutralne pytanie o ewolucję zmiany. |
| [EN · CANSA, RPA, NGO](https://www.youtube.com/watch?v=E4BP578bYWk) | Przygotuj zdanie zachęcające do oceny zmiany mimo braku bólu. Pomiń historyczne statystyki. |
| [ZH · Chiny kontynentalne, Bilibili, rumień twarzy i trądzik różowaty](https://www.bilibili.com/video/BV1iQ7rz6Eky/) | Wypisz pytania o początek zaczerwienienia i wcześniejsze kosmetyki. Afiliacja przy szpitalu Uniwersytetu Sun Jat-sena podana w opisie autora. |
| [EN · The Skin Cancer Foundation, USA, NGO](https://www.youtube.com/watch?v=DsWRcNqY3eM) | Porównaj samoobserwację z oceną dermatologiczną. Pomijaj dawne zalecenia organizacyjne z okresu pandemii. |

### Schemat do rozmowy

```mermaid
flowchart TD
 A["Ustal cel wizyty i stan obecny"] --> B{"Zagrożenie życia?"}
 B -->|Tak| C["Wezwij pomoc ratunkową"]
 B -->|Nie| D{"Inne wskazanie do natychmiastowej oceny?"}
 D -->|Tak| E["Zorganizuj pilną pomoc bez zwłoki"]
 D -->|Nie| F["Wyjaśnij cel i zakres oglądania"]
 F --> G{"Zgoda na proponowany zakres?"}
 G -->|Tak| H["Opisz obejrzaną okolicę"]
 G -->|Nie| I["Uszanuj decyzję i ustal ograniczenia"]
 H --> J["Uzgodnij dalszą ocenę i sprawdź zrozumienie"]
 I --> J
```

O każdą dodatkową czynność zapytaj oddzielnie. Przy pogorszeniu wróć do oceny pilności. [Skin Cancer Foundation](https://www.skincancer.org/early-detection/self-exams/) omawia zmiany nowe, zmieniające się i nietypowe. [NHS — anafilaksja](https://www.nhs.uk/conditions/anaphylaxis/) i [NHS — zespół Stevensa-Johnsona](https://www.nhs.uk/conditions/stevens-johnson-syndrome/) służą do kontroli decyzji ratunkowych. W Polsce używaj 112 lub 999.
