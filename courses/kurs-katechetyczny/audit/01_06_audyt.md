# Audyt redakcyjny lekcji 1.6

1 grudnia 2026 r. · [Katecheza dzieci, młodzieży, dorosłych, seniorów i rodzin wielopokoleniowych](../01_06_katecheza_dzieci_mlodziezy_doroslych_seniorow_i_rodzin_wielopokoleniowych.md)

## Cztery przebiegi

1. **Merytoryczny.** Rozwinięto rozpoczętą lekcję w jej dotychczasowym pliku. Dodano biblijne podstawy przekazu, wychowanie religijne w cyklu życia oraz zastosowania badań nad językiem, motywacją, rozwojem poznawczym i starzeniem się.
2. **Rozszerzający.** Uzupełniono metodykę pracy z rodziną i osobą potrzebującą dostosowania. Opracowano ćwiczenia dotyczące siedmiu sakramentów, scenariusz o Symeonie i Annie, czterotygodniowy plan, studia przypadków i klucz odpowiedzi. Dokumenty katolickie i autorski kodeks mają wskazane podstawy źródłowe.
3. **Multimedialny.** Dodano publiczne filmy i podcast, opisy zastosowań, alternatywy tekstowe oraz odsyłacze językowe. Osadzono pięć autorskich SVG i pięć diagramów Mermaid, w tym dwa rozwinięte z wcześniejszej wersji lekcji przez dodanie odpowiedników tekstowych.
4. **Kontrolny.** Porównano numer i tytuł z aktualnymi plikami kursu, sprawdzono wskazane miejsca dokumentów katolickich i ksiąg autorskich. Skorygowano m.in. numer kanonu macierzy formacyjnej w IVa i zakres zastosowania KKK 1514. Zaktualizowano odsyłacz do lekcji, jej status i progi redakcyjne w [spisie treści](../course.md).

## Pomiary gotowego pliku Markdown

| Cecha | Wynik |
|---|---:|
| Znaki Unicode wraz ze spacjami i znacznikami Markdown | 99 202 |
| Znaki przed bibliografią i katalogiem multimediów | 82 529 |
| Numerowane części lekcji | 43 |
| Tabele | 16 |
| Mermaid | 5 |
| SVG | 5 |
| Studia przypadków | 10 |
| Pytania kontrolne z kluczem | 20 |
| Pozycje bibliograficzne | 35 |
| Pozycje audio i wideo | 12 |

## Kontrola powtórzeń

Sprawdzono numer i znormalizowany tytuł lekcji oraz porównano 123 bloki tekstowe z lekcji z 673 blokami z dziewięciu dostępnych lekcji i opracowań przekrojowych kursu. Dla bloków liczących od 28 wyrazów znormalizowano zapis i porównano identyczność oraz podobieństwo trójek słów. Sprawdzenie wykazało zero identycznych akapitów. Najbliższe pary dotyczyły wspólnych pozycji bibliograficznych, a ich podobieństwo trójek słów wyniosło od 0,022 do 0,026 według współczynnika Jaccarda. Zachowano uzasadnione powroty do pojęć w kluczu odpowiedzi oraz krótsze tekstowe odpowiedniki diagramów. Porównanie objęło dostępne pliki, według stanu sprawdzonego przed publikacją. Ocena podobieństwa opierała się na treści i zgodności leksykalnej.

## Odsyłacze i renderowanie

- Zbadano 62 unikatowe adresy z lekcji. 51 zwróciło poprawną odpowiedź w lokalnej próbie HTTP. Siedem miejsc w Biblii USCCB, publikację Oxford University Press i artykuł Swellera pod adresem DOI sprawdzono dodatkowo przez pobraną treść lub rekord wydawcy. Dwa odsyłacze do kodeksu, które zwróciły błąd HTTP w tej próbie, zweryfikowano przez odczyt przypiętej rewizji GitHub.
- Sprawdzono metadane pozyskiwanych nagrań w stronach wydawców albo publicznych wpisach platform. W katalogu wskazano dostępne transkrypcje, streszczenia i materiały zastępcze. Odtwarzanie całych nagrań, konkretne napisy, licencje na dalsze wykorzystanie i osadzanie wymagają oddzielnej kontroli w środowisku użytkownika.
- Wyrenderowano pięć bloków Mermaid w Chromium i sprawdzono wyświetlanie pięciu SVG, granice obszaru etykiet, opisy alternatywne oraz tekstowe odpowiedniki. Test konwertera repozytorium potwierdził zachowanie hierarchii nagłówków, tabel, odsyłaczy i oznaczenia języka Mermaid w wygenerowanym HTML.
- Przeszło 19 istniejących testów repozytorium obejmujących Markdown, importer Markdown i eksport kursów. Rzeczywiste odtworzenie kursu w instalacji Moodle i renderowanie diagramów przez tę instalację pozostają do sprawdzenia.
