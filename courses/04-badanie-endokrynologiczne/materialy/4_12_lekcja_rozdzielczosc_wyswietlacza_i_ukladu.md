# 4.12. Drobniejszy odczyt na ekranie a zdolność odróżniania zmian

## Cel
Po tej lekcji odróżnisz najmniejszy krok wyświetlacza od zdolności całego układu do zauważenia zmiany wielkości mierzonej.

## Teoria
Krok wyświetlacza mówi, jak małą różnicę między **pokazanymi liczbami** można odczytać. Rozdzielczość całego układu dotyczy czego innego: jak mała zmiana **na wejściu** powoduje dostrzegalną zmianę wskazania. Mogą ją ograniczać np. wahania wskazań przy niezmienionym wejściu. Dodatkowa cyfra nie usuwa tych wahań. Sam fakt, że liczba na ekranie zmieniła się o jeden krok, nie rozstrzyga, czy zmieniło się wejście.

## Przykład rozwiązany
W fikcyjnym symulatorze można wyświetlić każdą kolejną dziesiątą jednostki. Przy niezmienionym wejściu 20,0 ekran pokazał kolejno 19,8; 20,0; 20,2. Przy wejściu zwiększonym do 20,1 pokazał 19,9; 20,0; 20,3. Odczyty 20,0 i 20,1 można rozróżnić na ekranie: dzieli je jeden krok, 0,1. Jednak wartość 20,0 pojawiła się przy obu ustawieniach wejścia. Z samego pojedynczego odczytu 20,0 nie da się ustalić ustawienia. Te krótkie serie nie wyznaczają też rozdzielczości całego układu.

## Zadanie
Drugi symulator wyświetla liczby co 0,01 jednostki. Przy wejściu 8,00 zanotowano 7,98; 8,01; 8,03. Przy wejściu 8,02 zanotowano 8,00; 8,01; 8,05. Ile kroków wyświetlacza odpowiada liczbowo zmianie wejścia? Czy z pojedynczego wskazania 8,01 można z pewnością wybrać jedno z tych ustawień? Wskaż konkretny dowód z zapisu.

## Odpowiedź i uzasadnienie
Różnica na wejściu to 0,02 jednostki, czyli liczbowo dwa kroki wyświetlacza po 0,01. Nie oznacza to, że ekran musi przesunąć się o dwa kroki. Wskazanie 8,01 występuje w obu seriach, więc ten odczyt nie rozróżnia ich ustawień. To ćwiczenie o interpretacji fikcyjnego zapisu, nie o ocenie wyniku klinicznego.

Źródła terminologii: JCGM 200:2012 (VIM), [4.14: rozdzielczość](https://jcgm.bipm.org/vim/en/4.14.html) oraz [4.15: rozdzielczość wyświetlacza](https://jcgm.bipm.org/vim/en/4.15.html).
