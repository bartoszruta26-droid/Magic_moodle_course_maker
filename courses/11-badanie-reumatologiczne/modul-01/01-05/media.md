# 1.5. Epidemiologia — kto trafia do mianownika?

[Spis kursu](../../course.md) · [Badanie reumatologiczne i dokumentacja](../../1_1_cele_zakres_metodologia.md)

**Cel na 15 minut.** Uczestnik odróżnia przypadki istniejące od nowych zachorowań, dobiera mianownik i wyjaśnia, dlaczego liczba wizyt w poradni nie wystarcza do ustalenia ryzyka zachorowania w populacji.

## 1. Zadanie przed odsłonięciem grafiki

W fikcyjnej zamkniętej grupie 1050 dorosłych 1 stycznia 50 osób miało reumatoidalne zapalenie stawów (RZS). W ciągu roku u kolejnych 10 osób po raz pierwszy wystąpiła choroba. Wszyscy pozostali pod obserwacją, a na koniec roku wszystkie dotychczasowe przypadki nadal spełniały przyjętą definicję. Liczymy osoby. Kolejny napad objawów ani kolejna wizyta tej samej osoby nie tworzą nowego przypadku.

1. Oblicz odsetek osób z RZS na początku roku.
2. Ustal, ile osób mogło po raz pierwszy zachorować. Jaki odsetek tej grupy zachorował?
3. Oblicz odsetek osób z RZS na koniec roku. Wyjaśnij, dlaczego różnica między dwoma odsetkami z punktów 1 i 3 nie jest równa wynikowi punktu 2.

[Ćwiczenie H5P](rzs.h5p) można rozwiązać przed pokazaniem klucza.

## 2. Klucz i omówienie

![Chorobowość początkowa 4,76%, zapadalność skumulowana 1%, chorobowość końcowa 5,71%](rzs.svg)

W obu przekrojach mianownik wynosi 1050. Różnica chorobowości wynosi 10/1050, czyli około 0,95 punktu procentowego. Do obliczenia rocznego ryzyka wyłączamy z mianownika 50 osób chorujących na starcie. Otrzymujemy 10/1000, czyli 1% w ciągu roku. Te wartości ilustrują rachunek i nie są oszacowaniem epidemiologii RZS w Polsce.

**Wariant rozszerzony.** Przyjmij, że wszystkie nowe zachorowania wystąpiły dokładnie w połowie roku. Osoby pozostające bez RZS wnoszą 990 osobolat, a 10 osób, które zachorowały, wnosi po pół roku. Łącznie to 995 osobolat ryzyka. Gęstość zapadalności wynosi 10/995 × 1000 ≈ 10,05 na 1000 osobolat. To miara z jednostką czasu w mianowniku. Bez informacji o czasie do zachorowania nie dało się wcześniej wyliczyć jej dokładnie.

[Edytowalne obliczenia w draw.io](rzs.drawio.xml) · [Źródło Mermaid](rzs.mmd)

```mermaid
flowchart TD
 A["Jakie pytanie stawiasz?"] --> B["Ile osób choruje w wybranym dniu?"]
 A --> C["Ile osób zachorowało w okresie obserwacji?"]
 B --> D["Chorobowość punktowa: obecne przypadki / cała populacja w tym dniu"]
 C --> E{"Jaki mianownik odpowiada pytaniu?"}
 E -->|Osoby bez choroby na początku| F["Zapadalność skumulowana w zamkniętej grupie przy pełnej obserwacji"]
 E -->|Łączny czas narażenia na zachorowanie| G["Gęstość zapadalności: nowe przypadki / osoboczas"]
```

## 3. Zastosowanie w poradni

W parach porównajcie kartę pacjentki z pierwszymi objawami w listopadzie i rozpoznaniem w lutym z kartą pacjenta, który po przeprowadzce zgłosił się po raz pierwszy do tej poradni z rozpoznaniem sprzed pięciu lat. Który rekord wliczycie do nowych rozpoznań w lutym?

**Rozwiązanie.** Tylko pierwszy, jeżeli definicją jest pierwsze rozpoznanie RZS w życiu. Przy analizie początku objawów pierwszy przypadek przypada na poprzedni rok. Datę pierwszej wizyty w placówce można wykorzystać do opisu napływu pacjentów. Nie zastępuje ona daty zachorowania. Zanim porównasz dwie poradnie, sprawdź definicję przypadku, obszar objęty obserwacją, strukturę wieku i sposób usuwania powtórzeń. Ryzyko populacyjne nie rozstrzyga o rozpoznaniu u pojedynczego pacjenta.

**Ocena.** Przyznaj po jednym punkcie za poprawne trzy mianowniki, rozróżnienie osób i osobolat oraz uzasadnienie wyboru daty. Maksimum 5 punktów. Przy błędzie poproś o wskazanie, kogo należy włączyć do grupy ryzyka.

## 4. Materiały źródłowe i prawa

| Materiał | Język, pochodzenie i zadanie |
|---|---|
| [Kwestionariusz dla pacjenta z RZS, PDF](https://pacjent.gov.pl/sites/pacjent/files/2019-09/kwestionariusz_rzs.pdf) | PL, Pacjent.gov.pl. Odszukaj pole początku objawów. Pracuj wyłącznie na danych fikcyjnych. |
| [Foundations of Epidemiology, s. 15 podręcznika](https://open.oregonstate.education/epidemiology/open/download?type=print_pdf#page=25) | EN, Marit L. Bovbjerg, Oregon State University, 2020. Porównaj liczebność, chorobowość i zapadalność. [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), z wyjątkiem elementów oznaczonych inaczej. Przy wykorzystaniu podaj autora, źródło, licencję i zmiany. Licencja obejmuje zastosowania niekomercyjne. |
| [CDC — Measures of Morbidity, ćwiczenie 3.2](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section2.html) | EN, archiwalna lekcja CDC, USA. Sklasyfikuj podane ilorazy według mianownika. |
| [Rheumatoid arthritis](https://www.who.int/news-room/fact-sheets/detail/rheumatoid-arthritis) | EN, WHO. Wyjaśnij, dlaczego podane 18 mln osób żyjących z RZS na świecie w 2019 r. to liczba przypadków istniejących, a nie liczba nowych zachorowań w roku. |
| [Rheumatoid Arthritis](https://rheumatology.org/patients/rheumatoid-arthritis) | EN, American College of Rheumatology. Porównaj opis objawów z wymogiem zdefiniowania przypadku w rejestrze. |

Poza wskazaną licencją podręcznika materiały zewnętrzne udostępniono wyłącznie jako odnośniki. Nie potwierdzono uprawnień do ich reprodukcji w kursie. Nie skopiowano kwestionariusza, rycin ani pytań wydawców.

**Status H5P.** Pakiet treści wymaga zainstalowanej biblioteki H5P.MultiChoice 1.16 z zależnościami. Zawiera jedno pytanie, cztery odpowiedzi i odrębne komentarze. Grafika jest osobnym materiałem. Zweryfikowano ZIP, oba JSON-y, nazwę biblioteki, klucz i obliczenia. Brak testu importu i odtwarzania. Przed ocenianiem sprawdź komentarz po błędzie, wynik 0/1, ponowienie i 1/1 po prawidłowej odpowiedzi. Pole licencji H5P pozostaje nieokreślone (U).
