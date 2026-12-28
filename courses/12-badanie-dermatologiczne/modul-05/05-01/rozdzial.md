# 5.1. Systematyczny przegląd skóry

[Spis treści](../../course.md) · [Pracownia](praktyka.md) · [Multimedia](media.md)

> Szkic dydaktyczny do niezależnego przeglądu dermatologa. Praca na fikcyjnych dokumentach i schematach, bez oglądania, fotografowania lub dotykania uczestników. Przegląd dokumentacji nie jest badaniem klinicznym.

## 5.1.1. Głowa i szyja

Systematyczność oznacza świadome ustalenie zakresu oceny, a nie automatyczne przypisywanie wyniku wszystkim okolicom ciała. Zgodnie z materiałem [DermNet, Examination of the skin][1] opis dermatologiczny uwzględnia lokalizację, rozmieszczenie i morfologię, a pełne badanie może obejmować również włosy, paznokcie i błony śluzowe. W dokumentacji odróżniamy więc powierzchnię skóry głowy, szyję, struktury dodatkowe oraz obszary pozostające poza zakresem. Zapis „bez zmian” wymaga rzeczywistej podstawy. Brak zapisu danej okolicy nie oznacza prawidłowego wyniku.

## 5.1.2. Tułów i fałdy

Różne okolice mają odmienne cechy anatomiczne i warunki obserwacji. Topografia danych nie jest tożsama z rozpoznaniem ich przyczyny. W fikcyjnym opisie każdej okolicy warto odróżnić informację uzyskaną z wywiadu, obserwację udokumentowaną przez właściwą osobę oraz zakres, którego nie oceniono. Niepołączone fragmenty opisu nie uzasadniają deklaracji kompletności całego badania. Szczególnej uwagi wymaga prywatność. [GMC][2] wskazuje, że odczucie intymności zależy także od konkretnej osoby, a zgoda obejmuje określony zakres i może zostać wycofana. Jest to brytyjska wskazówka zawodowa, nie polski przepis. Właściwe zasady prawne i organizacyjne powinny zostać uwzględnione przez prowadzącego klinicznego.

## 5.1.3. Kończyny i przestrzenie międzypalcowe

W danych modelowych rozróżniamy stronę, okolicę oraz powierzchnię. [DermNet, Terminology in dermatology][3] podaje słownictwo rozmieszczenia, np. akralnego i zgięciowego. Taki termin porządkuje opis, lecz sam nie potwierdza etiologii. Szczegółowa lokalizacja pozwala odróżnić podobne zapisy oraz wykazać luki. W przypadku obecności niezgodnych opisów nadajemy im identyfikatory źródeł i nie wybieramy bez uzasadnienia korzystniejszego wyniku.

| Status modelowego pola | Znaczenie |
|---|---|
| Oceniono, wynik zapisano | Znany jest zakres i treść dokumentu. |
| Zgłoszenie osoby | Informacja pochodzi z relacji, nie z obserwacji. |
| Nie oceniono | Zakres jawnie ograniczony. |
| Brak danych | Nie można ustalić, czy ocenę wykonano. |

~~~mermaid
flowchart TD
 A[Fikcyjny dokument] --> B[Okolica i strona]
 B --> C[Zrodlo i data]
 C --> D{Czy zakres jest jawny?}
 D -->|Tak| E[Zapis udokumentowanego wyniku]
 D -->|Nie| F[Oznacz luke bez domyslu]
 E --> G[Przekazanie do recenzji]
 F --> G
~~~

Opis alternatywny: z dokumentu wyodrębnia się lokalizację, źródło i czas. Jeżeli zakres jest niejasny, pozostaje jawna luka. Nie jest to algorytm diagnostyczny.

## 5.1.4. Struktury dodatkowe i miejsca trudne do opisania

Przegląd systematyczny nie powinien sprowadzać wszystkich obszarów do jednej zbiorczej etykiety. [DermNet, Examination of hair and scalp][4] odróżnia obserwacje odnoszące się do włosów od opisu powierzchni skóry głowy. W [Nail terminology][5] rozróżnia się między innymi cechy płytki paznokciowej i zmianę w obrębie wału paznokciowego. W rozdziale 5.1 wykorzystujemy ten podział wyłącznie do wskazywania zakresu opisu; szczegółową ocenę kliniczną struktur dodatkowych omawia się w odrębnych tematach. Ogląd wycinka obszaru nie potwierdza stanu całej okolicy. Na przykład w raporcie podano stan płytki paznokcia palca wskazującego, lecz nie opisano sąsiedniej skóry ani innych palców. Dobrze sformułowana dokumentacja zachowuje tę granicę. Nie próbujemy uzupełniać luk własnym badaniem uczestników ani sprawdzaniem reakcji skóry.

W załączeniu do dokumentacji można podać metrykę identyfikującą okolicę oraz zakres, lecz nie należy kopiować zbędnych danych lub zdjęć. W pracowni stosujemy wyłącznie schematy geometryczne. W przypadku rzeczywistej oceny zakres, prywatność i właściwe kwalifikacje pozostają po stronie kompetentnego zespołu.

## F. Przegląd systematyczny a zakres dokumentacji graficznej

Zdjęcie wybranego obszaru nie świadczy automatycznie o przeprowadzeniu pełnego przeglądu skóry. W dokumentacji należy odróżniać cel rejestracji, lokalizację, datę, zakres oraz informację, czego obraz nie pokazuje. Fotografia może podlegać szczególnej ochronie nawet wtedy, gdy nie przedstawia twarzy. Cechy skóry i kontekst mogą umożliwić identyfikację. Zasady GMC dotyczące wykorzystywania nagrań i obrazów podkreślają poszanowanie godności, prywatności i dobrowolności; nie zastępują polskich przepisów ani zasad placówki. Zgoda na ocenę zdrowia nie jest automatycznie zezwoleniem na każde inne wykorzystanie zdjęcia.

W pracowni używamy wyłącznie autorskich schematów i fikcyjnych rekordów bez zdjęć ludzi. Uczestnik nie prosi koleżanki lub kolegi o odsłonięcie skóry, nie przesyła zdjęć do zewnętrznych usług i nie próbuje samodzielnie stwierdzić anonimowości rzeczywistego obrazu. Brak zdjęcia oznacza brak dokumentacji graficznej, nie brak zmian klinicznych.

## H. Opis barwy a ograniczenia widoczności cechy

Przegląd systematyczny nie powinien sprowadzać oceny zapisu do jednego określenia barwy. DermNet w omówieniu zakażeń bakteryjnych skóry zwraca uwagę, że rumień może być mniej wyraźny w ciemniejszych odcieniach skóry; w tym zakresie dodatkowe informacje o dolegliwościach i obserwacjach mają znaczenie dla właściwej oceny. Nie jest to wskazówka do samodzielnego rozpoznawania zakażenia ani uniwersalny algorytm interpretacji każdego odcienia skóry. W opisie należy rozdzielić naturalne zabarwienie, zmianę opisaną przez osobę i konkretną cechę udokumentowaną przez specjalistę. Brak wyraźnej cechy wzrokowej nie uzasadnia automatycznego wykluczenia problemu. Nie przypisujemy etniczności ani stanu zdrowia na podstawie koloru skóry.

W pracowni korzystamy z opisów słownych i neutralnych diagramów. Nie wykonujemy oglądania uczestników, nie porównujemy ich karnacji, nie używamy zdjęć osób. Zadanie polega na wskazaniu braków danych i ich właściwym przekazaniu specjalistom.

## J. Rozmieszczenie, morfologia i układ zmian w przeglądzie

Materiały szkoleniowe DermNet rozróżniają obszar występowania zmian, ich morfologię oraz wzorzec rozmieszczenia. Rozpoznanie tych pól w raporcie pozwala zobaczyć, czy przegląd obejmował tylko jedno miejsce, czy szerszą okolicę oraz które struktury zostały opisane. Przykładowo „pojedyncza” jest informacją o liczbie; „na lewym przedramieniu” jest informacją o lokalizacji; „linijna” odnosi się do układu lub kształtu w określonym kontekście. Żadna z tych cech osobno nie stanowi rozpoznania przyczyny. Jeżeli kliniczny opis wykorzystuje termin, którego znaczenia nie znamy, należy zachować go z oznaczeniem źródła i zapytać odpowiednią osobę, zamiast zastępować domniemanym rozpoznaniem.

W pracowni stosujemy jedynie geometryczne, syntetyczne oznaczenia obszarów. Porównujemy opis miejsca, liczby i układu. Nie wykonujemy oglądania uczestników, badania skóry ani zdjęć. W rzeczywistej opiece znaczenie poszczególnych cech ustala właściwy personel.

## L. Błony śluzowe — zakres oceny i czas trwania zgłoszonej zmiany

DermNet w materiale o badaniu skóry uwzględnia m.in. błonę śluzową jamy ustnej, wargi oraz spojówki. Udokumentowanie skóry twarzy nie jest automatycznie potwierdzeniem oceny tych struktur. W fikcyjnym raporcie rozróżniamy obszar zewnętrzny, powierzchnię śluzówkową, miejsce i opis zgłaszanych dolegliwości. Nie wnioskujemy o stanie niewidocznej okolicy na podstawie zdjęcia lub notatki z innego obszaru.

NICE NG12, §1.8.2, w kontekście rozpoznawania podejrzenia nowotworu jamy ustnej przywołuje niewyjaśnione owrzodzenie utrzymujące się ponad trzy tygodnie jako przesłankę rozważenia odpowiedniej ścieżki skierowania. Nie oznacza to rozpoznania nowotworu, nie jest też zaleceniem oczekiwania na upływ trzech tygodni przy innych niepokojących objawach. W ćwiczeniu nie oglądamy jamy ustnej uczestników, nie dotykamy zmian i nie wykonujemy zdjęć. Właściwe decyzje kliniczne i zakres oceny pozostają po stronie kompetentnych specjalistów.

## N. Teledermatologia i przegląd systematyczny: zakres dostępnych danych

Brytyjskie [Service Guidance and Standards for Teledermatology 2024][10] zwracają uwagę na jakość obrazu, zgodność fotografii z historią kliniczną i prywatność. [AAD Teledermatology Standards][11] wskazują konieczność dostępności osobistej konsultacji, gdy jest potrzebna lub preferowana. Te dokumenty opisują organizację opieki w odmiennych systemach, nie ustanawiają polskich wymagań prawnych. Ocena zdalna może dostarczyć użytecznych informacji o określonej okolicy; nie jest automatycznie pełnym systematycznym przeglądem wszystkich okolic skóry. Podobnie opis telefoniczny pozostaje relacją, nie dokumentacją obejrzanego obrazu.

W praktyce dokumentacyjnej oddziel informacje o kanale kontaktu, zakresie dostępnego materiału, jakości danych i granicach wyniku. Nie wolno przypisywać prawidłowej cechy okolicy, której nie uwzględniono. W dokumentacji dydaktycznej nie przechowujemy nawet zanonimizowanych zdjęć klinicznych: wyłącznie schematy tekstowe i geometryczne. Właściwy specjalista rozstrzyga, czy istnieje potrzeba oceny osobistej i jaki dalszy zakres jest odpowiedni.

## Źródła

1. DermNet. Examination of the skin, EN, materiał szkoleniowy. [1]
2. General Medical Council. Intimate examinations and chaperones, EN, §§7–13. [2]
3. DermNet. Terminology in dermatology, EN, część Distribution. [3]

[1]: https://dermnetnz.org/cme/principles/examination-of-the-skin
[2]: https://www.gmc-uk.org/professional-standards/the-professional-standards/intimate-examinations-and-chaperones/intimate-examinations-and-chaperones
[3]: https://dermnetnz.org/topics/terminology

4. DermNet. [Examination of hair and scalp][4], EN, materiał szkoleniowy.
5. DermNet. [Nail terminology][5], EN, przegląd 2023.
[4]: https://dermnetnz.org/cme/principles/examination-of-hair-and-scalp
[5]: https://dermnetnz.org/topics/nail-terminology

6. GMC. [Making and using visual and audio recordings of patients – Principles][6], EN; odsyłacz do standardu zawodowego Wielkiej Brytanii.
[6]: https://www.gmc-uk.org/professional-standards/the-professional-standards/making-and-using-visual-and-audio-recordings-of-patients/principles

7. DermNet. [Bacterial skin infections][7], EN, część o odmiennościach widoczności rumienia; odsyłacz do źródła, bez reprodukcji.
[7]: https://dermnetnz.org/topics/bacterial-skin-infections

8. DermNet. [Examination of the skin](https://dermnetnz.org/cme/principles/examination-of-the-skin) i [Terminology in dermatology, Distribution and Configuration](https://dermnetnz.org/topics/terminology), EN; ponowny odczyt 28.12.2026.

9. NICE. [Suspected cancer: recognition and referral NG12, §1.8.2](https://www.nice.org.uk/guidance/ng12/chapter/Recommendations-organised-by-site-of-cancer), EN, odczyt 28.12.2026. Wytyczna brytyjska, nie polska procedura; odsyłacz bez reprodukcji dokumentu.

10. British Association of Dermatologists. [Service Guidance and Standards for Teledermatology 2024, standard 5][10], EN.
11. American Academy of Dermatology. [AAD Teledermatology Standards][11], EN.
[10]: https://cdn.bad.org.uk/uploads/2024/12/16150109/Service-Guidance-and-Standards-for-Teledermatology-2024.pdf#page=21
[11]: https://www.aad.org/member/practice/telederm/standards

Odczyt 28.12.2026. Odsyłacze do wydawców, bez kopiowania grafik i dokumentów.
