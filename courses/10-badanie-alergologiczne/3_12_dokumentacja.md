# 3.12. Dokumentacja badania przedmiotowego w alergologii

## Cele i organizacja
Po zajęciach uczestnik sporządza odtwarzalny zapis badania, rozróżnia obserwację od interpretacji, aktualizuje rejestr nadwrażliwości i przekazuje informację o zagrożeniu. Proponowany czas: 90 minut (30 teorii, 40 ćwiczeń, 20 oceny). Materiał dla personelu medycznego, stosowany w granicach kompetencji i procedur placówki.

## 1. Funkcje dokumentacji
Dokumentacja służy ciągłości opieki, bezpieczeństwu farmakoterapii, ocenie dynamiki choroby i komunikacji między specjalistami. Zapis powinien umożliwić innemu klinicyście odtworzenie warunków pomiaru i uzasadnienia decyzji. Oddziel dane zgłaszane przez pacjenta od własnych obserwacji i wyników badań. Brak danych nie jest wynikiem ujemnym. Zapis „nie badano” wymaga uzasadnienia, gdy element jest istotny. Wpisy opatruj datą, godziną i identyfikatorem autora; korekty zachowują ślad audytowy.

## 2. Minimalny zestaw danych
| Pole | Sposób zapisu |
|---|---|
| Kontekst | powód wizyty, źródło wywiadu, czas od ekspozycji, leczenie przed badaniem |
| Stan ogólny | świadomość, kontakt, pozycja, wysiłek oddechowy |
| Parametry | HR /min, RR /min, BP mmHg, SpO2 %, temperatura °C; czas, pozycja, tlenoterapia |
| Skóra | morfologia, lokalizacja, rozległość, świąd, bolesność, czas utrzymywania pojedynczego wykwitu |
| Śluzówki | obrzęk, nadżerki, wydzielina, głos, drożność |
| Oddech | symetria, świsty, stridor, wciąganie międzyżebrzy, osłuchiwanie |
| Krążenie | tętno, perfuzja, czas powrotu kapilarnego, objawy hipoperfuzji |
| Brzuch | bolesność, obrona, wymioty, nawodnienie |
| Węzły | lokalizacja, wymiar, ruchomość, konsystencja, bolesność |
| Wnioski | rozpoznanie robocze, różnicowanie, stopień pewności, plan i termin kontroli |

Nie kopiuj automatycznie prawidłowych wyników z poprzedniej wizyty. Przy pomiarze ciśnienia dobierz mankiet; przy pulsoksymetrii oceń jakość sygnału i perfuzję. W pediatrii interpretuj parametry względem wieku. Nie opóźniaj leczenia stanu nagłego dla kompletności formularza.

## 3. Rejestr nadwrażliwości
Zapisuj konkretną substancję czynną lub pokarm, preparat i drogę podania, dawkę jeśli znana, odstęp od ekspozycji, fenotyp reakcji, ciężkość, interwencje, wynik i późniejszą tolerancję. Rozróżnij status: podejrzenie, potwierdzenie, wykluczenie, nieustalony. Dodatni SPT lub sIgE oznacza uczulenie, nie samodzielny dowód klinicznej alergii. Nudności po leku mogą być nietolerancją, a nie reakcją immunologiczną. Nie usuwaj etykiety ciężkiej reakcji bez właściwej oceny; po wykluczeniu alergii przez uprawniony zespół aktualizuj wszystkie powiązane rejestry, zachowując historię i przekazując informację pacjentowi.

Przykład: „Amoksycylina, doustnie, dawka nieznana; pokrzywka po 40 min, bez zgłoszonej duszności; 2024, relacja pacjenta, brak dokumentacji źródłowej; podejrzenie nadwrażliwości natychmiastowej; skierowanie do alergologa”. Nie wpisuj „alergia na wszystkie antybiotyki”.

## 4. SOAP i SBAR
SOAP: S – objawy i relacja pacjenta; O – obiektywne pomiary i badanie; A – ocena i różnicowanie; P – plan, edukacja, kontrola. SBAR: sytuacja, tło, ocena, rekomendacja. W przekazaniu pilnym podaj aktualne zagrożenie, trend parametrów, wykonane interwencje z godzinami i odpowiedź na leczenie. Odbiorca powinien potwierdzić kluczowe informacje.

## 5. Dokumentowanie anafilaksji
W razie podejrzenia anafilaksji priorytetem jest natychmiastowa pomoc, adrenalina domięśniowa zgodnie z protokołem i wezwanie zespołu ratunkowego. Brak zmian skórnych nie wyklucza anafilaksji. Zapisuj chronologię ekspozycji, początku objawów, ABCDE, wezwania pomocy, każdej dawki leku (mg, stężenie, droga, miejsce, czas), płynów, tlenu i odpowiedzi. Dokumentuj ponowne oceny oraz przekazanie do dalszej obserwacji. Pobranie tryptazy nie może opóźniać leczenia; odnotuj czas pobrania względem początku reakcji oraz plan oznaczenia wartości podstawowej. Przy wypisie przez właściwy zespół: plan postępowania, edukacja, wskazania do autowstrzykiwacza, skierowanie i zalecenia dotyczące podejrzanej ekspozycji.

## 6. Skale i fotografie
Dobieraj narzędzie do choroby: ACT/ACQ w astmie, EASI lub SCORAD w AZS, UAS7 i UCT w pokrzywce. Zapisuj nazwę, wersję, okres oceny, wynik i brakujące odpowiedzi; nie mieszaj skal ani nie zastępuj nimi badania. Zdjęcia wykonuj w porównywalnym oświetleniu, z odniesieniem wielkości i oznaczeniem lokalizacji, bez zbędnych identyfikatorów. Ustal podstawę prawną i zasady zgody adekwatne do celu; wykorzystanie dydaktyczne wymaga odrębnej oceny. Nie przesyłaj danych pacjentów do publicznego repozytorium ani prywatnych komunikatorów.

## 7. Jakość i bezpieczeństwo
Kontroluj dostęp według roli, integralność, kopie zapasowe i historię zmian. W Polsce stosuj aktualne przepisy o dokumentacji medycznej i ochronie danych oraz procedury podmiotu; niniejszy rozdział nie stanowi wykładni prawa. Standardy jakości ośrodków EAACI z 2026 r. obejmują zarządzanie procedurami, mierniki jakości, edukację i świadomą zgodę. Są standardami organizacyjnymi, nie zastępują wytycznych leczenia. Przykładowe lokalne mierniki: odsetek wpisów z określonym statusem nadwrażliwości, kompletność chronologii interwencji i odsetek przekazań z aktualną listą leków. Audytuj próbkę dokumentacji bez ujawniania danych.

## 8. Algorytm
```mermaid
flowchart TD
 A[Ocena pacjenta] --> B{Stan nagly}
 B -->|Tak| C[Leczenie i zapis chronologii]
 B -->|Nie| D[Wywiad i badanie]
 C --> E[Przekazanie SBAR]
 D --> F[SOAP i status nadwrazliwosci]
 E --> G[Plan i kontrola]
 F --> G
 G --> H[Autoryzacja wpisu]
```

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 180" role="img" aria-labelledby="t d">
<title id="t">Cztery części zapisu SOAP</title><desc id="d">Od relacji pacjenta przez obserwacje i ocenę do planu.</desc>
<g fill="#e8f0f8" stroke="#25486a"><rect x="10" y="35" width="145" height="100" rx="8"/><rect x="168" y="35" width="145" height="100" rx="8"/><rect x="326" y="35" width="145" height="100" rx="8"/><rect x="484" y="35" width="145" height="100" rx="8"/></g>
<g font-family="sans-serif" font-size="16" text-anchor="middle" fill="#152b40"><text x="82" y="75">S: Wywiad</text><text x="240" y="75">O: Badanie</text><text x="398" y="75">A: Ocena</text><text x="556" y="75">P: Plan</text></g>
</svg>
```

## 9. Przypadki kliniczne (fikcyjne)
**A. Etykieta antybiotykowa.** Pacjent zgłasza biegunkę po amoksycylinie bez innych objawów. Zadanie: zapisz fenotyp i niepewność, ustal czas i inne przyczyny. Rozwiązanie: nie utożsamiaj izolowanego działania niepożądanego z potwierdzoną alergią; zleć ocenę adekwatną do ryzyka.
**B. Reakcja po pokarmie.** Po spożyciu orzechów występują chrypka i duszność bez pokrzywki. Rozwiązanie: podejrzenie anafilaksji, natychmiastowe postępowanie ratunkowe; zapis chronologiczny i przekazanie. Nie czekaj na wynik IgE.
**C. Uczulenie bez objawów.** Dodatnie sIgE na mleko u osoby regularnie tolerującej mleko. Rozwiązanie: odnotuj tolerancję, wynik z jednostką i metodą; nie rozpoznawaj alergii wyłącznie na podstawie testu ani nie zalecaj automatycznej eliminacji.
**D. Zmiany skórne.** Pacjent opisuje pokrzywkę, ale pojedyncze zmiany utrzymują się ponad dobę, bolą i pozostawiają przebarwienia. Rozwiązanie: zapisz cechy i rozważ alternatywne rozpoznania, w tym zapalenie naczyń; skieruj do odpowiedniej diagnostyki.

## 10. OSCE – 10 minut
Stanowisko: fikcyjna karta pacjenta po reakcji polekowej, zestaw parametrów z godzinami, formularz SOAP. Polecenie: przygotuj wpis i ustne przekazanie SBAR. Egzaminator ocenia po 0–2 pkt: identyfikację kontekstu; chronologię; konkretność ekspozycji; fenotyp; parametry z jednostkami; rozdzielenie relacji i obserwacji; status nadwrażliwości; rozpoznanie zagrożenia; plan i kontrolę; komunikację oraz ochronę danych. 0 – brak/błąd, 1 – częściowo, 2 – poprawnie. Proponowany próg 14/20 bez błędu krytycznego (do walidacji). Błędy krytyczne: opóźnienie pomocy przy anafilaksji, nieuzasadnione usunięcie etykiety ciężkiej reakcji, ujawnienie identyfikowalnych danych w publicznym materiale. Informacja zwrotna: wskaż jedno poprawne działanie, jeden błąd i sposób korekty.

## 11. H5P – specyfikacja, nie pakiet
Typ Question Set / MultiChoice. Każde pytanie ma jedną prawidłową odpowiedź, tekstową informację zwrotną i brak zależności od koloru.
1. Dodatnie sIgE przy regularnej tolerancji: A potwierdzona alergia; B uczulenie wymagające korelacji (poprawna); C obowiązkowa eliminacja. Wyjaśnienie: wynik laboratoryjny nie zastępuje obrazu klinicznego.
2. Brak pomiaru SpO2: A wpisać 98%; B wpisać nie zmierzono i powód (poprawna); C skopiować poprzedni wynik. Wyjaśnienie: nie wolno fabrykować danych.
3. Podejrzenie anafilaksji: A najpierw formularz; B natychmiastowa pomoc i równoległy zapis (poprawna); C oczekiwanie na tryptazę. Wyjaśnienie: leczenie ma pierwszeństwo.
4. Wykluczenie alergii przez specjalistę: A zachować nieaktualny alert bez komentarza; B zaktualizować status z zachowaniem historii (poprawna); C usunąć całą historię. Wyjaśnienie: aktualność i audytowalność.
Test akceptacyjny przyszłego pakietu: import Moodle, sprawdzenie bibliotek, punktacji, klawiatury, czytnika ekranu i informacji zwrotnej. Nie utworzono archiwum .h5p.

## 12. Źródła i materiały
Sprawdzone 31.12.2026:
- EAACI, standardy ośrodków alergii polekowej, 2026 (EN, PDF): https://eaaci.org/wp-content/uploads/2026/12/Drug_Allergy_Standards-1.pdf
- EAACI, standardy ośrodków alergii pokarmowej, 2025 (EN, PDF): https://eaaci.org/wp-content/uploads/2025/07/Standards-for-Food-allergy-18-07-2025_edited.pdf
- AAAAI, Allergy Electronic Health Record Documentation, 2022 (EN): https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/Guyer-et-al-JAIP.pdf
- EAACI, diagnostyka alergii pokarmowej IgE-zależnej, 2023: https://eaaci.org/guidelines-position-papers/eaaci-guidelines-on-the-diagnosis-of-ige-mediated-food-allergy/
- EAACI, ilustrowane ścieżki kliniczne, 2022 (EN): https://eaaci.org/guidelines-position-papers/allergic-and-hypersensitivity-conditions-in-non-specialist-care-flow-diagrams-to-support-clinical-practice/

Materiały własne PL: powyższy diagram i karta SOAP. Słownik PL/EN: uczulenie – sensitization; nadwrażliwość – hypersensitivity; działanie niepożądane – adverse reaction; przekazanie – handover. Filmy wielojęzyczne wymagają odrębnej weryfikacji. Niezależna recenzja kliniczna i test renderowania w Moodle pozostają wymagane.
