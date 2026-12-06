# 8.10. Postępowanie w przypadkach opornych na leczenie

**Status:** szkic do niezależnego przeglądu klinicznego i pilotażu w Moodle. Ćwiczenie dotyczy jakości danych i dokumentowania niepewności. Nie uczy samodzielnej kwalifikacji do leczenia ani zmiany terapii.

## 1. Najpierw nazwij brak odpowiedzi, potem oceń jego znaczenie

„Wynik nie osiągnął celu” jest opisem obserwacji. „Leczenie jest nieskuteczne” to wniosek, dla którego potrzeba danych o rozpoznaniu, celu, faktycznym stosowaniu planu i wiarygodności pomiaru. Rozdziel plan zapisany w dokumentacji od tego, co można potwierdzić w danym okresie. W pytaniach o stosowanie leków stosuj język neutralny: czy wystąpiły trudności z dostępem, tolerancją lub organizacją? Brak potwierdzenia nie jest dowodem, że ktoś nie stosował się do zaleceń.

## 2. Przykład: pozorna oporność w nadciśnieniu

Wytyczne ESC [1] opisują konieczność wykluczenia pozornej oporności. Do oceny mogą być istotne warunki pomiaru, różnica między pomiarem w gabinecie i poza nim oraz rzeczywista realizacja uzgodnionego leczenia. W tym ćwiczeniu nie obliczamy progów, nie dobieramy leków i nie odtwarzamy protokołu badania. Ustalenie rzeczywistej oporności nie przesądza o przyczynie. Pierwotny hiperaldosteronizm jest jedną z możliwych przyczyn nadciśnienia [2], nie wynikiem wpisu „brak poprawy”.

```mermaid
flowchart TD
    A["Wynik odbiega od ustalonego celu"] --> B["Oddziel jakość pomiaru, dostęp i realizację planu"]
    B --> C{"Czy niezbędny kontekst jest dostępny?"}
    C -->|Nie| D["Zapisz braki bez przypisywania przyczyn"]
    C -->|Tak| E["Przekaż potwierdzone obserwacje do oceny klinicznej"]
```

**Tekstowy odpowiednik schematu:** opisz wynik względem celu, a następnie oddziel warunki pomiaru od informacji o leczeniu. Przy brakach zapisz, czego nie potwierdzono; nie zamieniaj listy braków w rozpoznanie. Ocenę znaczenia wyników prowadzi właściwy zespół.

## 3. Cztery fikcyjne zgłoszenia

| Karta | Dane w opisie | Następna czynność dokumentacyjna | Granica wniosku |
| --- | --- | --- | --- |
| PO1 | Wysoki odczyt gabinetowy; brak opisu pomiarów poza gabinetem. | Zachowaj miejsce i okoliczności pomiaru, oznacz brak danych porównawczych. | Nie można na tej podstawie wykluczyć efektu białego fartucha. |
| PO2 | Aktualna lista leków i informacja o przerwie w dostępie do jednego preparatu. | Oddziel przepisanie od dostępności i relacji o przyjmowaniu. | Przerwa w dostępie nie jest oceną motywacji ani dowodem biologicznej oporności. |
| PO3 | W notatce są dwie różne wersje ostatnio uzgodnionego planu. | Wskaż daty, autorów i różnicę między zapisami; oznacz plan jako nieustalony. | Nie zakładaj, że najnowsza kopia pliku dokumentuje faktyczną zmianę terapii. |
| PO4 | Zespół potwierdził trudności w osiągnięciu celu i wyjaśnił, że przyczyna nadal nieustalona. | Przygotuj krótką notatkę z potwierdzonymi pomiarami, celem i otwartym pytaniem. | Nie wpisuj rozpoznania przyczyny endokrynologicznej jako potwierdzonego. |

Uzupełnij [kartę pozornej oporności (CSV)](materialy/8_10_karta_pozornej_opornosci.csv) lub sporządź równoważny zapis: „obserwacja / wiarygodność / faktyczna dostępność i stosowanie / czego nie ustalono”. Przy PO2 sformułuj neutralne pytanie o dostęp zamiast przypisywać zaniedbanie. Prowadzący może użyć [trzech pytań GIFT](question-bank/8_10.gift); ten plik zawiera klucz, nie jest quizem uczestnika.

## 4. Źródła i granice zastosowania

1. McEvoy JW, McCarthy CP, Bruno RM, et al. 2024 ESC Guidelines for the management of elevated blood pressure and hypertension. Eur Heart J. 2024;45(38):3912–4018. [Część o nadciśnieniu opornym i pozornej oporności](https://academic.oup.com/eurheartj/article/45/38/3912/7741010). Wydanie EN, kontekst europejski; odczyt 6 XII 2026.
2. Endocrine Society. [Primary Aldosteronism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/primary-aldosteronism-2). 14 VII 2025. Wydanie EN, odczyt 6 XII 2026. Przywołano wyłącznie jako źródło przykładu możliwej przyczyny; ćwiczenie nie ustala wskazań do badań hormonalnych.

**Do uzupełnienia:** kolejne przykłady endokrynologiczne, granice konsultacji i niezależna recenzja kliniczna. Nie testowano importu Moodle.
