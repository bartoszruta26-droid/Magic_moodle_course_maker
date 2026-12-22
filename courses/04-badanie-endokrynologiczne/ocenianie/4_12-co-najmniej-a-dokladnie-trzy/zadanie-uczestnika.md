# Zadanie oceniane 4.12. Co najmniej trzy czy dokładnie trzy odczyty?

**Cel:** Rozróżnisz dwa warunki pokrycia tej samej fikcyjnej serii i dobierzesz liczbę wcześniejszych pomiarów do warunku „co najmniej trzy”.

**Teoria:** Gdy odczyty wcześniejsze i nowe są wymienne i nie ma remisów, ich etykiety są równomiernie rozłożone w szeregu rang. Próg to maksimum wcześniejszej próbki. Żeby co najmniej trzy z czterech nowych odczytów były poniżej progu, najwyżej jeden nowy może być wyższy. Warunek zawodzi dokładnie wtedy, gdy dwie najwyższe rangi są nowe.

**Mini-przykład:** Przy jednej nowej obserwacji i czterech wcześniejszych próg jej nie obejmuje, jeśli nowa obserwacja jest największa spośród pięciu. Każda etykieta ma tę samą szansę zajęcia najwyższej rangi, więc pokrycie wynosi 4/5.

## Zadanie

Stanowisko szkoleniowe przechowuje najwyższy wynik z **8 wcześniejszych** odczytów i porównuje z nim **4 nowe** odczyty. Użyj opisanych założeń. Nie jest to rzeczywisty próg laboratoryjny.

1. Oblicz pokrycie reguły „co najmniej 3 z 4 poniżej maksimum”. Nazwij zdarzenie przeciwne i pokaż rachunek.
2. Oblicz pokrycie reguł „wszystkie 4 poniżej” i „dokładnie 3 poniżej”. Wyjaśnij różnicę między tymi zdarzeniami.
3. Przy czterech nowych odczytach wyznacz najmniejsze n, dla którego reguła „co najmniej 3” ma pokrycie minimum 90%. Uzasadnij, czemu jeden pomiar mniej nie wystarcza.
4. Instruktor proponuje użyć dotychczasowych odczytów wykonanych innym przyrządem z udokumentowanym stałym przesunięciem. Czy powyższe pokrycie jest uzasadnione bez innych danych? Wyjaśnij.

Maksymalnie 8 punktów. Możesz użyć zapisu C(a,b) na liczbę wyborów b elementów spośród a.
