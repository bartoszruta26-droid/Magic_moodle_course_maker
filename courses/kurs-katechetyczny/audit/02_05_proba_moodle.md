# Lekcja 2.5: plan i stan próby Moodle

**Stan:** sprawdzenie plików i próba eksportu lokalnego, nie import na działającej instancji. Używać wyłącznie w uprawnionym środowisku testowym, w pustej kategorii, bez danych uczestników i bez publikacji. [Lekcja](../02_05_katechizm_kosciola_katolickiego_i_jego_cztery_czesci.md) · [GIFT](../question-bank/02_05.gift) · [fragment HTML](../assets/02_05_fragment_do_moodle.html) · [autorski SVG](../assets/02_05_jedno_zrodlo_cztery_tory.svg).

## Wynik lokalny

- Polecenie `python -m magic_moodle bank-validate courses/kurs-katechetyczny/question-bank` obejmuje własny bank katechezy. Wynik przy tej próbie: 108 pytań. Nie jest to wynik importu Moodle.
- Polecenie `python -m magic_moodle gift-to-xml courses/kurs-katechetyczny/question-bank/02_05.gift /tmp/katecheza-02_05.xml` wygenerowało 14 pytań. Każde ma trzy odpowiedzi, dokładnie jedną z punktacją 100% oraz komentarz każdej opcji. W dwóch wskazanych pytaniach poprawiono tylko komentarze; treść odpowiedzi i punktacja pozostały bez zmian. XML to pomoc testowa, a źródłem pytań pozostaje GIFT.
- Fragment HTML korzysta z nagłówków, podpisanej tabeli i tekstowego odpowiednika sekwencji. Nie uruchamia skryptów i nie ładuje filmów ani zewnętrznych grafik automatycznie. Jeśli używasz grafiki autorskiej, wgraj ją w edytorze jako zasób z opisem albo użyj PNG, gdy lokalna polityka nie pozwala na SVG; nie uzależniaj ćwiczenia od grafiki.
- Zielone zadania GitHub nie zastępują własnego testu banku, podglądu prawdziwego kursu ani recenzji treści.

## Kryteria próby na osobnej instancji

1. **Środowisko i dostęp:** zanotuj wersję Moodle, edytor, kontekst pustej kategorii i SHA, z którego pobrano oba pliki. Ustaw próbę wyłącznie dla uprawnionych osób. Jeżeli nie ma instancji testowej albo zgody, nie importuj do kursu produkcyjnego.
2. **Import banku:** w pustej kategorii wybierz format GIFT, plik w UTF-8 i przerwanie przy błędzie tam, gdzie jest dostępne. Zaimportuj wyłącznie plik 2.5. Wynik oczekiwany: dokładnie 14 pytań przy pierwszym imporcie do pustej kategorii. Jeśli import jest częściowy, zapisz liczbę i treść błędu; nie powtarzaj na tej samej kategorii bez ustalenia stanu.
3. **Próba 06 i 13:** w podglądzie po jednej poprawnej i jednej mylącej odpowiedzi na pytanie. Dla `KAT_02_05_06` sprawdź, czy komentarze odróżniają działanie Chrystusa od dyspozycji przyjmującego. Dla `KAT_02_05_13` sprawdź, czy odróżniają odsyłacz biblijny od podstawy uprawnienia. Oczekuj punktacji 100% dla jednej opcji, 0% dla pozostałych i zachowania polskich znaków. Widoczność komentarzy zależy od konfiguracji podglądu i quizu.
4. **Podgląd strony:** otwórz fragment HTML i wklej do edytora HTML testowej strony. W zwykłym widoku sprawdź, czy pozostał podpis tabeli, układ nagłówków i czy na wąskim ekranie można dotrzeć do wszystkich komórek. Użyj [grafiki z czterema torami](../assets/02_05_jedno_zrodlo_cztery_tory.svg) z podpisem, jeśli edytor zezwala; zapisz, czy zadziałała. Na próbę w osobnym polu sprawdź jeden oryginalny diagram Mermaid, jeśli instancja ma udostępniony renderer. Brak renderera nie jest zaliczeniem; zachowaj tekstowy odpowiednik. Wykonaj zadanie także przy wyłączonych filmach.
5. **Raport:** zapisz wersję, SHA, liczbę importowanych pytań, punktację i komentarz w próbach 06/13, weryfikację semantyki tabeli i odczytu bez mediów, status SVG/Mermaid oraz ograniczenia. Nie deklaruj zgodności całej lekcji na podstawie jednego fragmentu.

Dokumentacja wersji odniesienia: [Import questions, MoodleDocs 5.2](https://docs.moodle.org/502/en/Import_questions) i [GIFT format / UTF‑8](https://docs.moodle.org/502/en/GIFT). Porównaj ją z dokumentacją faktycznie wybranej wersji.
