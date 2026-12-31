# Ćwiczenie interaktywne: nauka, ewolucja i kosmologia

[Pakiet treści H5P](content.h5p) — 10 pytań jednokrotnego wyboru, po trzy odpowiedzi, próg 65%. Powtórka po pracowni 03.01. Zadania sprawdzają rozróżnienia metodologiczne, arytmetykę na danych fikcyjnych i argumentację, nie deklarację wiary. Informacja zwrotna wyjaśnia odpowiedzi. Wynik nie jest automatycznie oceną kursową.

Pakiet wygenerowano za pomocą Interactify Beta, pobrano i sprawdzono jako archiwum ZIP. Zachowano bez zmian oryginalne h5p.json oraz content/content.json w wariancie content-only, bez ponownej dystrybucji bibliotek wykonawczych. Odbiorca musi mieć odpowiednie wersje bibliotek w Moodle; to nie jest instalator bibliotek. Pełny eksport jest dostępny w aktywności przekazanej prowadzącemu w rozmowie.

Główna biblioteka: H5P.QuestionSet 1.21. Zależności: H5P.MultiChoice 1.16, H5P.Question 1.5, H5P.JoubelUI 1.3, H5P.Transition 1.0, H5P.FontIcons 1.0, FontAwesome 4.5, H5P.Video 1.6, H5P.Components 1.0, jQuery.ui 1.10. Pakiet nie zawiera plików wideo lub audio ani ich kopii.

Kontrole: archiwum poprawne CRC, oba pliki JSON identyczne z eksportem, 10/10 pytań ma dokładnie jedną poprawną odpowiedź z trzech, próg 65%. SHA-256 pliku: 5e5f42210f2ebdae286c6583bcabdc8aeb9eefc780b379e2534601b0055e21aa. Rozmiar 4418 bajtów.

Źródłem pytań jest [pracownia 03.01](../page-01-nauka-ewolucja-i-kosmologia.md) i jej bibliografia. Metadane licencji eksportu nie wyznaczają licencji dołączanych bibliotek; w tym pakiecie nie ma ich kodu. Przed publikacją: przegląd merytoryczny, sprawdzenie wersji H5P w Moodle, import w środowisku testowym, sprawdzenie kompletu pytań, feedbacku, dostępności klawiaturowej i informacji zwrotnej. Importu ani wyników wykonania w Moodle nie potwierdzono.

Specyfikacja: https://h5p.org/documentation/developers/h5p-specification


## Dwa uzupełniające ćwiczenia animowane

1. [Mapa świadectwa historycznego](mapa_swiadectwa.h5p) — cztery klikalne pola z opisami, ręczne etapy i krótki autorski GIF. Rozróżnienie filmu, transkrypcji, przekładu i komentarza. Uzupełnia [pracownię filmu 03.02](../video-01/instructions.md). Nie zawiera kopii wywiadu.
2. [Przesunięcie widma – od modelu do wniosku](przesuniecie_widma.h5p) — klikalna mapa, cztery porównania widm, rzeczywiście zapisana czteroklatkowa animacja przesunięcia linii spektralnych oraz trzy pytania wraz z wyjaśnieniami. Autorskie grafiki matematyczne, **syntetyczne liczby**, nie widma rzeczywistych galaktyk. Górny rząd przedstawia linie odniesienia, dolny ich modelowo przesunięte odpowiedniki. Oba rzędy stosują tę samą skalę długości fali. GIF trwa 3,2 sekundy, bez pętli; cztery stany można odczytać ręcznie lub z tabeli.

| Stan | Linie wzorcowe (nm) | Linie modelowo obserwowane (nm) | z |
|---|---|---|---:|
| A | 400, 500, 600 | 400, 500, 600 | 0 |
| B | 400, 500, 600 | 440, 550, 660 | 0,1 |
| C | 400, 500, 600 | 480, 600, 720 | 0,2 |
| D | 400, 500, 600 | 520, 650, 780 | 0,3 |

Współczynnik z = (długość obserwowana − długość wzorcowa) / długość wzorcowa jest bezwymiarowy. Dla pary 500 i 550 nm otrzymujemy 50/500 = 0,1. W modelu wszystkie trzy linie wydłużają się proporcjonalnie, a nie o tę samą liczbę nanometrów. [NASA, Hubble Cosmological Redshift](https://science.nasa.gov/mission/hubble/science/science-behind-the-discoveries/hubble-cosmological-redshift/) i [Spectroscopy 101](https://science.nasa.gov/mission/webb/science-overview/science-explainers/spectroscopy-101-beyond-temperature-and-composition/) (EN, odczyt 26.12.2026) wyjaśniają zależność między widmem i rozszerzaniem się przestrzeni. Model nie jest analizą prawdziwych obserwacji i nie określa samodzielnie odległości, przyczyn przesunięcia konkretnego widma czy metafizycznej podstawy istnienia.

### Kontrola pilotażu i oceny

Oryginalny Question Set pozostaje bez zmian. W [MoodleDocs: H5P activity](https://docs.moodle.org/502/en/H5P_activity) opisano odrębne raportowanie prób H5P i ustawień ocen/ukończenia aktywności Moodle. Wewnętrzny próg 65% nie jest automatycznie progiem zaliczenia kursu; jeśli każde z dziesięciu pytań ma jeden punkt, siedem poprawnych odpowiedzi odpowiada 70%, sześć 60%. W realnym pilotażu należy sprawdzić wynik, informację zwrotną oraz relacje ustawień aktywności. Nie publikujemy wyników prób jako oceny światopoglądu.

Dla obu animowanych ćwiczeń sprawdź później: poprawne ładowanie zasobów, otwieranie hotspotów, ręczne przejście przez wszystkie cztery stany, GIF oraz równoważne opisy tekstowe, klawiaturę i czytnik ekranu. Nie wymagamy oglądania animacji do zaliczenia. Nowa animacja pokazuje zmianę położenia linii względem stałej skali, nie tylko wyróżnianie kart. Strukturę i zawartość ZIP, PNG oraz cztery klatki GIF sprawdzono programowo. Odtwarzanie w Moodle, dostępność i import nie zostały potwierdzone. Nie modyfikuj istniejącego quizu przy dodawaniu osobnej aktywności.


## Pracownia pilotażowa — oddzielna kontrola formatu, treści i wyniku

Celem jest odróżnienie rzeczywiście zapisanej struktury pliku od uruchomienia ćwiczenia i jego wartości dydaktycznej. [Dokumentacja manifestu H5P](https://h5p.org/documentation/developers/json-file-definitions) określa wymagane pola pakietu, w tym bibliotekę główną, zależności i język. Zgodność podstawowych danych nie dowodzi, że środowisko ma odpowiednie biblioteki ani że dostępna jest klawiaturowa obsługa każdej interakcji. [WCAG 2.2, omówienie kryterium 2.1.1](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html) wyjaśnia znaczenie równoważnej obsługi za pomocą interfejsu klawiatury. W ramach tej instrukcji przygotowujemy wyłącznie scenariusze do późniejszego pilotażu, bez zmian na serwerze i bez wykonywania prób na kontach uczniów.

| Obiekt kontroli | Oczekiwany rezultat w przyszłym pilotażu | Dowód wymagany przed oznaczeniem „zaliczono” |
|---|---|---|
| Oryginalny Question Set | 10 pytań, trzy odpowiedzi, wyjaśnienia, zachowany próg | Zapis wyniku prób w osobnym środowisku testowym |
| Mapa świadectwa | 4 pola pojęciowe, alternatywa tekstowa | Możliwość odczytania i zamknięcia każdego pola |
| Przesunięcie widma | 4 stany zgodne z tabelą; GIF bez pętli | Potwierdzenie odtwarzania, odczyt każdej linii i ręczne przejście |
| Dostępność | Równoważna praca bez domyślnego odtwarzania animacji | Sprawdzenie klawiatury, czytnika ekranu i tekstowej alternatywy |
| Ocena | Wynik ćwiczenia odrębny od oceny kursu | Porównanie z rzeczywistymi ustawieniami aktywności |

[MoodleDocs: H5P activity, wersja 5.2](https://docs.moodle.org/502/en/H5P_activity) informuje, że raport prób H5P i ustawienia oceny lub ukończenia aktywności mają odrębne znaczenie. Nie zakładamy, że wersja Moodle właściciela jest identyczna z dokumentacją 5.2. Przy późniejszym pilotażu trzeba sprawdzić używaną wersję i konfigurację, bez domyślnej zmiany oceny.

### Sześć kart decyzyjnych dla prowadzącego

| Karta | Modelowy problem | Kierunek kontroli |
|---|---|---|
| HP1 | Archiwum ma poprawne CRC, ale nie otwiera się w rendererze. | Oddzielić integralność od zgodności bibliotek i wykonania. |
| HP2 | GIF i statyczna tabela pokazują odmienne wartości. | Porównać dane modelowe i skorygować materiał przed użyciem. |
| HP3 | Student nie może obsłużyć hotspotów klawiaturą. | Nie uznawać pakietu za zweryfikowany pod kątem dostępności. Zapewnić równoważną instrukcję. |
| HP4 | Poprawna odpowiedź ma niezgodne z nią objaśnienie. | Oceniać zgodność merytoryczną klucza i feedbacku osobno. |
| HP5 | Student uzyskał 7/10, lecz ustawienia kursu nie zostały sprawdzone. | 70% w modelu punktacji nie jest automatycznie zaliczeniem kursu. |
| HP6 | Rejestr wskazuje zakończony upload pakietu, ale nie wykonano importu. | Zapisać weryfikację pliku i pozostawić stan uruchomienia jako nieprzetestowany. |

Rozpisz dla każdej karty warunek kontroli i spodziewany wynik, bez udawania wykonania próby. Przykładowo 8 z 10 odpowiedzi to 80%, 6 z 10 to 60%; różnica 20 punktów procentowych nie stanowi miary zmiany światopoglądu ani dowodu trwałej poprawy kompetencji. W przypadku braku danych z testu nie wpisuj zera ani zaliczenia. Przed wykorzystaniem w rzeczywistym kursie przeprowadź niezależną recenzję, a po odrębnej zgodzie pilotaż. Nie zmieniaj oryginalnego quizu, progu, kategorii oceny ani ustawień ukończenia. Nowe odsyłacze sprawdzono 27.12.2026.

## Pracownia pilotażowa II — wersje zasobu, status próby i dostępność ruchu

[Dokumentacja H5P activity Moodle 5.2](https://docs.moodle.org/502/en/H5P_activity) opisuje różnicę między powiązaniem z zasobem w banku treści (alias) a jego kopią: zmiany powiązanego zasobu mogą być widoczne w aktywności, natomiast kopia pozostaje odrębna. Dokumentacja wskazuje także, że kolumna success w raporcie prób informuje o uzyskaniu 100% w aktywności i nie jest tożsama z ustawieniem progu zaliczenia lub warunkiem ukończenia Moodle. Na podstawie pliku w GitHub nie wiemy, jaki sposób powiązania i konfigurację zastosuje prowadzący. Nie dokonujemy importu ani modyfikacji ustawień; przygotowujemy oczekiwane kontrole przyszłego testu.

### Stacja I. Wersja i tożsamość ćwiczenia

W fikcyjnym modelu zdefiniuj pakiet A z dziesięcioma pytaniami i późniejszą wersję B z jednym poprawionym objaśnieniem. Oba mają ten sam tytuł, lecz różne identyfikatory wersji. Na kartach zapisz typ powiązania, zidentyfikowaną wersję treści oraz to, czego nie ustalono. Przy rzeczywistym pilotażu należy odnotować wersję Moodle, bibliotek H5P, identyfikator testowego pakietu i wynik kontroli. Nie zastępuj kopii źródłowej ani nie zmieniaj istniejących aktywności produkcyjnych.

| Karta | Modelowy stan | Oczekiwana kontrola |
|---|---|---|
| HP7 | W modelu użyto aliasu, zasób w banku zmienił się z A na B. | Sprawdzić aktualnie wyświetlaną wersję i objaśnienie; odnotować zmianę. |
| HP8 | Użyto kopii A, później poprawiono oryginał. | Nie zakładać aktualizacji kopii; porównać wersje. |
| HP9 | Tytuł ten sam, brak identyfikatora pakietu. | Nie uznawać tożsamości zasobów z nazwy. |

### Stacja J. Wynik merytoryczny a warunek ukończenia

Dla dziesięciu modelowych pytań po jednym punkcie wyniki 6/10, 7/10, 10/10 to odpowiednio 60%, 70%, 100%. Próg wewnętrzny 65% przekraczają dwa ostatnie wyniki. Nie można z tej arytmetyki wywnioskować, ile osób uzyska status success lub zaliczy cały kurs; w realnym pilotażu należy porównać wynik zawartości, raport prób i warunki ukończenia, zachowując istniejące ustawienia. Wersja Moodle 5.2 jest dokumentacją referencyjną, nie potwierdzoną wersją serwera właściciela.

| Karta | Modelowy stan | Oczekiwana kontrola |
|---|---|---|
| HP10 | 7/10 przekracza wewnętrzny próg 65%, ale brak statusu success w raporcie. | Nie uznawać automatycznie za błąd; sprawdzić semantykę raportu. |
| HP11 | W raporcie widnieje 10/10, ale ukończenie kursu niepotwierdzone. | Zachować odrębność wyniku, raportowanej próby i ukończenia. |
| HP12 | Liczba prób jest większa niż liczba uczestników. | Nie traktować liczby prób jako liczby osób. |

### Kontrola ruchu i dostępności

[WCAG 2.2, 2.2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide) opisuje kryterium dotyczące automatycznego ruchu i aktualizacji. Krótki GIF bez zapętlenia nie jest sam w sobie dowodem pełnej dostępności. Podczas przyszłego testu sprawdź, czy animacja nie przeszkadza w lekturze, czy istnieje równoważny materiał tekstowy i czy osoba może ukończyć ćwiczenie bez konieczności oglądania ruchu. Nie deklaruj spełnienia całego standardu na podstawie pojedynczego kryterium.

Uczestnik przygotowuje sześć oczekiwanych kontroli HP7–12, a przy każdej wskazuje dane niezbędne do wyniku. Wszystkie pozostają w statusie planowanym aż do uzyskania rzeczywistego dowodu. Nie zapisujemy ocen ani danych uczniów. Odsyłacze odczytano 27.12.2026.

## Pracownia pilotażowa III — poprawność modelu astronomicznego i czytelność wykresu

W [NASA Universe Glossary](https://science.nasa.gov/universe/glossary/) rozróżniono przesunięcie dopplerowskie, grawitacyjne i kosmologiczne. Z samej zmiany długości fali w fikcyjnej tablicy nie da się ustalić mechanizmu odpowiadającego za dane rzeczywiste. [NASA Hubble Spectroscopy](https://science.nasa.gov/mission/hubble/science/science-behind-the-discoveries/hubble-spectroscopy/) przedstawia spektroskopię jako metodę pozyskiwania informacji o obiektach, w której identyfikacja cech widma wymaga kontekstu. W ćwiczeniu nie przedstawiamy liczb z modelowych plansz jako pomiarów konkretnej galaktyki. Nie wyprowadzamy też wniosku filozoficznego lub teologicznego bez odrębnych przesłanek. Przed pilotażem prowadzący sprawdza naukowy sens podpisów, nie tylko otwieranie pliku.

### Stacja K. Proporcja, a nie przesuwanie obrazka w dowolny sposób

W dotychczasowym modelu przy z = 0,1 linie 400, 500 i 600 nm przechodzą odpowiednio w 440, 550 i 660 nm. Różnice wynoszą 40, 50 i 60 nm, a udziały wzrostu są identyczne: 10%. W nowym modelowym przykładzie porównawczym ktoś dopisuje 450, 550 i 650 nm, zakładając ten sam przyrost 50 nm. W takim przypadku ilorazy wynoszą 50/400 = 0,125, 50/500 = 0,1 oraz 50/600 ≈ 0,08333. Odpowiedź: ten zestaw nie reprezentuje wspólnego współczynnika przesunięcia w przyjętym uproszczonym modelu. Nie jest to dowód przeciw rzeczywistym obserwacjom astronomicznym; to wykrycie niespójności sztucznej planszy. Karta pozwala prześledzić wynik bez odtwarzania GIF.

### Stacja L. Właściwe pytanie do wizualizacji

[WCAG 2.2, Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast) i [Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) omawiają odpowiednio kontrast istotnych elementów nietekstowych i tekstu. W testowym środowisku należy ocenić rzeczywiście renderowany obraz, rozpoznawalność stanów i czytelność oznaczeń w typowym widoku. Samo posiadanie PNG ani tytuł grafiki nie przesądzają o zgodności. Poniższe czynności opisują przyszłe testy, nie potwierdzają ich wykonania.

| Karta | Modelowy problem | Kierunek kontroli |
|---|---|---|
| HP13 | Trzy linie przesunięto o identyczną liczbę jednostek i podpisano jako wspólny z. | Sprawdzić ilorazy oddzielnie. |
| HP14 | Każdy stan modelu wykorzystuje inną skalę osi. | Sprawdzić legendę oraz porównywalność; nie wyciągać wniosku z liczby pikseli. |
| HP15 | Rozróżnienie stanów zależy jedynie od koloru. | Zapewnić liczby, etykiety oraz równoważny opis tekstowy. |
| HP16 | Uczestnik odczytuje opis alternatywny, ale nie może przejść do zadania. | Sprawdzić rzeczywiste działanie tej samej kolejności interakcji. |
| HP17 | W podpisie wynik modelu przedstawiono jako rzeczywiste widmo galaktyki. | Przywrócić informację o fikcyjnych danych. |
| HP18 | Wynik ćwiczenia potraktowano jako deklarację światopoglądu. | Utrzymać kryteria merytoryczne, nie oceniać przekonań. |

### Stacja M. Dokumentowanie dowodów przyszłego testu

Zapisz oddzielnie wersję pliku, wynik sprawdzenia arytmetycznego, wynik testu klawiaturą i status wykonania próby. Przykład fikcyjny: „modelowe liczby zgodne, renderowanie nieuruchomione”. To nie jest pełna walidacja techniczna. Dla każdej z sześciu kart przygotuj oczekiwany rezultat i warunek zaliczenia testu, ale nie wpisuj zrealizowania bez dowodu z właściwego środowiska. Wszystkie trzy pakiety pozostają w obecnej wersji, bez zmieniania progu, ocen, konfiguracji i zasad ukończenia kursu. Prowadzący ocenia wyjaśnienie rachunków i rozróżnienie poziomów uzasadnienia; nie ocenia osobistej wiary. Odsyłacze odczytano 27.12.2026.

## Pracownia pilotażowa IV — informacja zwrotna i dostępna kolejność

Dobrze zaprojektowane ćwiczenie objaśnia, dlaczego rozwiązanie jest poprawne, i pozwala uczestnikowi odróżnić błąd w rozumowaniu od błędu arytmetycznego. [H5P, Question Set Tutorial](https://h5p.org/tutorial-question-set) opisuje możliwość konstruowania zestawów pytań i dostosowanej informacji zwrotnej. Dokumentacja wskazuje dostępne funkcje, nie potwierdza ich działania w konkretnej wersji Moodle właściciela. W pilotażu należy porównać tekst pytania, klucz, objaśnienia, wynik punktowy oraz sposób udostępnienia informacji uczestnikowi.

### Stacja N. Trzy warstwy informacji zwrotnej

Zespół przygotowuje modelową dodatkową kartę kontrolną, nie zmieniając istniejących pytań. W karcie fikcyjne linie odniesienia mają 400 i 600 nm, obserwowane 480 i 720 nm. Odpowiedź A: z = 0,2 dla obu par; B: z = 80 nm; C: z = 0,3. Najpierw rozpiszemy dwa rachunki: 80/400 = 0,2 oraz 120/600 = 0,2. Następnie dla każdej odpowiedzi formułujemy odrębne objaśnienie. W przypadku A poprawny wynik wynika ze wspólnej proporcji. W B liczba i jednostka wskazują różnicę długości fali pierwszej linii, nie bezwymiarowy współczynnik. W C brak podstaw do przyjęcia 0,3. Informacja zwrotna nie ocenia osoby; wskazuje, który element obliczenia lub interpretacji wymaga poprawy.

[NASA, Hubble Cosmological Redshift](https://science.nasa.gov/mission/hubble/science/science-behind-the-discoveries/hubble-cosmological-redshift/) pozwala porównać wyjaśnienie modelowe z oficjalnym źródłem dotyczącym zjawiska kosmologicznego. Liczby w naszej karcie są wyłącznie ilustracją arytmetyczną. Nie przypisujemy im statusu danych obserwacyjnych i nie wyprowadzamy samodzielnie odległości ani wniosku teologicznego. Nie dodajemy do istniejącego quizu pytania bez osobnej decyzji o aktualizacji jego zakresu.

### Stacja O. Dostępność odpowiedzi i objaśnień

[WCAG 2.2, Focus Order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html) wyjaśnia, że nawigacja sekwencyjna powinna pozostawać logiczna i umożliwiać korzystanie z treści. [WCAG 2.2, Labels or Instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions) dotyczy informacji potrzebnych do prawidłowej obsługi elementów, które przyjmują dane. W przyszłym pilotażu należy odnotować, czy użytkownik jest w stanie odnaleźć treść pytania, odpowiedzi, możliwość sprawdzenia i informację zwrotną. Nie traktujemy poprawności kolejności w dokumencie JSON jako dowodu prawidłowego zachowania fokusu w rendererze. Test wymaga rzeczywistego środowiska, w tym odczytu klawiaturą i technologią wspomagającą.

| Karta | Modelowy problem | Warunek przyszłej kontroli |
|---|---|---|
| HP19 | Odpowiedź poprawna pokazuje inną liczbę w wyjaśnieniu. | Porównać odpowiedź, rachunek i feedback; niezależnie od punktacji. |
| HP20 | Nie wiadomo, czy można wybrać jedną odpowiedź, czy kilka. | Sprawdzić dostępność jasnej instrukcji w aktywności. |
| HP21 | Po sprawdzeniu odpowiedzi fokus przeskakuje w nieoczekiwane miejsce. | Zweryfikować logiczną kolejność i możliwość dotarcia do objaśnienia. |
| HP22 | Informację zwrotną przekazuje wyłącznie zmiana koloru. | Wymagać równoważnego komunikatu tekstowego i kontroli odbioru. |
| HP23 | Uczestnik odczytuje tabelę zamiast GIF, ale nie może przejść do zadania. | Sprawdzić, czy równoważna ścieżka faktycznie umożliwia ukończenie. |
| HP24 | Opis modelu mówi o widmie rzeczywistej galaktyki, choć wartości są skonstruowane dydaktycznie. | Poprawić źródło danych i granicę wniosku przed publikacją. |

### Stacja P. Macierz dowodu i rachunek testowy

Uczestnik planuje 24 fikcyjne kontrole. Dla 18 jest przygotowany oczekiwany rezultat, dla 16 metoda sprawdzenia, dla 12 obie rubryki. Obie: 50%; co najmniej jedna: 18 + 16 − 12 = 22/24, około 91,7%; dwie nie zawierają żadnego pola. To kompletność planu, nie odsetek zaliczonych testów. Nawet przy dwóch rubrykach wymagany jest dowód wykonania. Wynik przyszłego testu zapisuje się osobno od oczekiwania, wraz z wersją pliku i środowiska. Nie zapisujemy rzeczywistych danych uczestników i nie zmieniamy progu 65%, konfiguracji ani ocen.

W dodatkowym modelu ktoś sprawdza poprawność tylko pierwszego pytania i oznacza wszystkie dziesięć jako zaliczone technicznie. Należy odnotować jeden zbadany przypadek oraz dziewięć pozostałych. Prowadzący planuje także próbę każdej z trzech odpowiedzi w co najmniej jednej reprezentatywnej karcie, aby zobaczyć, czy komunikaty różnią się zgodnie z sensem błędu. Jeżeli odpowiedź się nie zapisuje, należy oddzielić problem interfejsu od treści objaśnienia. Jeżeli zapisuje się punktacja, lecz objaśnienie nie jest dostępne, test dydaktyczny nie jest kompletny. 
   
Przykładowy wpis w macierzy: identyfikator pytania, oczekiwana odpowiedź, oczekiwana treść feedbacku, używana metoda nawigacji, status wykonania, wynik i identyfikator dowodu. To propozycja struktury testu, nie gotowy raport z jego wykonania. Nie trzeba rejestrować danych osobowych studentów; przewidziane są jedynie konta i dane syntetyczne w odrębnym środowisku testowym, jeśli jego użycie zostanie zatwierdzone.

Ocena pracowni: po dwa punkty za każdą kartę, cztery za prawidłową arytmetykę karty N oraz cztery za odróżnienie planu od wykonania. Wszystkie trzy pakiety H5P pozostają bez zmian, a te nowe karty służą przygotowaniu późniejszego pilotażu i niezależnej recenzji. Źródła odczytano 27.12.2026.

## Pracownia pilotażowa V — czytelność treści po powiększeniu

W pracowni przygotowujemy przyszły test H5P na wąskim ekranie. W [WCAG 2.2, 1.4.10 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) i [1.4.4 Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) opisano dwa różne wymagania: dopasowanie treści do dostępnego obszaru i możliwość powiększenia tekstu bez utracenia informacji lub funkcji. Dla tekstu czytanego poziomo istotna jest szerokość odpowiadająca 320 pikselom CSS; elementy wymagające układu dwuwymiarowego mogą stanowić wyjątek. Nie rozciągamy tego wyjątku na wszystkie pytania lub instrukcje. Drugie kryterium odnosi się do powiększenia tekstu do 200%, z określonymi wyjątkami. Nie wyciągamy wniosku o pełnej dostępności z jednego testu.

### Stacja Q. Karta odbioru widoku telefonu i komputera

Przygotuj trzy modelowe widoki: domyślny, tekst powiększony do 200%, szerokość równoważna 320 CSS px. W każdym zanotuj, czy da się przeczytać pytanie, wybrać odpowiedź i znaleźć uzasadnienie. Oddziel przypadek czytelnej planszy astronomicznej, która wymaga osobnego obszaru przewijania, od sytuacji, w której cała strona wymaga przewijania w dwóch osiach. Zachowaj tekstową alternatywę z wartościami i jednostkami. Nie wprowadzaj rzeczywistych zmian do serwera.

| Karta | Modelowy problem | Warunek odbioru |
|---|---|---|
| HP25 | Po powiększeniu objaśnienie wychodzi poza okno. | Sprawdzić zawijanie i możliwość przeczytania całości. |
| HP26 | Wąski widok ukrywa przycisk sprawdzenia. | Zachować funkcję i dostępną nawigację. |
| HP27 | Wykres wymaga dwóch osi przewijania. | Ocenić jego rzeczywistą konieczność oraz równoważną tabelę; osobno sprawdzić resztę strony. |
| HP28 | Zmieniła się kolejność kolumn na telefonie. | Sprawdzić sens i kolejność odczytu, nie sam identyczny wygląd. |
| HP29 | Etykieta widoczna tylko częściowo. | Sprawdzić, czy pełna treść oraz sposób jej odczytu są dostępne. |
| HP30 | Wykonano próbę w jednym widoku, zaliczono wszystkie. | Zapisać wykonany wariant, pozostałe oznaczyć jako oczekujące. |

### Stacja R. Matryca zakresu testu

Trzy fikcyjne warianty widoku i cztery funkcje dają 12 odrębnych komórek kontrolnych. Jeśli wykonano 7, a 6 z nich spełnia warunek, zasięg testu wynosi 7/12, wynik wśród wykonanych 6/7. Pozostałe pięć pozostaje niezweryfikowane. Nie przedstawiamy tych liczb jako wyników prawdziwego renderera. Właściwy pilotaż pozostaje otwarty, wszystkie pakiety i istniejące warunki ocen niezmienione. Źródła W3C WAI odczytano 28.12.2026.

## Pracownia W — wyjaśnianie błędów w obliczeniu przesunięcia widma

W [ćwiczeniu H5P](przesuniecie_widma.h5p) poszerzono informację zwrotną dla dziewięciu odpowiedzi. Porównaj zmianę długości fali z ilorazem i względną zmianą: 550 − 500 = 50 nm, 550/500 = 1,1, z = 0,1. Przy 400 nm i z = 0,2 wynik 480 nm można sprawdzić odwrotnie: (480−400)/400 = 0,2. Wyjaśnienie rozróżnia też błąd jednostki od nieuprawnionego wniosku filozoficznego. [Glosariusz NASA](https://science.nasa.gov/universe/glossary/) przedstawia odrębne mechanizmy przesunięcia ku czerwieni: związane z ruchem, grawitacją oraz ekspansją przestrzeni. Dydaktyczny rachunek sam nie identyfikuje mechanizmu ani nie uzasadnia wniosku metafizycznego. Źródło odczytano 29.12.2026. Ocena odpowiedzi, kolejność i konfiguracja pozostają bez zmian; pilotaż renderowania jest otwarty.

## Pracownia X — warstwy świadectwa historycznego

W [mapie świadectwa H5P](mapa_swiadectwa.h5p) poszerzono dziewięć informacji zwrotnych. Odróżnij francuską wypowiedź utrwaloną w 1964 r., jej transkrypcję, angielski przekład i współczesny komentarz. [Autorzy opracowania z 2023 r.](https://arxiv.org/abs/2301.07198) identyfikują trzy warstwy w publikacji: kontekst, przekład oraz tekst francuski. [Berkeley Lab](https://newscenter.lbl.gov/2023/01/26/georges-lemaitre-video-recovered/) wyjaśnia, że początkowego pytania nie zarejestrowano. [VRT – materiał archiwalny](https://www.vrt.be/nl/over-ons/nieuws-over-vrt/eindelijk-teruggevonden-het-historische-interview-over-de-oerknaltheorie) stanowi odrębny odsyłacz do źródła nadawcy, nie kopię nagrania. Dla każdej odpowiedzi zapisz rodzaj źródła, autorstwo, rok i granicę pewności. Jeżeli nie można odnaleźć fragmentu, wpisz brak potwierdzenia zamiast przypisywać komuś nieistniejący cytat. Odczyt odsyłaczy 29.12.2026; nie kopiowano materiału audiowizualnego ani nie potwierdzono licencji redystrybucji. Ocena i konfiguracja bez zmian; pilotaż otwarty.


## Pracownia Y — dostępność informacji zwrotnej i widoczność fokusu

W [WCAG 2.2, 4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) opisano dostępność komunikatów o statusie czynności dla technologii wspomagających także wtedy, gdy komunikat nie otrzymuje fokusu. [Kryterium 2.4.7](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html) dotyczy widoczności fokusu klawiatury. Są to odrębne właściwości, których nie zweryfikuje samo odczytanie manifestu H5P. Nie zakładamy, że każdy komunikat jest komunikatem statusowym w rozumieniu kryterium: istotna jest funkcja i to, czy zmienił się kontekst.

| Karta | Modelowy problem | Warunek odbioru |
|---|---|---|
| HP31 | Po sprawdzeniu odpowiedzi wynik zmienia się bez informacji dla czytnika ekranu. | Sprawdzić dostęp do statusu i objaśnienia. |
| HP32 | Fokus jest niewidoczny po przejściu do następnego przycisku. | Zweryfikować trwały widoczny wskaźnik. |
| HP33 | Wynik jest czytelny, ale nie wiadomo, dlaczego odpowiedź jest błędna. | Osobno ocenić dostępność i jakość wyjaśnienia. |
| HP34 | Odczytano status tylko jednej odpowiedzi. | Zarejestrować zakres tej próby. |
| HP35 | W modelu pojawia się nowe okno z fokusem. | Sprawdzić właściwości zmiany kontekstu oddzielnie. |
| HP36 | Manifest poprawny, więc uznano czytnik ekranu za przetestowany. | Rozdziel kontrolę pliku od rzeczywistego odtwarzania. |

**Symulacja matrycy:** trzy typy komunikatu w dwóch sposobach nawigacji dają sześć kontroli. Jeżeli wykonano tylko cztery, z czego trzy przeszły, zasięg wynosi 4/6, a odsetek spełnienia warunku wśród wykonanych to 3/4. Pozostałe oznacz jako niezweryfikowane. To wartości fikcyjne. Właściwy test Moodle jest nadal otwarty. Nie zmieniono pakietów, ocen ani konfiguracji. Źródła W3C WAI odczytano 30.12.2026.

## Pracownia Z — animacje dostępne bez utraty treści

[W3C WAI, WCAG 2.2, 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) rozróżnia ruch uruchamiany automatycznie, trwający ponad pięć sekund obok pozostałej treści, i automatyczną aktualizację informacji, dla której to ograniczenie czasowe nie obowiązuje. [Kryterium 2.3.3](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) poziomu AAA dotyczy możliwości wyłączania zbędnego ruchu wywoływanego interakcją. Nie utożsamiamy atrakcyjności wizualnej z obowiązkowym ruchem: wykres, klatki statyczne i opis powinny przekazywać tę samą zależność pojęciową. To plan przyszłego odbioru, nie stwierdzenie zgodności z WCAG.

| Karta | Modelowy problem | Warunek odbioru |
|---|---|---|
| HP37 | Animacja automatyczna zapętla się obok tekstu. | Ocenić możliwość jej zatrzymania albo ukrycia. |
| HP38 | Krótka animacja zawiera jedyną informację o wyniku. | Zapewnić równoważny opis statyczny. |
| HP39 | Wybór odpowiedzi uruchamia dekoracyjny ruch. | Sprawdzić możliwość wyłączenia przy zachowaniu funkcji. |
| HP40 | Wyłączono ruch, ale zniknęły też wyjaśnienia. | Zachować pełną treść i wynik. |
| HP41 | System preferuje ograniczenie ruchu. | Zweryfikować zachowanie odtwarzacza w tym wariancie. |
| HP42 | Poprawny plik GIF uznano za dowód dostępności. | Oddziel walidację archiwum od testu interakcji. |

**Warsztat:** przygotuj dwie równoważne ścieżki pokazujące zależność między długością fali a względną zmianą: sekwencję plansz i tabelę wartości z objaśnieniem. W fikcyjnej matrycy trzech pakietów i dwóch wariantów ruchu mamy sześć kontroli; cztery wykonane, trzy pozytywne, dwie niezweryfikowane. Zasięg 4/6, wynik wśród wykonanych 3/4. Sprawdzenie przeprowadza się dopiero w zatwierdzonym środowisku testowym. Pakiety, progi i konfiguracja niezmienione. Źródła odczytano 30.12.2026.


## Pracownia AA — kolor, etykiety i kontrast infografiki

[WCAG 2.2, 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) rozróżnia wykorzystanie koloru od sytuacji, w której kolor jest jedynym nośnikiem znaczenia. [Kryterium 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) wymaga kontrastu co najmniej 3:1 dla istotnych elementów graficznych oraz informacji umożliwiającej rozpoznanie aktywnych kontrolek i ich stanów względem sąsiednich barw, z przewidzianymi wyjątkami. To odrębne wymagania: wysoki kontrast czerwieni i zieleni nie wystarcza, gdy od rozpoznania barwy zależy ustalenie, czy odpowiedź jest poprawna. W infografice historycznej można połączyć kolor z numerami etapów, tekstem i kształtem. Nie zmieniamy naukowego znaczenia przedstawianych zjawisk, np. nie utożsamiamy astronomicznego przesunięcia widma z dekoracyjnym kolorem przycisku.

| Karta | Modelowy problem | Warunek odbioru |
|---|---|---|
| HP43 | Poprawną odpowiedź wyróżnia tylko zieleń. | Dodaj widoczne słowo i symbol. |
| HP44 | Stan aktywny etapu oznaczono wyłącznie kolorem. | Zapewnij odrębne, widoczne oznaczenie stanu. |
| HP45 | Kontrast elementu wynosi 2,99:1. | Nie zaokrąglaj wyniku do progu. |
| HP46 | Widoczność przycisku uznano za dowód dostępności czytnika. | Zweryfikuj właściwości oddzielnie. |
| HP47 | Zmieniono barwy, ale zaginęły jednostki wykresu. | Zachowaj znaczenie i etykiety. |
| HP48 | Poprawny obraz uznano za przetestowane H5P. | Wymagana próba renderowania i obsługi. |

**Warsztat:** przygotuj modelowy wykres z dwiema liniami oznaczonymi symbolami i nazwami. W fikcyjnej matrycy ośmiu kontroli sześć wykonano, pięć spełniło kryterium: zasięg 75%, wynik wykonanych 5/6. Nie są to wyniki realnego testu Moodle. Źródła odczytano 31.12.2026. Pakiety, punktacja i konfiguracja pozostają bez zmian.
