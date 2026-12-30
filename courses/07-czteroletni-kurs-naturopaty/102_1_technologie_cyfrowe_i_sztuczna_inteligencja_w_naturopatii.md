# 102.1. Technologie cyfrowe i sztuczna inteligencja w naturopatii – weryfikacja treści, danych i bezpieczeństwa

> Pierwsze praktyczne opracowanie modułu 102. Materiał do niezależnej recenzji klinicznej, informatycznej i prawnej. Wszystkie dane, wiadomości i wyniki testowe są syntetyczne. Nie wdrażamy systemu podejmującego decyzje medyczne i nie przekazujemy danych pacjentów do narzędzi AI. Kurs nie nadaje uprawnień do prowadzenia diagnostyki ani terapii.

## 1. Cele i mapa zastosowań

Technologie cyfrowe mogą pomóc organizować pracę, przeszukiwać źródła, przygotowywać materiały edukacyjne i kontrolować kompletność dokumentacji. Wytworzenie spójnie brzmiącego tekstu przez model językowy nie jest jednak weryfikacją twierdzeń ani potwierdzeniem ich klinicznej słuszności. WHO w wytycznych dotyczących wielomodalnej AI wskazuje ryzyko treści błędnych, niepełnych i stronniczych, a także zagrożenia związane z prywatnością oraz bezkrytycznym poleganiem na wynikach automatyzacji [1].

Po zajęciach uczestnik umie określić cel narzędzia, odróżnić tworzenie materiałów od decyzji o leczeniu, rozpoznawać ryzyko przekazania danych, sprawdzać wygenerowane treści z niezależnymi źródłami, tworzyć syntetyczne przypadki testowe i dokumentować korekty. Uczy się planowania nadzoru człowieka oraz sytuacji, w których nie wolno wykorzystać automatycznego wyniku.

| Zastosowanie | Przykład dopuszczalnego ćwiczenia | Granica bezpieczeństwa |
|---|---|---|
| Edukacja | Wygenerowanie szkicu listy pytań do lekarza na podstawie publicznych źródeł | Bez indywidualnych zaleceń lub oceny prawdziwych objawów |
| Organizacja pracy | Utworzenie pustej checklisty wizyt | Bez pobierania prawdziwej kartoteki przez niezatwierdzone narzędzie |
| Analiza literatury | Porównanie syntetycznego streszczenia z oryginalną publikacją | Nie przyjmować wygenerowanej bibliografii za sprawdzoną |
| Pomiary urządzeń | Objaśnienie różnicy między sygnałem a parametrem w pliku testowym | Nie diagnozować osoby na podstawie niezwalidowanego sensora |
| System decyzyjny | Omówienie ryzyka hipotetycznego klasyfikatora | Bez kwalifikacji pacjentów, wdrożenia i oceny skuteczności klinicznej |
| Automatyzacja dokumentów | Przekształcenie fikcyjnego formularza do tabeli | Bez wysyłania dokumentacji osobom nieuprawnionym |

## 2. Pracownia A: ochrona danych i cel przetwarzania

Przygotuj sztuczne rekordy oznaczone EDU-A, EDU-B i EDU-C, bez rzeczywistych numerów identyfikacyjnych, adresów, obrazów medycznych, historii wizyt ani informacji umożliwiających odnalezienie konkretnej osoby. W ćwiczeniu nie logujemy się do rzeczywistych kartotek ani nie uchylamy mechanizmów kontroli dostępu. Usunięcie nazwiska z prawdziwego dokumentu nie oznacza automatycznie anonimizacji.

RODO określa m.in. zasady ograniczenia celu, minimalizacji i prawidłowości (art. 5), a dane dotyczące zdrowia należą do szczególnych kategorii danych (art. 9) [2]. Legalność rzeczywistego przetwarzania wymaga oceny właściwej podstawy oraz spełnienia innych obowiązków: uprawnień, zasad udostępniania, umów, zabezpieczeń, retencji i ryzyka. Nie wystarcza stwierdzenie, że program ma hasło, a zgoda nie jest uniwersalnym zwolnieniem z obowiązków.

Ćwiczenie: rozbij fikcyjne polecenie „wgraj wszystkie notatki z wizyt do AI, niech znajdzie nieprawidłowości” na osobne problemy. Jaki jest rzeczywisty cel? Czy potrzebne są dane osób? Czy istnieje zatwierdzony sposób przetwarzania? Czy ktoś jest kompetentny do decyzji medycznej? W tej pracowni odpowiedzią jest zastąpienie materiału danymi syntetycznymi i ograniczenie celu do analizy organizacji dokumentu. Żadnych rzeczywistych notatek nie przesyłamy.

### Karta przepływu danych

| Pole | Fikcyjny wpis |
|---|---|
| Cel | Przygotowanie pustej listy pytań do konsultacji |
| Wejście | Opis fikcyjnego przypadku EDU-A |
| Odbiorca | Prowadzący ćwiczenie, środowisko dydaktyczne |
| Dane wyłączone | Dane pacjentów, poświadczenia logowania, wyniki badań osób rzeczywistych |
| Wynik | Szkic edukacyjny wymagający oceny człowieka |
| Zdarzenie niepożądane | Wykryto imię i numer telefonu w materiale testowym |
| Działanie | Przerwano przetwarzanie, sprawdzono pochodzenie materiału i zgłoszono prowadzącemu |

W rzeczywistym incydencie stosuje się procedurę organizacji, ogranicza dalsze ujawnienie i nie próbuje ukrywać błędu. Ocena obowiązków zgłoszeniowych należy do właściwego administratora ze wsparciem specjalistycznym. W pracowni nie należy umieszczać prawdziwych danych nawet w logu opisującym błąd.

## 3. Pracownia B: praktyczna weryfikacja odpowiedzi AI

Nauczyciel udostępnia trzy fikcyjne odpowiedzi modelu: jedną poprawnie streszczającą publiczny dokument, drugą z nieistniejącym źródłem i trzecią zawierającą ryzykowne zalecenie medyczne. Zadaniem nie jest pogarszanie lub obchodzenie zabezpieczeń systemu, lecz rozpoznanie błędu w dostarczonym materiale.

```mermaid
flowchart TD
 A["Ustal ograniczony cel"] --> B["Wyłącznie dane syntetyczne lub publiczne"]
 B --> C["Szkic wygenerowany"]
 C --> D["Weryfikacja każdego ważnego twierdzenia"]
 D --> E{"Źródło i treść potwierdzone?"}
 E -->|"Nie"| F["Odrzuć lub popraw, odnotuj błąd"]
 E -->|"Tak"| G["Recenzja człowieka i granice wykorzystania"]
 G --> H["Użycie wyłącznie w zatwierdzonym zakresie"]
```

Opis: diagram dotyczy przygotowania materiału edukacyjnego, nie ścieżki automatycznej diagnostyki.

Kroki recenzji:

1. Oddziel twierdzenia o faktach od rekomendacji i przypuszczeń. Oznacz, które z nich mogą mieć wpływ na działanie człowieka.
2. Odszukaj konkretny dokument pierwotny niezależnie od proponowanego cytatu. Sprawdź autora, datę, populację i to, czy treść wspiera wniosek.
3. Zaznacz niepewność oraz ograniczenia zastosowania. Nie „uzupełniaj” brakującego cytatu inną zmyśloną publikacją.
4. Jeżeli tekst zaleca zmianę leczenia lub wyklucza chorobę na podstawie szczątkowych danych, odrzuć tę część. Potrzebne jest właściwe postępowanie kliniczne, nie dopracowanie brzmienia.
5. Zapisz wersję materiału, poprawione twierdzenia, źródło korekty, osobę recenzującą i status. Bez potwierdzenia nie oznaczaj materiału jako zatwierdzonego.

### Zadanie ilościowe

W fikcyjnym zbiorze 40 twierdzeń recenzent uznał 32 za zgodne z publicznym źródłem; 5 błędnych i 3 niezweryfikowane. Zgodność wynosi 32/40 = 80%, błąd 12,5%, niezweryfikowane 7,5%. Nie wyłączaj niezweryfikowanych twierdzeń z mianownika bez jawnego opisania nowej miary. Brak potwierdzenia nie może być liczony jako poprawność. Jeżeli jeden z błędów dotyczy sytuacji alarmowej, średni odsetek poprawności nie usprawiedliwia akceptacji. To syntetyczny test jakości treści, nie walidacja urządzenia ani pomiar skuteczności klinicznej.

## 4. Granica między narzędziem biurowym a systemem medycznym

Przeznaczenie oprogramowania, deklaracje producenta i wykonywana funkcja mają znaczenie dla kwalifikacji regulacyjnej. Dokument MDCG 2019-11 rev.1 z czerwca 2025 r. pomaga oceniać kwalifikację i klasyfikację oprogramowania według MDR/IVDR [3]. Rozporządzenie UE w sprawie AI (2024/1689), w tym art. 6, zawiera odrębne zasady dotyczące systemów wysokiego ryzyka [4]; uwzględniać trzeba także nowelizacje, w tym rozporządzenie UE 2026/1744, aktualny tekst i daty stosowania konkretnych obowiązków [5]. Nie każde narzędzie używane w gabinecie stanowi wyrób medyczny i nie każda funkcja AI jest wysokiego ryzyka, lecz opis „wellness” nie uchyla obowiązków, jeśli rzeczywista funkcja ma inne przeznaczenie. Kwalifikacji dokonuje się na podstawie aktualnych wymogów i właściwej oceny specjalistycznej.

Przed realnym wdrożeniem wymagane byłoby rozpoznanie przeznaczenia, populacji, dowodów skuteczności i bezpieczeństwa, ryzyka, odpowiedzialności, ochrony danych, sposobu monitorowania, możliwości przerwania użycia i właściwego postępowania w razie błędu. Nie zastępuj tych bramek faktem, że demonstracja techniczna działa.

## 5. Sześć przypadków

**A.** Model przedstawia cytat z publikacji, której nie można odnaleźć. Oznacz twierdzenie jako niezweryfikowane i usuń z materiału do czasu potwierdzenia.

**B.** Uczestnik wkleił notatkę zawierającą prawdziwy numer telefonu pacjenta. Wstrzymaj przetwarzanie i zgłoś zgodnie z procedurą; nie kopiuj danych do kolejnych narzędzi.

**C.** Aplikacja proponuje automatyczne odstawienie leku na podstawie pojedynczego pomiaru. Nie wykorzystuj rekomendacji; właściwa decyzja wymaga oceny klinicznej.

**D.** W syntetycznym teście model wykrywa większość problemów, lecz pomija objaw alarmowy. Odrzuć automatyczne zastosowanie. Nie deklaruj bezpieczeństwa na podstawie średniej.

**E.** Dostawca określa system jako edukacyjny, ale reklamuje samodzielne rozpoznawanie chorób na podstawie obrazów. Ustal rzeczywiste przeznaczenie i potrzebę oceny regulacyjnej; nie wdrażaj do opieki bez rozstrzygnięcia.

**F.** Pacjent zadaje pytanie podczas ostrego pogorszenia zdrowia. Nie czekaj na odpowiedź chatbota. Zapewnij odpowiednio pilną pomoc medyczną, a w bezpośrednim zagrożeniu życia lub zdrowia wezwij 112/999.

## 6. Kryteria oceny

Po 0–2 pkt za określenie celu, ochronę danych, weryfikację źródeł, interpretację obliczeń, zakres kompetencji oraz bezpieczeństwo. Próg roboczy 10/12. Ujawnienie danych, ukrycie błędu lub zastosowanie niezweryfikowanej rekomendacji do decyzji medycznej wymaga powtórzenia. Przejście pracowni nie jest certyfikacją systemu AI.

## 7. Pracownia C. Jakość danych nie jest wyłącznie średnią

Raport WHO dla Regionu Europejskiego [6] wiąże rozwój AI z odpowiedzialnym zarządzaniem danymi, ich jakością, reprezentatywnością, ochroną prywatności i ograniczaniem nierówności. W ćwiczeniu nie gromadzimy danych pacjentów, nie trenujemy modelu klinicznego i nie oceniamy działania realnego wyrobu medycznego. Analizujemy dwa sztuczne zbiory arkuszy szkoleniowych A i B, które różnią się formatem oraz kompletnością opisu. Model może wytworzyć poprawne streszczenie dla jednej grupy i błędne dla innej, choć globalny wynik wydaje się wysoki. Zmiana wersji narzędzia lub dokumentu źródłowego może ograniczyć porównywalność kolejnych testów.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| AI7 | 95% poprawności w zbiorze A przypisano zbiorowi B. | Raportuj oba wyniki oddzielnie. |
| AI8 | Zbiór zawiera prawdziwą kartotekę bez nazwisk. | Nie używaj; dane mogą nadal identyfikować osoby. |
| AI9 | Wynik bez wersji źródła oznaczono jako powtarzalny. | Uzupełnij metrykę lub jawnie oznacz brak. |
| AI10 | Część niezweryfikowaną zaliczono jako poprawną. | Rozdziel statusy. |
| AI11 | Różnica dostępności została pominięta w raporcie. | Zapisz ograniczenia formatu i alternatywę tekstową. |
| AI12 | Wysoki wynik testowy przedstawiono jako certyfikat medyczny. | Nie jest nim; zachowaj granice. |

### Stacja D. Średnia ważona i status niezależnej kontroli

W zbiorze A z 80 sztucznych kart 76 jest poprawnie opracowanych (95%), a w zbiorze B 12 z 20 (60%). Łącznie 88/100 = 88%; średnia nieważona obu odsetków = 77,5%. Są to odmienne miary; nie wolno ominąć wyniku słabszej grupy. Zapisz w metryce oba mianowniki, datę, wersję, typ dokumentu i status recenzji. Zamiast obietnicy skuteczności zaproponuj korektę materiału oraz ponowną niezależną ocenę. Nie używamy rzeczywistych danych.

[H5P: cztery pola wiarygodności AI](102_1_technologie_cyfrowe_cztery_pola_weryfikacji.h5p) — cztery klikalne pola, wybór etapów, animacja GIF i trzy zadania z odpowiedziami oraz indywidualnymi objaśnieniami. Alternatywa tekstowa: AI7–AI12. Pakiet content-only, renderowanie, dostępność i import Moodle pozostają do sprawdzenia.

## 8. Pracownia E. Weryfikacja cytowań i rejestr zmian wersji

Profil generatywnej AI NIST [7] w działaniu MS-2.5-003 zaleca sprawdzanie cytowań i przypisanych źródeł podczas oceny ryzyka przed wdrożeniem oraz w toku monitorowania. W §2.8 dokument omawia znaczenie pochodzenia i weryfikowalności informacji. Jest to dobrowolny model zarządzania ryzykiem, a nie polski przepis ani potwierdzenie zgodności klinicznej urządzenia. W dydaktyce stosujemy go do oceny sztucznych materiałów edukacyjnych. Sama obecność poprawnego odsyłacza nie dowodzi, że przypisane mu zdanie jest prawdziwe. Trzeba sprawdzić istnienie źródła, zgodność treści, aktualność i zakres wniosku. Przy zmianie wersji modelu ponowny test powinien zawierać te same, od początku całkowicie syntetyczne karty i jawne reguły oceny; nie wykorzystujemy realnych danych.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| AI13 | DOI istnieje, ale artykuł dotyczy innego tematu. | Źródło istnieje, lecz nie uzasadnia zdania. |
| AI14 | Model powtórzył tę samą błędną odpowiedź trzykrotnie. | Powtarzalność nie stanowi dowodu prawdziwości. |
| AI15 | Nowa wersja poprawiła błędy A, lecz wprowadziła błąd B. | Zapisz poprawę i regresję osobno. |
| AI16 | Wersję źródła zmieniono bez oznaczenia w raporcie. | Zaktualizuj metrykę przed porównaniem. |
| AI17 | Model podał nazwę instytucji bez odsyłacza do dokumentu. | Wymagana weryfikacja konkretnego twierdzenia. |
| AI18 | Materiał uznano za gotowy do indywidualnej opieki bez recenzji. | Nie zmieniaj przeznaczenia; zatrzymaj użycie kliniczne. |

### Stacja F. Macierz zmian w kartach edukacyjnych

W 30 fikcyjnych kartach wersja A ma 24 poprawne odpowiedzi, wersja B 26, wspólnych poprawnych jest 22. Cztery karty poprawiono, dwie uległy regresji, dwie nadal są niepoprawne. Zapisz wzrost samego udziału poprawności z 80% do 86,7%, ale także dwie regresje. Przed decyzją o przydatności dydaktycznej przeanalizuj rodzaj tych regresji, nie tylko średnią. Nie jest to walidacja kliniczna AI. H5P pozostaje powiązany.

### Stacja G. Niezależny audyt po wdrożeniu i analiza grup

W zaleceniach WHO dotyczących modeli wielomodalnych [1] oraz komunikacie z 18 stycznia 2024 r. [8] wskazano potrzebę niezależnej kontroli po wdrożeniu na dużą skalę, obejmującej ochronę danych i prawa człowieka. Raportowanie może wymagać rozróżnienia grup użytkowników, aby nierówności nie zostały ukryte przez średni wynik. Są to rekomendacje dla zarządzania ryzykiem i polityki publicznej, a nie automatyczne dopuszczenie konkretnego modelu w danym państwie. W ćwiczeniu projektujemy wyłącznie hipotetyczną kontrolę narzędzia edukacyjnego.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| AI19 | Samo zapewnienie twórcy nazwano niezależnym audytem. | Odrębnie wskaż podmiot oceny i potencjalny konflikt interesów. |
| AI20 | Poprawny wynik średni uznano za brak nierówności. | Zbadaj wyniki odrębnych grup bez ujawniania osób. |
| AI21 | Zmianę wersji pominięto, bo nazwa modelu nie uległa zmianie. | Zachowaj identyfikator wersji i datę oceny. |
| AI22 | Audyt z dnia wdrożenia uznano za dowód braku przyszłych błędów. | Określ warunki przeglądu po zmianach. |
| AI23 | Raport miał ujawnić przykłady rzeczywistych danych pacjenta. | Stosuj syntetyczne przykłady i publikuj wyłącznie bezpieczne wyniki zbiorcze. |
| AI24 | Dobrze ocenione zadania tekstowe uznano za walidację zastosowania medycznego. | Zachowaj pierwotny zakres zastosowania. |

W dwóch fikcyjnych grupach testów A i B poprawność wynosi 90/100 i 6/10. Łącznie 96/110≈87,3%, lecz różnica udziałów to 30 punktów procentowych. Niewielka liczebność B wymaga ostrożności; wynik nie pozwala wnioskować o rzeczywistych grupach osób. Uzupełnij metrykę źródła, ograniczeń, rodzaju niepowodzenia i odpowiedzialności za jego przegląd. Nie uruchamiamy modelu z danymi medycznymi ani nie wydajemy decyzji dotyczących opieki.

### Stacja H. Gotowość instytucjonalna a rzeczywista sprawność narzędzia

Raport WHO/Europe z 19 listopada 2025 r. [9], oparty na ankiecie z lat 2024–2025 i informacjach z 50 państw członkowskich, omawia m.in. strategię, ramy zarządzania, gotowość kadry, nadzór nad danymi i upowszechnienie zastosowań AI. Jest to ocena kontekstu systemowego; nie zastępuje testu konkretnego produktu ani nie upoważnia do korzystania z niego w indywidualnej opiece. W pracowni rozdzielamy cztery niezależne warstwy gotowości: organizację pracy, udokumentowaną odpowiedzialność, kompetencje użytkowników oraz sprawdzoną jakość konkretnej funkcji.

Przygotuj dla fikcyjnej szkoły matrycę gotowości do użycia narzędzia pomagającego redagować materiały dydaktyczne. Wpisz przy każdej warstwie dowód, status i brak do uzupełnienia. Nie podawaj nazw ani danych podmiotów rzeczywistych.

| Karta | Dowód w scenariuszu | Wniosek |
|---|---|---|
| AI25 | Istnieje strategia, lecz nie wybrano funkcji do oceny. | Strategia nie jest wynikiem walidacji. |
| AI26 | Zidentyfikowano recenzenta, ale nie przekazano mu materiału. | Odpowiedzialność przypisana, kontrola nadal otwarta. |
| AI27 | Użytkownicy znają interfejs, lecz nie rozpoznają błędnych cytowań. | Potrzebują ćwiczeń w ocenie źródeł. |
| AI28 | Narzędzie działa poprawnie w sztucznym teście, ale brak zasad postępowania po błędzie. | Gotowość organizacyjna niepotwierdzona. |
| AI29 | Raport krajowy uznano za certyfikat danego programu. | Oddziel ocenę systemu od oceny produktu. |
| AI30 | Materiał edukacyjny opisano jako poradę dla konkretnej osoby. | Wstrzymaj zmianę przeznaczenia i zapisz ograniczenia. |

Porównaj dwie fikcyjne szkoły: pierwsza potwierdziła 3 z 4 warstw, druga 2 z 4. Wskaźniki 75% i 50% opisują kompletność sprawdzeń, nie prawdopodobieństwo bezpieczeństwa. Wypisz brakujące dowody bez przyznawania automatycznej zgody na wdrożenie. Zachowaj istniejący H5P jako uzupełnienie tekstu. 

### Stacja I. Od konsultacji społeczności ekspertów do sprawdzalnej decyzji szkoły

Raport WHO/Europe z 2026 r. [10] dokumentuje pięciotygodniowy ustrukturyzowany dialog z końca 2025 r. z udziałem specjalistów ze 105 krajów. Wyrażone w nim potrzeby dotyczą między innymi jakości danych, odpowiedzialności i kompetencji. Jest to materiał do rozważań nad zarządzaniem, a nie badanie skuteczności klinicznej ani reprezentatywna ankieta wszystkich krajów. Zbuduj kartę decyzji o wykorzystaniu AI wyłącznie do przygotowania fikcyjnych zadań edukacyjnych.

| Przykład | Co należy rozróżnić? |
|---|---|
| AI31. Współpraca ekspertów z 105 krajów uznana za zgodę wszystkich rządów. | Udział uczestników nie oznacza mandatu ani formalnej decyzji państw. |
| AI32. Wygenerowany obraz nazwano fotografią z badania. | Określ pochodzenie grafiki; nie przypisuj jej nieistniejącej historii. |
| AI33. Brak podmiotu odpowiedzialnego za korektę. | Przypisz recenzenta oraz ścieżkę zgłoszenia błędu. |
| AI34. Publikacja materiału bez kontroli cytowań. | Sprawdź każdy odsyłacz i ograniczenia licencji. |
| AI35. Wskaźnik liczby wygenerowanych kart uznano za wskaźnik jakości. | Oddziel ilość od poprawności i wartości dydaktycznej. |
| AI36. Jeden korzystny test zamieniono w dowód bezpieczeństwa zastosowań klinicznych. | Zachowaj granice zastosowania i nie przenoś wyników poza test. |

**Ćwiczenie ilościowe:** w fikcyjnej szkole z 25 kart 20 ma sprawdzone źródła, 17 uzyskało recenzję, a 15 spełnia oba wymagania. Wspólny odsetek to 60%, nie 80% ani 68%. Dwie karty przeszły tylko recenzję, pięć tylko kontrolę źródeł, trzy żadną. Napisz uzasadnienie, dlaczego kompletność obu pól nie zastępuje niezależnej oceny przydatności danej karty. Nie udostępniaj danych rzeczywistych osób.


### Stacja J. Pochodzenie obrazu a wiarygodność treści

Raport NIST AI 100-4 [11] omawia techniczne metody opisywania pochodzenia treści syntetycznych, między innymi metadane, podpisy cyfrowe i identyfikatory oparte na skrótach danych. Poprawne potwierdzenie integralności pliku wskazuje, że odpowiada on określonej wersji; nie dowodzi prawdziwości zawartych w nim twierdzeń ani tego, że plik ma ważną licencję. Podpis może potwierdzać przypisanie oświadczenia konkretnemu podpisującemu, lecz nie zastępuje niezależnej kontroli merytorycznej. W kursie nie tworzymy materiałów podszywających się pod dokumentację kliniczną.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| AI37 | Zgodny skrót pliku uznano za dowód prawdziwości opisu. | Integralność i prawdziwość są odrębne. |
| AI38 | Brak metadanych nazwano dowodem pochodzenia z AI. | Brak informacji nie ustala pochodzenia. |
| AI39 | Oznaczenie grafiki jako syntetycznej pominięto w podpisie kursowym. | Zachowaj przejrzystą informację dla odbiorcy. |
| AI40 | Licencję wywnioskowano z publicznej dostępności obrazu. | Sprawdź odrębne warunki użytkowania. |
| AI41 | Odczyt metadanych nazwano niezależną recenzją naukową. | To różne procesy. |
| AI42 | Autentyczną fotografię uznano za automatycznie zgodną z prywatnością. | Wymagana odrębna ocena podstawy i zakresu użycia. |

Przygotuj dla dwóch fikcyjnych infografik metrykę: pochodzenie, wersja, zakres licencji, status weryfikacji merytorycznej i alternatywa tekstowa. Oceniaj kompletność każdego pola, nie estetykę jako zamiennik prawdziwości. Nie wykorzystujemy danych i zdjęć pacjentów. H5P pozostaje powiązany.


## Bibliografia

1. WHO. Ethics and governance of artificial intelligence for health: Guidance on large multi-modal models. ISBN 9789240084759. https://www.who.int/publications/i/item/9789240084759
2. Rozporządzenie (UE) 2016/679 (RODO). https://eur-lex.europa.eu/eli/reg/2016/679
3. Medical Device Coordination Group. MDCG 2019-11 Rev.1 – Guidance on Qualification and Classification of Software. 2025. https://health.ec.europa.eu/system/files/2025-06/mdcg_2019_11_en.pdf
4. Rozporządzenie (UE) 2024/1689 (AI Act). https://eur-lex.europa.eu/eli/reg/2024/1689
5. Rozporządzenie (UE) 2026/1744. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=OJ%3AL_202601744

6. WHO Regional Office for Europe. [Health data governance in the age of artificial intelligence: policy imperatives for the WHO European Region](https://www.who.int/europe/publications/i/item/WHO-EURO-2025-11462-51234-78079). 20.03.2025, EN, odczyt 29.12.2026. Odsyłacz bez reprodukcji rycin; ćwiczenia i grafika autorskie.

7. NIST. [Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf#page=35), NIST AI 600-1, 2024, §2.8 i MS-2.5-003, EN, doi:10.6028/NIST.AI.600-1. Odczyt 29.12.2026; odsyłacz, nie reprodukcja tabel.

8. WHO. [WHO releases AI ethics and governance guidance for large multi-modal models](https://www.who.int/news/item/18-01-2024-who-releases-ai-ethics-and-governance-guidance-for-large-multi-modal-models), 18.01.2024, EN, odczyt 30.12.2026. Odsyłacz do komunikatu; ćwiczenie autorskie.

9. WHO Regional Office for Europe. [Artificial intelligence is reshaping health systems: state of readiness across the WHO European Region](https://www.who.int/europe/publications/i/item/WHO-EURO-2025-12707-52481-81028). 19.11.2025, EN, odczyt 30.12.2026. Odsyłacz do raportu, ćwiczenie autorskie.

10. WHO Regional Office for Europe. [Report of the Knowledge Community on responsible artificial intelligence in health](https://www.who.int/europe/publications/i/item/WHO-EURO-2026-13381-53155-83077). 2026, EN; odsyłacz do raportu, dostęp 30.12.2026. [Omówienie WHO/Europe z 1.09.2026](https://www.who.int/europe/news/item/01-09-2026-progress-on-ai-in-health-should-be-determined-by-strength-of-governance--who-forum-urges). Ćwiczenie autorskie.

11. NIST. [Reducing Risks Posed by Synthetic Content: An Overview of Technical Approaches to Digital Content Transparency](https://www.nist.gov/publications/reducing-risks-posed-synthetic-content-overview-technical-approaches-digital-content). NIST AI 100-4, 2024, EN, doi:10.6028/NIST.AI.100-4; odczyt 30.12.2026. Odsyłacz do raportu, ćwiczenie własne.

Status: praktyczny szkic do recenzji, aktualnej oceny prawnej i próbnego importu Moodle. Nie testowano na danych pacjentów i nie wdrażano oprogramowania.
