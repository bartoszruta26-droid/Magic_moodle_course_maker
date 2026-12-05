# 4.3. Próba rozkurczowa

**Status:** szkic do niezależnego przeglądu klinicznego i pilotażu w Moodle. Lekcja uczy czytania wyniku u dorosłych. Nie jest instrukcją samodzielnego przeprowadzenia próby, kwalifikowania do badania, wyboru leku ani odstawiania terapii.

## 1. Przeczytaj dwa zestawy pomiarów

Po lekcji uczestnik potrafi przypisać wynik do zestawu przed albo po leku, rozpoznać, którego parametru dotyczy zmiana, i odczytać mianownik użyty w wyniku procentowym. Zanim obliczysz różnicę, sprawdź akceptowalność i jakość FEV₁ oraz FVC w każdym zestawie. Gdy któregoś pomiaru brakuje albo dokument nie rozróżnia serii, nazwij brak i zapytaj pracownię. Nie dopisuj zera ani nie podstawiaj wartości sprzed leku w miejsce wyniku po leku [1].

## 2. Dwa kryteria odpowiadają na różne pytania

| Źródło i kontekst | Jak odczytać wynik u dorosłych? | Granica wniosku |
|---|---|---|
| ERS/ATS, standard techniczny interpretacji badań czynnościowych [2] | Zmianę FEV₁ lub FVC dzieli się przez odpowiednią wartość należną danego parametru i mnoży przez 100. Istotna odpowiedź to zmiana **większa niż** 10% wartości należnej. | To sposób opisu odpowiedzi w badaniu czynnościowym, nie samodzielne rozpoznanie astmy. |
| GINA 2026, tabela rozpoznawania astmy [3] | Wśród kryteriów zmienności przepływu u dorosłych GINA ujmuje wzrost FEV₁ lub FVC o **co najmniej** 12% względem wartości sprzed leku **i** co najmniej 200 ml. | Jest to element szerszej oceny. Nie zastępuje odpowiedniego wywiadu i nie zmienia definicji technicznej ERS/ATS. |

**Przykład fikcyjny:** FEV₁ przed lekiem 2,00 l, po leku 2,25 l, wartość należna 3,00 l. Zmiana wynosi 0,25 l (250 ml). W odniesieniu do wyniku sprzed leku jest to 12,5%, a w odniesieniu do wartości należnej około 8,3%. Przykładowy wynik FEV₁ spełnia wymienione kryterium GINA dla dorosłych, ale nie przekracza progu technicznego ERS/ATS dla tego parametru. Bez wyniku FVC nie orzekamy, czy FVC spełnia którykolwiek próg; bez kontekstu klinicznego nie stawiamy rozpoznania. Nie rozstrzygaj wartości granicznej na podstawie przedwcześnie zaokrąglonego wydruku.

```mermaid
flowchart TD
    A["Ustal parametr i jakość obu zestawów"] --> B{"Czy wyniki da się porównać?"}
    B -->|Nie| C["Zapisz ograniczenie i zapytaj pracownię"]
    B -->|Tak| D["Oblicz zmianę i określ użyty mianownik"]
    D --> E["Nazwij kryterium i granicę wniosku"]
```

**Wersja tekstowa:** ustal parametr i jakość przed oraz po leku. Jeśli pomiary nie są porównywalne, zapisz powód. Jeśli są porównywalne, oblicz zmianę, określ jej mianownik, a potem podaj zastosowane kryterium bez nadawania etykiety choroby.

## 3. Warsztat: liczba, kryterium, wniosek

W [karcie dwóch kryteriów](materialy/4_3_karta_dwoch_kryteriow.csv) wyjaśnij różnicę między odsetkiem wyniku wyjściowego a odsetkiem wartości należnej. PR2 ma celowo wynik równy 10% wartości należnej; PR4 nie dostarcza wyniku pozwalającego na obliczenie. To dane fikcyjne. Przy rzeczywistym raporcie szczegóły procedury i decyzje ustala uprawniony zespół zgodnie z lokalnymi zasadami.

[Bank GIFT dla prowadzącego](question-bank/4_3.gift).

## 4. Jakość serii przed i po leku: czego różnica liczb nie pokaże?

Standard ATS/ERS [1] opisuje oddzielne raportowanie zestawów przed i po leku. Stopień jakości FEV₁ nie przenosi się automatycznie na FVC, a ocena przed lekiem nie mówi o jakości serii po leku. To ważne szczególnie dla FVC: zapis końca wydechu i ocena kolejnych manewrów mają znaczenie dla akceptowalności tego parametru. Sam brak plateau nie jest samodzielnym dowodem, że każdy manewr należy odrzucić; stosuje się pełne kryteria standardu i komentarz pracowni. W ćwiczeniu nie rekonstruujemy ich z samych dwóch wydrukowanych liczb.

| Scena fikcyjna | Co jest dostępne? | Wniosek w granicach opisu |
| --- | --- | --- |
| JR1. FEV₁ ma porównywalną jakość w obu seriach; FVC po leku oceniono jako nieużyteczne. | Porównanie FEV₁, nie FVC. | Nie przenoś dostępności jednego parametru na drugi ani nie uzupełniaj FVC zerem. |
| JR2. Zestaw po leku zaznaczono jako akceptowalny; FVC sprzed leku jest nieużyteczne. | Duża arytmetyczna różnica z nieodpowiedniego punktu odniesienia. | Nie oznaczaj odpowiedzi na podstawie tej różnicy. Zapisz stronę i powód ograniczenia. |
| JR3. Obie liczby są obecne, ale raport nie rozróżnia serii. | Dane bez potwierdzonego przypisania. | Poproś pracownię o identyfikację zestawów. Wyższej liczby nie przypisuj automatycznie do serii po leku. |
| JR4. Raport nie podaje, w jakich warunkach wykonano przygotowanie. | Sam zapis pomiarów, bez pełnego kontekstu przygotowania. | Zanotuj brak i jego zakres. Nie dopisuj, że lek odstawiono, ani nie zalecaj tego samodzielnie. |

W [karcie jakości serii (CSV)](materialy/4_3_karta_jakosci_serii.csv) opisz: parametr, informację z serii przed, informację z serii po i granicę porównania. Bez pobierania pliku użyj tych czterech pól w notatce. Porównaj JR1 i JR2: w obu brakuje porównywalnego FVC, ale niewystarczający pomiar dotyczy innej serii. Określenie „nie można porównać na podstawie raportu” nie jest równoznaczne z „brak odpowiedzi rozkurczowej”. Procedury, dobór leków i decyzje należą do właściwego zespołu.

## Bibliografia

1. Graham BL, Steenbruggen I, Miller MR, et al. Standardization of Spirometry 2019 Update. Am J Respir Crit Care Med. 2019;200(8):e70–e88. [doi:10.1164/rccm.201908-1590ST](https://doi.org/10.1164/rccm.201908-1590ST).
2. Stanojevic S, Kaminsky DA, Miller MR, et al. ERS/ATS technical standard on interpretive strategies for routine lung function tests. Eur Respir J. 2022;60(1):2101499. [doi:10.1183/13993003.01499-2021](https://doi.org/10.1183/13993003.01499-2021).
3. Global Initiative for Asthma. Summary Guide for Asthma Management and Prevention. 2026. [Tabela 1, kryteria wstępnej diagnostyki](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=8); sprawdzono 5 gru 2026.

**Do uzupełnienia:** interpretacja przypadków granicznych z komentarzem pracowni i niezależna recenzja. Nie przeprowadzono importu Moodle.
