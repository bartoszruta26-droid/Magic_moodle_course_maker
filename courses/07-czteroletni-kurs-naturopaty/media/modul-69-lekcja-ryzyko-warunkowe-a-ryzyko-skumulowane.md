# Moduł 69. Ten sam odsetek w każdej rundzie, różny odsetek od początku

**Cel:** wyjaśnij na dwóch rundach, jak zdarzenie konkurujące może zmienić skumulowane ryzyko, nawet jeśli odsetek zdarzenia w każdej rundzie wśród nadal narażonych jest taki sam.

## Teoria

Ryzyko warunkowe w rundzie odnosi się do osób, które na jej początku wciąż mogą doświadczyć badanego zdarzenia. Skumulowane ryzyko do końca drugiej rundy odnosi się do całej grupy początkowej. W tym modelu nikt nie ginie z obserwacji: nieodwracalne przeniesienie do innego cyklu jest znane i uniemożliwia ukończenie bieżącego cyklu. To zdarzenie konkurujące. Nie liczymy go jako ukończenia, ale nie usuwamy tych osób z początkowego mianownika skumulowanego ryzyka.

## Rozwiązany przykład

W obu fikcyjnych grupach startuje po 100 osób. W pierwszej rundzie po 20 kończy cykl. Pomiędzy rundami w A nikt się nie przenosi, a w B 40 osób przenosi się do innego cyklu. Drugą rundę zaczyna więc 80 osób w A i 40 w B. W obu grupach kończy ją jedna piąta osób, które ją zaczęły: 16 w A i 8 w B.

Odsetek warunkowy ukończenia w drugiej rundzie jest taki sam (**20%**), ale od początku ukończyło **36/100** w A i **28/100** w B. W B mniej osób mogło jeszcze ukończyć bieżący cykl.

## Zadanie

W grupach C i D startuje po 50 osób. W każdej 10 osób kończy cykl w pierwszej rundzie. Następnie 10 osób z C i 20 z D przechodzi definitywnie do innego cyklu. W drugiej rundzie w obu grupach kończy cykl 20% osób, które jeszcze do tego cyklu należą. Oblicz liczbę osób na początku drugiej rundy, liczbę ukończeń w drugiej rundzie i skumulowany odsetek ukończeń. Wyjaśnij, czy różne odsetki skumulowane dowodzą różnicy w warunkowym odsetku ukończeń.

## Odpowiedź i uzasadnienie

- **C:** 30 osób na początku drugiej rundy, 6 ukończeń w tej rundzie, **16/50 = 32%** od początku.
- **D:** 20 osób na początku drugiej rundy, 4 ukończenia w tej rundzie, **14/50 = 28%** od początku.

W obu grupach (6/30 = 4/20 = 20%). Różnica skumulowana pochodzi tu z różnej liczby przeniesień, a nie z różnicy odsetków warunkowych. To przykład dydaktyczny, nie dowód przyczyny w rzeczywistym badaniu.

Źródło metodyczne: [Andersen i wsp., ryzyko i częstość przy zdarzeniach konkurujących](https://pmc.ncbi.nlm.nih.gov/articles/PMC3396320/). W przykładzie stosujemy proste odsetki w rundach, nie estymację ciągłego hazardu.
