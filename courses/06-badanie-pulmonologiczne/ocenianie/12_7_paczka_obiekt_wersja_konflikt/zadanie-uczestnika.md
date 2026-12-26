# 12.7 – Zadanie oceniane: kolejność, identyfikator, retransmisja i wersja 📨

Powiązanie: moduł 12, lekcja 12.7 „Telemedycyna i zdalne monitorowanie”, w szczególności organizacja informacji i odróżnienie raportu od kompletu danych. To odrębne zadanie praktyczno-teoretyczne, nie nowy rozdział i nie instrukcja konfigurowania rzeczywistego systemu. Dane są w całości fikcyjne. Papierowa gra dotyczy katalogu pocztówek szkolnej wystawy. Nie wykonuje się pomiarów, nie analizuje danych zdrowotnych, nie używa urządzeń, nie podejmuje kwalifikacji, diagnoz ani decyzji o leczeniu i nie kontaktuje się z realnymi osobami lub usługami. Oceniane są kompetencje analizy informacji, nie kompetencje kliniczne.

**Czas:** 145 minut: 20 minut wprowadzenia, 105 minut pracy przy czterech stanowiskach, 20 minut omówienia. Możliwa praca indywidualna lub w parach, odpowiedź tekstowa, ustna na podstawie fikcyjnego wydruku albo równoważna dostępna forma. Materiały: kartki i niniejsze tabele, bez kont, skrzynek pocztowych, urządzeń i danych osobowych. Maksimum 12 pkt według osobnego klucza. Bank 12 pytań GIFT służy powtórzeniu, nie zastępuje odpowiedzi uzasadnionych; kontrola statyczna bez importu do Moodle.

## 1. Cele i wprowadzenie

Uczestnik rozróżnia kopię komunikatu od nowego zdarzenia, pamięta o jednostce obserwacji i wersji, potrafi odtworzyć stan katalogu w wybranym momencie bez nadpisywania wcześniej dostępnych danych, rozpoznaje konflikt treści mimo identycznego oznaczenia oraz oblicza oddzielne liczniki wiadomości, obiektów i wersji. Umie też wyjaśnić, dlaczego potwierdzenie odbioru paczki nie jest równoznaczne z potwierdzeniem ważności jej całej zawartości. Ocenia wyłącznie dowody podane na papierze, nie próbuje odtworzyć braków z pamięci albo na podstawie podobieństwa do innych dokumentów.

W3C PROV-DM opisuje pochodzenie informacji przy użyciu obiektów, czynności i odpowiedzialnych uczestników oraz rozróżnia nową wersję od innych form wyprowadzenia zapisów. Na tych zajęciach stosujemy uproszczone papierowe słownictwo, nie implementujemy specyfikacji, nie projektujemy systemu klinicznego i nie deklarujemy zgodności technicznej. W modelu **obiekt** oznacza pocztówkę katalogu. **Wersja** jest oznaczoną postacią jej opisu. **Paczka** to przesyłka papierowa zawierająca jeden opis. **Retransmisja** oznacza ponowne przekazanie już istniejącego opisu. **Konflikt** oznacza, że dwa opisy o tym samym identyfikatorze i wersji zawierają różną treść. Każda z tych jednostek może mieć odrębny licznik.

Istotny jest też czas. Moment utworzenia opisu, moment jego doręczenia i moment sprawdzenia nie są zamienne. Opis utworzony wcześniej może przyjść później. Ostatni w kolejności dostarczonych wierszy nie musi być najnowszą wersją obiektu. Nie każda wersja oznaczona wyższym numerem jest jednak ważna: w tej grze przejście wymaga jawnego potwierdzenia pochodzenia i rozstrzygniętego łańcucha. Nie stosujemy zasady „zawsze najwyższy numer” jako instrukcji informatycznej. Zasady zadania są zamknięte i obowiązują tylko dla podanych kart.

## 2. Rozwiązany przykład

W katalogu są dwie pocztówki P1 i P2. O godz. umownej t1 powstało P1/v1 z etykietą X, a w t2 P1/v2 z Y, jako jawnie potwierdzona korekta v1. V2 dotarła w t3, v1 dopiero w t4. Dodatkowo v2 przekazano ponownie w t5. Należy odróżnić trzy paczki, dwa oznaczone opisy tego samego obiektu i jeden obiekt P1. Kolejność t3,t4,t5 jest kolejnością dostawy, nie kolejnością powstania. Ostatnia paczka z v2 nie tworzy v3. Stan katalogu P1 według potwierdzonego łańcucha jest v2; wcześniejszy opis powinien pozostać w historii gry.

P2 nie pojawiła się w żadnej przesyłce. Nie wiemy, czy jej opis nie istnieje, czy tylko do nas nie dotarł. W tabeli stanu stawiamy U – nierozstrzygnięte. Nie dopisujemy etykiety, nie przypisujemy wartości zero i nie przesądzamy przyczyny. Gdyby pojawiły się dwie różne etykiety P1/v2 bez informacji o korekcie, konflikt wymagałby oznaczenia; samo powtarzanie jednej z nich nie rozstrzyga treści.

![Cztery warstwy: paczka, obiekt, wersja, konflikt](../../assets/12_7_paczka_obiekt_wersja_konflikt.svg)

*Diagram autorski, statyczny; cztery ponumerowane pola. Alt: liczymy paczki, łączymy je z obiektem, rozdzielamy wersje i oznaczamy konflikt.*

```mermaid
flowchart TD
 P["Paczka papierowa"] --> O["Obiekt i identyfikator"]
 O --> V["Wersja oraz źródło"]
 V --> K{"Treść i łańcuch zgodne?"}
 K -->|Tak| S["Stan w wybranym momencie"]
 K -->|Nie lub brak| U["Jawny konflikt albo luka"]
 U --> S
```

Alternatywa: najpierw identyfikujemy paczkę i obiekt, później wersję i źródło. Gdy łańcuch jest zgodny, odczytujemy stan w wybranym momencie; brak lub konflikt pozostaje jawny. To wyłącznie schemat analizy papierowej, nie algorytm rzeczywistego urządzenia.

## 3. Stacja A – dziewięć paczek w kolejności doręczenia (30 minut)

Fikcyjny katalog K obejmuje sześć pocztówek P1–P6. Tabelę uporządkowano według czasu dostawy d1–d9, natomiast czasy powstania mają oznaczenia t1–t6. Wszystkie identyfikatory są przypisane w grze, nie dotyczą rzeczywistych osób.

| Paczka | Obiekt | Wersja | Etykieta | Powstanie | Dostawa | Ślad |
|---|---|---|---|---|---|---|
| A1 | P1 | v2 | Y | t3 | d1 | korekta P1/v1 potwierdzona |
| A2 | P2 | v1 | X | t1 | d2 | oryginał |
| A3 | P1 | v1 | X | t1 | d3 | oryginał |
| A4 | P1 | v2 | Y | t3 | d4 | kopia A1 |
| A5 | P3 | v1 | Z | t2 | d5 | oryginał |
| A6 | P3 | v1 | Z | t2 | d6 | kopia A5 |
| A7 | P4 | v1 | Y | t2 | d7 | oryginał |
| A8 | P4 | v1 | X | t2 | d8 | źródło nieustalone |
| A9 | P5 | v2 | Z | t6 | d9 | brak potwierdzenia pochodzenia |

P6 nie występuje w tabeli. Dla tej gry starsza wersja może być odczytana później, ale nie nadpisuje jawnie potwierdzonej korekty. Łańcuch P1/v2 uznajemy za rozstrzygnięty po dostępności P1/v1 w d3. P5/v2 nie jest potwierdzoną aktualizacją, ponieważ nie ma żadnego P5/v1 ani potwierdzenia pochodzenia. P4/v1 zawiera dwie różne treści pod tym samym kluczem; nic nie rozstrzyga, która jest właściwa. Nie wprowadzamy żadnych dodatkowych reguł wyboru.

1. Oblicz liczbę paczek, liczbę różnych kluczy obiekt+wersja, liczbę różnych obiektów z paczką i liczbę pełnych, rozstrzygniętych aktualnych opisów po d9. Dla każdego podaj mianownik, jeśli opisujesz udział.
2. Wypisz kopie oraz konflikt. Wyjaśnij różnicę między powtórzeniem identycznej etykiety, nową wersją i konfliktem treści pod identycznym kluczem.
3. Przygotuj tabelę stanu każdego P1–P6 po d9 z etykietą lub statusem U (brak rozstrzygnięcia). Rozdziel przyczynę U na trzy kategorie: rozbieżne treści, niepotwierdzony łańcuch, brak paczki. Kategorie są właściwościami tabeli, nie osób.
4. Zapisz porównanie wyniku przed d3 i po d3 dla P1; nie zamieniaj wcześniejszej niepewności w potwierdzony fakt. Wskaż, co umożliwiło odczytanie v2.

Prowadzący sprawdza rachunek, ale wymaga również wskazania konkretnego materiału. Jeżeli odpowiedź brzmi „pięć z sześciu otrzymano”, należy doprecyzować, że chodzi o obecność jakiejś paczki dla pięciu obiektów, nie o pięć rozstrzygniętych opisów.

## 4. Stacja B – stan w trzech momentach (25 minut)

Poniższy odrębny katalog L zawiera cztery pocztówki Q1–Q4. Nie mieszamy go z K. Moment s1 oznacza początek gry, s2 późniejszą dostawę, s3 korektę. Każdy zapis w tabeli jest pełnym umownym pakietem.

| Moment dostępności | Obiekt | Wersja | Etykieta | Ślad |
|---|---|---|---|---|
| s1 | Q1 | v1 | X | potwierdzony |
| s1 | Q2 | v1 | Y | potwierdzony |
| s1 | Q3 | v1 | Z | potwierdzony |
| s2 | Q1 | v2 | Y | korekta v1 potwierdzona |
| s2 | Q2 | v1 | Y | kopia |
| s3 | Q1 | v1 | X | późna kopia v1 |
| s3 | Q3 | v2 | X | korekta v1 potwierdzona |
| s3 | Q4 | v1 | Z | potwierdzony |

Przygotuj trzy kartki „stan dostępny po s1”, „po s2”, „po s3”. Dla Q1–Q4 zachowaj najnowszy potwierdzony opis w każdej migawce; brak oznacz U. Zlicz etykiety X/Y/Z oraz U w każdym momencie. Wypisz, który obiekt zmienił potwierdzoną etykietę pomiędzy s1 a s2, który pomiędzy s2 a s3, a który dopiero uzyskał opis. Nie nazywaj uzyskania opisu zmianą samego obiektu.

Prowadzący pyta, czy tabelą po s3 można zastąpić wcześniejszą kartkę i opisać nią wiedzę dostępną po s1. Odpowiedz, rozdzielając stan obiektu od stanu informacji. Późniejsze potwierdzenie nie było dostępne wcześniej, choć może dotyczyć wcześniejszego zdarzenia. Wybierz jeden przykład późnej kopii i wyjaśnij, dlaczego nie wywołuje nowej zmiany etykiety. Przygotuj krótki raport dla fikcyjnego redaktora, który porównuje dokładnie dwa momenty, nie trzy zlane w jeden.

## 5. Stacja C – potwierdzenie paczki a pełność (25 minut)

Fikcyjni redaktorzy R1–R4 oczekują po trzy pola A, B i C w jednym katalogu. O oznacza potwierdzony odbiór pola, V potwierdzenie zakresu i wersji (obejmuje O), U brak informacji, K konflikt. Nie decydujemy o bezpieczności żadnego realnego systemu.

| Rola | A | B | C |
|---|---|---|---|
| R1 | V | V | O |
| R2 | V | U | V |
| R3 | V | K | V |
| R4 | O | V | V |

Policz V, O bez V, U i K wśród dwunastu pól. Ile ról ma potwierdzony pełny zestaw V? Ile ról ma co najmniej dwa V? Odpowiedz na oba pytania osobno. Po otrzymaniu potwierdzenia R1 C i R4 A zmień ich status O na V. Policz ponownie liczbę V i liczbę pełnych zestawów. Wyjaśnij, dlaczego wzrost liczby zweryfikowanych pól może nie mieć identycznej dynamiki jak wzrost liczby pełnych zestawów. Nie zastępuj nieznanego R2 B danymi R1 B, chociaż pola mają tę samą literę.

Wariant końcowy: odbiorca R3 informuje, że odebrał paczkę zawierającą B, ale nie wyjaśnia konfliktu wersji. Czy wolno automatycznie zmienić K na V? W jaki sposób odnotować dodatkowy fakt bez nadpisywania nierozstrzygniętej treści? Zapisz odrębne pole potwierdzenia odbioru oraz status weryfikacji. Przedstaw graficzny lub tekstowy schemat pokazujący, że odbiór i sprawdzenie wersji to dwa różne pytania.

## 6. Stacja D – raport korekty i dostępna odpowiedź (25 minut)

Redaktor otrzymuje w d10 dodatkową paczkę A10: „P4/v1, Y, kopia A7”. Drugi redaktor chce uznać przewagę dwóch wpisów Y nad jednym X za ostateczne rozstrzygnięcie. Napisz krótkie uzasadnienie, dlaczego liczba kopii tej samej wersji nie usuwa konfliktu A7/A8. Podaj, które elementy pozostają takie same po dodatkowej paczce oraz który licznik rośnie. Nie przypisuj autorstwa A8 bez podstaw.

W d11 pojawia się jawnie potwierdzona korekta P4/v2, etykieta Z, której źródło w grze rozstrzyga konflikt v1. W d12 dochodzi P6/v1, etykieta X, potwierdzony oryginał. Przygotuj raport po d12, zachowując historię i odróżniając nową wersję od pierwszego opisu P6. Wypisz wszystkie aktualne rozstrzygnięte etykiety oraz nadal nierozstrzygnięte obiekty. Podaj zmianę liczby rozstrzygniętych opisów między d9 a d12 i uzasadnij każdy nowy element.

Napisz zdanie dla redaktora, który ma tylko wcześniejszą kartkę: „po d9 znaliśmy ..., teraz dostępne ...”. W osobnym polu wskaż, że nie zmieniłeś treści historycznego wydruku, lecz sporządziłeś nową migawkę. Przygotuj równoważny opis bez tabel lub diagramów, jeśli ktoś woli czytać ciągły tekst. Zakończ dwoma pytaniami kontrolnymi: co pozostaje U, a co potwierdza dopiero nowy zapis? Zaliczenie dotyczy wyłącznie modelu papierowego.

## 7. Multimedia i powtórka

[H5P: cztery warstwy opisu](../../h5p/12_7_cztery_warstwy_opisu.h5p): cztery punkty mapy, cztery ręcznie przełączane slajdy, trzy pytania z feedback i fakultatywny GIF czterech faz (po 0,8 s, jednokrotnie). Alternatywa tekstowa: paczka → obiekt → wersja → konflikt/luka. Nie trzeba oglądać ilustracji ani animacji. Sprawdzono strukturę pakietu statycznie, bez importu i testu działania w Moodle.

- W3C, [PROV-DM: The PROV Data Model](https://www.w3.org/TR/prov-dm/), 30.04.2013; pochodzenie i rewizja, EN.
- Zachary Ives, [Provenance](https://www.youtube.com/watch?v=wyt0Zhbd1T0), Foundations of Biomedical Data Science, 14.10.2016, EN, University of Pennsylvania.
- Copernicus, [Naukowe checklisty](https://www.youtube.com/watch?v=eXUXmf-OjTQ), 14.07.2022, PL. Pytanie: jaki ślad umożliwia sprawdzenie korekty?
- Česká televize, [Digitální stopa](https://edu.ceskatelevize.cz/video/6027-digitalni-stopa), CZ, data nieustalona; jedynie refleksja o pozostawaniu śladów.
- Česká televize, [Digitální stopa a GDPR](https://edu.ceskatelevize.cz/video/8815-digitalni-stopa-a-gdpr), CZ, data nieustalona; refleksja o odpowiedzialności za zapis, nie źródło aktualnej interpretacji prawa.

Metadane sprawdzono 26.12.2026; bez odtwarzania i kopiowania nagrań, niepotwierdzone licencje, wyłącznie odsyłacze. Oryginalny diagram i GIF bez muzyki.
