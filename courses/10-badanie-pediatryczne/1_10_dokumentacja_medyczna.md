# 1.10. Dokumentacja medyczna

[Spis treści](course.md) · [H5P: cztery pola dokumentacji](h5p/01_10_cztery_pola_dokumentacji.h5p) · [Rejestr multimediów](media/01_10_rejestr.md)

> Projekt do niezależnego przeglądu pediatrycznego, prawnego i dydaktycznego. Wszystkie karty są fikcyjne. Nie używamy dokumentacji dzieci, nie przeprowadzamy wywiadów, badań i rozstrzygnięć dotyczących zgody. Cel 2500–3500 słów.

## 1.10.1. Podstawy teoretyczne i odrębności wieku rozwojowego

Dokumentacja medyczna służy ciągłości opieki, utrwaleniu ustaleń klinicznych oraz przekazywaniu uprawnionym odbiorcom informacji w odpowiednim zakresie. Dziecko może komunikować dolegliwość i potrzebę w inny sposób niż dorosły. Niekiedy opiekun przedstawia własną obserwację, a dziecko własną relację. Oba źródła należy rozróżniać; różnica nie przesądza o przyczynie ani wiarygodności konkretnej osoby. Przy analizie dokumentu uwzględniamy wiek oraz kontekst rozwojowy, formę komunikacji, czas i zakres obserwacji.

Rzecznik Praw Pacjenta [1] opisuje zasady udzielania informacji małoletnim, w tym dostosowanie jej do możliwości rozumienia dziecka. W przypadku pacjenta od ukończenia 16 lat istnieją określone prawa do informacji i udziału w decyzjach wraz z przedstawicielem ustawowym [2]. Nie utożsamiamy otrzymania informacji, zgody na czynność oraz prawa dostępu do dokumentacji. Odrębnie należy ustalić właściwe podstawy, kompetencje oraz obowiązujące przepisy w konkretnej sytuacji. Nie przygotowujemy formularzy zastępujących procedury placówki.

## 1.10.2. Procedura praktyczna, bezpieczeństwo i interpretacja

W pracowni używamy jedynie kodów K–01, K–02, bez danych osobowych. W rzeczywistej opiece weryfikacja tożsamości i uprawnień jest obowiązkiem właściwego personelu. W ćwiczeniu najpierw sprawdź, czy każda informacja ma oznaczone źródło i czas. Jeżeli w dokumencie nie zapisano obserwacji, nie przepisuj jej jako „prawidłowej”. Nie utożsamiaj relacji o objawie z jego klinicznym potwierdzeniem. W razie pomyłki zachowaj ślad korekty zgodnie z właściwą procedurą. W modelu nie usuwamy informacji źródłowej.

| Pole | Modelowy zapis | Granica wnioskowania |
|---|---|---|
| Źródło | Dziecko zgłasza trudność podczas rozmowy | Nie stanowi rozpoznania |
| Czas | Dolegliwość zauważona rano | Nie potwierdza momentu początku |
| Zakres | Pole nieocenione w danym dokumencie | Nie oznacza braku objawu |
| Odbiorca | Uprawnienie do weryfikacji | Nie jest potwierdzonym dostępem |

~~~mermaid
flowchart TD
 A[Źródło i czas] --> B[Relacja oraz obserwacja]
 B --> C[Zakres i niewiadome]
 C --> D[Właściwy odbiorca i status]
~~~

Opis alternatywny: zapis rozdziela źródło i czas, treść, zakres i niewiadome oraz właściwych odbiorców. Nie jest to algorytm diagnostyczny. Przy faktycznym nagłym zagrożeniu zdrowia lub życia pomoc 112/999 jest ważniejsza niż kompletność zapisu.

## 1.10.3. Przypadek kliniczny, dokumentacja i samoocena

### Stacja A. Sześć decyzji dokumentacyjnych

| Karta | Fikcyjna sytuacja | Rozwiązanie |
|---|---|---|
| PD1 | Opiekun zgłasza dolegliwość, dziecko opisuje ją inaczej. | Zachowaj obie relacje, źródło i niepewność. |
| PD2 | Nie podano daty obserwacji. | Nie zastępuj jej datą sporządzenia notatki. |
| PD3 | Brak wyniku oceny wpisano jako prawidłowy. | Zapisz brak i, jeśli znana, przyczynę. |
| PD4 | Osoba towarzysząca chce dokumentację, nie ustalono uprawnienia. | Skieruj do właściwej weryfikacji, nie wydawaj dokumentu. |
| PD5 | Poprawiono wcześniejszą datę bez śladu zmiany. | Zachowaj historię korekty zgodnie z właściwą procedurą. |
| PD6 | Model opisuje nagłe ciężkie pogorszenie stanu. | W realnym zagrożeniu niezwłoczna pomoc; nie czekaj na uzupełnienie karty. |

### Stacja B. Mianowniki i status danych

W 16 modelowych kartach 12 zawiera czas, 10 źródło, osiem oba. Oba: 50%; tylko czas: 4; tylko źródło: 2; brak obu: 2. To kontrola dokumentacji, nie jakość zdrowia dziecka. Przygotuj dwie poprawione karty, wskazując źródło, czas, zakres oraz właściwą rolę do wyjaśnienia. Za każde poprawne pole po dwa punkty. Błąd bezpieczeństwa wymaga poprawy niezależnie od punktacji.

[Plansza H5P](h5p/01_10_cztery_pola_dokumentacji.h5p) zawiera klikalną infografikę, cztery wybierane etapy, animację GIF oraz trzy decyzje z indywidualnymi objaśnieniami. Alternatywa: karty PD1–PD6. Do pilotażu i recenzji, bez wykonywania czynności klinicznych.

## Źródła

1. Rzecznik Praw Pacjenta. [Prawo pacjenta do informacji](https://www.gov.pl/web/rpp/prawo-pacjenta-do-informacji--fundament-swiadomego-leczenia), PL.
2. Rzecznik Praw Pacjenta. [Prawo do wyrażenia zgody – pacjent małoletni](https://www.gov.pl/web/rpp/prawo-do-wyrazenia-zgody-pacjent-maloletni2), PL.
3. Rzecznik Praw Pacjenta. [Pytania i odpowiedzi, dostęp do dokumentacji](https://www.gov.pl/web/rpp/najczesciej-zadawane-pytania-i-odpowiedzi), PL. Odsyłacze do informacji instytucjonalnych, odczyt 29.12.2026. Recenzja i Moodle otwarte.
