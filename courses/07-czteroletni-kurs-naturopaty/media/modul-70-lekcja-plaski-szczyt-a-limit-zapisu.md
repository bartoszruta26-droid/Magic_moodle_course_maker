# Moduł 70. Lekcja: płaski szczyt a limit zapisu

**Cel:** w papierowym modelu odróżnisz stały sygnał od śladu obciętego przez górny limit odczytu.

## Teoria

Załóżmy, że fikcyjna skala zapisuje najwyżej 10: każda wartość większa niż 10 pojawia się w zapisie jako 10. Wtedy ślad z trzema kolejnymi dziesiątkami może pochodzić zarówno ze stałego wejścia 10, jak i ze zmiennego wejścia, które przekracza zakres. Z samego obciętego śladu nie odtworzymy wielkości szczytu. W rzeczywistym raporcie trzeba najpierw ustalić faktyczny zakres urządzenia i jego oznaczenia; liczba wpisana jako przewidywana wartość maksymalna nie jest automatycznie fizycznym limitem.

## Przykład rozwiązany

Próg papierowej skali to 10. Wejście **8, 10, 10, 8** daje taki sam ślad jak **8, 13, 16, 8**: w obu przypadkach zapis ma postać **8, 10, 10, 8**. Środkowa płaska część nie pozwala wybrać między tymi dwoma wejściami.

## Ćwiczenie samodzielne

- **A:** wejście 7, 11, 14, 9; limit 10.
- **B:** wejście 7, 10, 10, 9; limit 10.
- **C:** znamy tylko zapis 7, 10, 10, 9; brak informacji o limicie.

1. Wypisz zapisy A i B i wskaż, w którym przypadku nastąpiło obcięcie.
2. Czy osoba widząca wyłącznie wyniki A i B może wywnioskować, który rzeczywisty szczyt był wyższy?
3. Czego potrzeba, by ocenić, czy płaski fragment C wypada na granicy skali?

## Odpowiedź i uzasadnienie

1. Oba zapisy to **7, 10, 10, 9**. Obcięcie występuje w A, bo 11 i 14 przekraczają 10. W B wejście osiąga 10, ale go nie przekracza.
2. **Nie.** Różne wejścia dały identyczne dane. Nie zastępuj nieznanego szczytu zapisaną wartością graniczną.
3. Potrzebny jest **faktyczny zakres toru pomiarowego** albo wiarygodna informacja, że zapis osiągnął jego ograniczenie. Sam kształt nie dowodzi obcięcia ani stałości wejścia.

To papierowa symulacja bez urządzeń, danych zdrowotnych lub zaleceń treningowych.

- [Program kursu: moduł 70](../course.md)
- [NI: rozróżnienie deklarowanego zakresu wejścia i faktycznych ograniczeń toru pomiarowego](https://knowledge.ni.com/KnowledgeArticleDetails?id=kA00Z0000019LO1SAM)
