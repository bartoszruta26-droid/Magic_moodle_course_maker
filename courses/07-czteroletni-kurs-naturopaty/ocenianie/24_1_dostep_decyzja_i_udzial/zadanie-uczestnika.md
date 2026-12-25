# 24.1. Zadanie oceniane — dostępność informacji, decyzja i uczestnictwo w profilaktyce

🎯 **Cel:** odróżnić pokrycie informacją, potwierdzoną decyzję i frekwencję od skuteczności klinicznej; obliczać wskaźniki przy różnych mianownikach i rozpoznawać nierówności dostępu bez wywierania nacisku. Czteroletni kurs naturopatii, semestr II. Powiązanie: [lekcja 24.1](../../24_1_profilaktyka_medyczna_i_promocja_zdrowia.md). Praca pisemna na syntetycznych liczbach, około 45–60 minut. Ocenianie: osobny klucz 12 pkt oraz osobny bank 12 pytań. Nie kwalifikujemy do przesiewu, nie pobieramy próbek, nie tworzymy indywidualnych zaleceń i nie kontaktujemy się z rzeczywistymi pacjentami.

## 🧠 Przygotowanie: trzy różne pytania o ten sam projekt

Zorganizowana profilaktyka nie polega na wybieraniu jak największej liczby badań i zwiększaniu frekwencji za wszelką cenę. W odniesieniu do przesiewu WHO wyjaśnia, że całe działanie wymaga wiarygodnych dowodów korzyści, uwzględnienia szkód, dostępności dalszej oceny i monitorowania jakości [1]. Nie każdy test nadaje się do przesiewu. Zaproszenie jest etapem organizacyjnym, nie wynikiem badania. Osoba bez objawów może potrzebować informacji o korzyściach i ograniczeniach, a decyzje medyczne należą do właściwego personelu. W ćwiczeniu nie wskazujemy rzeczywistej choroby ani procedury. Przedmiotem jest wyłącznie udział w fikcyjnym spotkaniu edukacyjnym o tym, gdzie znaleźć oficjalne informacje.

Z punktu widzenia organizatora istotne jest odróżnienie trzech zdarzeń: uzyskania dostępnej informacji, podjęcia i zakomunikowania decyzji oraz faktycznego uczestnictwa. Osoba może otrzymać wiadomość technicznie, lecz nie mieć możliwości jej odczytania. Przykładowo plik wymagający połączenia z internetem może być nieprzydatny dla osoby korzystającej wyłącznie z telefonu bez transmisji danych. Wysłanie wiadomości nie potwierdza jej dostępności. Podobnie udział nie potwierdza, że osoba zrozumiała całą treść.

Brytyjski UK National Screening Committee opisuje znaczenie dostępnych, rzetelnych informacji umożliwiających zgodę lub odmowę [2]. Jest to przykład dobrych zasad komunikacji, nie przepis obowiązujący polskie placówki. W projekcie edukacyjnym uznajemy decyzję o odmowie również za wartościową informację, o ile została podjęta dobrowolnie i po otrzymaniu odpowiedniej informacji. Nie utożsamiamy odmowy z brakiem wiedzy, a ciszy z odmową. Te zasady stosujemy na kartach fikcyjnych, zamiast zbierać dane lub wysyłać przypomnienia. Raport Komisji Europejskiej i IARC [3] oddziela w monitorowaniu programów zaproszenia, badania, dalsze oceny i wyniki. Analogicznie w naszym modelu oddzielamy kolejne etapy, ale nazwy mierników są umowne i nie stanowią definicji oficjalnego wskaźnika przesiewowego.

Zbudujemy cztery wskaźniki:
- **Dostęp do informacji:** I/N. N to liczba osób w zdefiniowanej grupie docelowej w tym samym oknie obserwacji, I to osoby, u których potwierdzono możliwość zapoznania się z informacją. Nie zaliczamy do I samych wysłanych wiadomości.
- **Potwierdzona decyzja wśród osób z dostępem:** D/I. D obejmuje wyłącznie zakomunikowaną decyzję po otrzymaniu dostępnej informacji: udział w spotkaniu lub dobrowolna odmowa. W modelu decyzje pozytywne są potwierdzone udziałem, a odmowy osobnym wpisem. W realnej pracy zamiar udziału i udział to różne daty i zdarzenia.
- **Udział w grupie docelowej:** U/N. U jest liczbą osób uczestniczących, a nie liczebnością wiadomości czy wejść na stronę.
- **Udział wśród osób z dostępną informacją:** U/I. Ten wskaźnik odpowiada na pytanie o inną populację odniesienia niż U/N.

N, I, D i U tworzą w tej symulacji relację zawierania U ⊆ D ⊆ I ⊆ N. Kategoria D obejmuje U i odmowy R, więc D = U + R. To konstrukcja modelu, nie założenie o pełnej zgodności rzeczywistego rejestru. W praktyce trzeba także uwzględnić osoby, które zgodziły się na udział, ale nie przyszły; tu nie wprowadziliśmy tej dodatkowej kategorii, aby zachować jednoznaczne obliczenia. Różnicę N−I nazywamy brakiem potwierdzonego dostępu, I−D brakiem potwierdzonej decyzji pomimo potwierdzenia dostępu. Żadna z tych różnic nie oznacza z definicji odmowy. Gdy mianownik wynosi zero, dany wskaźnik jest nieobliczalny.

```mermaid
flowchart TD
 A["Grupa docelowa N"] --> B["Osoby z dostępną informacją I"]
 B --> C["Potwierdzone decyzje D"]
 C --> E["Uczestnicy U"]
 C --> F["Świadoma odmowa"]
 A --> G["Brak potwierdzenia dostępu"]
 B --> H["Decyzja nieustalona"]
 E --> J["Ocena procesu, nie efekt kliniczny"]
```

**Tekst alternatywny:** zacznij od całej grupy docelowej; odróżnij osoby z potwierdzonym dostępem od osób bez takiego potwierdzenia. Wśród tych z dostępem odróżnij potwierdzone decyzje i brak decyzji. Potwierdzone decyzje w tym modelu obejmują udział faktyczny i dobrowolną odmowę. Każdy etap ma inny mianownik; żaden sam nie jest wynikiem zdrowotnym. Strzałki pokazują podzbiory, a nie przyczynę zdarzeń.

## 📐 Przykład rozwiązany — dwie filie w fikcyjnym mieście

Filia P ma 80 osób w umownej grupie, 40 potwierdzonych dostępów, 24 uczestników i 8 odmów. Filia Q ma 120 osób, 108 potwierdzonych dostępów, 54 uczestników i 18 odmów. Wszystkie są sztucznymi liczebnościami agregatów bez identyfikatorów. Okno obserwacji i definicje są wspólne.

P: I/N = 40/80 = 50%; D = 24+8 = 32; D/I = 32/40 = 80%; U/N = 24/80 = 30%; U/I = 24/40 = 60%. Brak potwierdzonego dostępu: 40; decyzji wśród dostępów: 8. Q: I/N = 108/120 = 90%; D = 54+18 = 72; D/I = 72/108 ≈ 66,7%; U/N = 54/120 = 45%; U/I = 54/108 = 50%. Braki: 12 bez potwierdzenia dostępu i 36 bez potwierdzonej decyzji wśród dostępów.

P ma wyższy odsetek udziału wśród poinformowanych, lecz niższy udział w całej grupie. To nie sprzeczność: mierniki różnią się populacją odniesienia. Działanie organizacyjne warto rozważyć najpierw tam, gdzie widać utrudniony dostęp, nie wyłącznie tam, gdzie jest niższy odsetek udziału po informacji. Nie wiemy, dlaczego 40 osób w P nie ma potwierdzonego dostępu. Przyczyną może być zarówno kanał przekazu, jak i niekompletność rejestru. To hipotezy do weryfikacji, nie przypisanie winy.

Wynik łączny dla udziału wśród dostępów to (24+54)/(40+108) = 78/148 ≈ 52,7%. Prosta średnia 60% i 50% daje 55%, czyli inną wielkość, bo obie filie mają różne liczebności mianowników. Przy łącznym wskaźniku wykorzystujemy sumy odpowiednich liczników i mianowników, zachowując wyniki każdej filii, aby średnia nie ukryła różnic dostępu. Brak danych o zachorowaniach oznacza brak podstaw do twierdzenia, że filia Q lepiej zapobiega chorobom.

## 📝 Praca samodzielna — projekt Biblioteka R

W jednym fikcyjnym tygodniu dwie filie udostępniały identyczne informacje o źródłach profilaktyki. Oddzielny wpis mówi o wysłaniu wiadomości, lecz nie potwierdza ich odczytania. Obie filie mają zdefiniowaną grupę i wspólne kryterium potwierdzania dostępu. Praca nie obejmuje danych medycznych ani oceny osobistego ryzyka.

| Filia | N | Wysłano wiadomość | I | U | R |
|---|---:|---:|---:|---:|---:|
| M | 100 | 90 | 50 | 30 | 10 |
| W | 150 | 145 | 120 | 60 | 30 |

1. Oblicz D dla M oraz W, następnie cztery wskaźniki I/N, D/I, U/N i U/I. Podaj wyraźnie mianownik i jednostkę procentową. Ustal liczby N−I oraz I−D.
2. Oblicz łączne U/N oraz U/I dla obu filii. Sprawdź, czy średnia dwóch odsetków U/I jest równa wskaźnikowi łącznemu, i wyjaśnij dlaczego. Nie mieszaj wysłanych wiadomości z potwierdzonym dostępem.
3. Porównaj sytuację M i W. Która filia ma wyższy odsetek udziału wśród poinformowanych, która ma wyższy udział w grupie docelowej? Zaproponuj dwie hipotezy o możliwej różnicy dostępu, wyraźnie oznaczone jako hipotezy.
4. Kierownik wpisuje „60% udziału dowodzi skutecznego zapobiegania chorobom, a wszyscy pozostali zrezygnowali”. Napisz poprawioną informację w dwóch lub trzech zdaniach, uzasadnij, dlaczego taki wniosek jest nieuprawniony.
5. Opracuj dwa rozwiązania organizacyjne poszerzające dostęp do informacji (nie zwiększające przymusu). Uwzględnij tekstowy odpowiednik formy cyfrowej, możliwość rozmowy z właściwym specjalistą i dobrowolność odmowy. Wymyśl prosty miernik procesu i ochronę prywatności: nie zbieraj wyników badań i nie identyfikuj uczestników w tej pracy.
6. Zapisz zasady bezpieczeństwa: gdzie w rzeczywistości szuka się aktualnych informacji o polskich programach, kto sprawdza indywidualną kwalifikację, dlaczego w razie nowych niepokojących objawów edukacyjne spotkanie nie zastępuje odpowiedniej pomocy. W bezpośrednim zagrożeniu życia nie odkłada się wezwania pomocy na czas spotkania. Nie formułuj indywidualnych zaleceń.

Oddaj jedną tabelę obliczeń, krótki wniosek i proponowane poprawki organizacyjne. Pokaż sposób obliczenia, nie tylko wynik. Licz do jednego miejsca po przecinku tam, gdzie wartość nie jest całkowita. Wskaźniki odnoszą się wyłącznie do fikcyjnego tygodnia, nie do całej populacji ani rzeczywistego programu.

## 📚 Słownik i źródła

Słownik: mianownik — liczba jednostek, do których odnosi się licznik; potwierdzony dostęp — możliwość zapoznania się z informacją według umownego kryterium; odmowa — dobrowolnie zakomunikowana decyzja; brak danych — nieustalony stan, nie odpowiedź przecząca; wskaźnik procesu — miara zdarzenia organizacyjnego; wynik zdrowotny — miara stanu zdrowia lub jego zmiany, której w tym ćwiczeniu nie mierzono.

- [1] [WHO Europe, Screening programmes: a short guide](https://www.who.int/publications/i/item/9789289054782), 06.02.2020, ang., przewodnik o jakości, bilansie korzyści i szkód oraz monitorowaniu.
- [2] [UK NSC, informed choice principles](https://www.gov.uk/government/publications/uk-national-screening-committee-information-development-guidance/guidance-for-the-development-production-and-review-of-information-to-support-uk-population-screening-programmes), aktualizacja 10.12.2024, ang., zasady dostępności i szacunku dla decyzji.
- [3] [Komisja Europejska/IARC, Cancer Screening in the EU: raport, sekcja 2.7](https://health.ec.europa.eu/document/download/911ecf9b-0ae2-4879-93e6-b750420e9dc0_en#page=32), 2017, ang., przykład oddzielnego raportowania etapów, nie aktualny standard kwalifikacji.
- [4] [Pacjent.gov.pl, Profilaktyka – podaj dalej](https://pacjent.gov.pl/profilaktyka-podaj-dalej), pol., kampania informacyjna 2026; sprawdzanie oficjalnej oferty i kanałów. Kryteria konkretnego programu należy weryfikować w bieżącym źródle i u właściwego personelu, nie przepisywać z kampanii jako indywidualnych zaleceń.
- 🎬 [5] [UK National Screening Committee, Benefits and downsides of screening](https://www.youtube.com/watch?v=hGJdDw_rxNY), 17.06.2021, ang., instytucjonalny materiał o ważeniu korzyści i szkód, nie o maksymalizacji udziału za wszelką cenę. Alternatywa tekstowa: [NHS screening explained](https://www.gov.uk/guidance/nhs-screening-explained), aktualizacja 15.05.2026.
- 🎬 [6] [UK NSC, Effectiveness review of first 10 years of national NHS AAA Screening Programme](https://www.youtube.com/watch?v=wsEV3LsDiMk), 26.04.2025, ang., podsumowanie autorstwa Jonothana Earnshawa. Zapytaj, jakie typy danych należałoby mieć poza frekwencją, aby oceniać program; nie kopiuj kryteriów kwalifikacji ani nie interpretuj danych dla siebie.

Sprawdzono adresy i dostępne metadane 25.12.2026. Pełne odtworzenie i prawa do materiałów wideo niepotwierdzone; nie pobierano i nie kopiowano treści. Źródła z innych regionów pominięto, gdy w tej kwerendzie nie uzyskano odpowiedniego potwierdzenia. Quiz i praca służą edukacji, nie zastępują formalnych kwalifikacji.
