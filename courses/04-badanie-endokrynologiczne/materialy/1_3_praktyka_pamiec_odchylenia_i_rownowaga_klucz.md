# 1.3. Klucz: pamięć odchylenia i punkt stały

## Stacja A

1. Pole P powtarza listę e. Kolejne stany M od M₀ do M₄:

| Lista | M₀ | M₁ | M₂ | M₃ | M₄ |
|---|---:|---:|---:|---:|---:|
| L1 | 0 | 4 | 3 | 1 | 1 |
| L2 | 0 | 2 | 4 | 5 | 5 |
| L3 | 0 | −2 | −1 | 1 | 1 |
| L4 | 3 | 7 | 6 | 4 | 4 |

2. Ostatnie P wszystkich list wynosi 0. L1 i L2 mają różne M₄, L1 i L3 mają identyczne M₄=1, lecz różne historie.
3. Każdy stan L4 jest większy od odpowiadającego stanu L1 o 3. Różnicy początkowej nie usuwa dodawanie tych samych liczb. Identyczność e nie wystarcza do identyczności stanu.
4. Nowa lista (−2,−1,4,0) daje M=(0,−2,−3,1,1). Suma 1 i M₄ są takie same jak w L1, ale po pierwszym i drugim kroku wartości są inne. Sam koniec nie odtwarza kolejności.
5. Przykład (3,−1,−2) daje stany 0,3,2,0. Suma zerowa po trzech krokach nie dowodzi braku zmian.
6. „Przy e₃=0 P₃=0. W L1 M₄=1, a w L2 M₄=5, ponieważ zero pozostawiło wcześniejszy stan bez zmian. Nie oznacza zatem M=0”.

## Stacja B

| Karta | y w P | e w P | P | M* | y* | e* |
|---|---:|---:|---:|---:|---:|---:|
| B1 | 7 | 3 | 3 | 6 | 10 | 0 |
| B2 | 6 | 0 | 0 | 0 | 6 | 0 |
| B3 | 6 | −2 | −2 | −4 | 4 | 0 |

1. Sprawdzenia P: B1 4+3=7,10−7=3; B2 6+0=6,6−6=0; B3 8−2=6,4−6=−2.
2. Warunek M*=M*+e* daje e*=0; z y*=r i y*=d+M* wynika M*=r−d.
3. P dodatnie e w B1, zerowe w B2, ujemne w B3. M* w B3 jest ujemne (−4) przy zerowym e*, bo dotyczy liczby zapisanej w pamięci, nie bieżącej różnicy.
4. B1: M₀=0,y₀=4,e₀=6,M₁=6; y₁=10,e₁=0,M₂=6. B2: M₀=3,y₀=9,e₀=−3,M₁=0; y₁=6,e₁=0,M₂=0. B3: M₀=0,y₀=8,e₀=−4,M₁=−4; y₁=4,e₁=0,M₂=−4. Wszystkie zachowują M₁, bo nie zmieniono r,d ani reguły.
5. P ma jednoczesne równania algebraiczne, nie podaje M₀, następnych stanów ani reguły przejścia. Nie wyznacza numeru kroku, w którym pojawiło się rozwiązanie.
6. B1 P spełnia równania przy e=3. M ma punkt stały z e*=0 i M*=6, czyli niezerową pamięcią. To dwa odmienne modele.

## Stacja C

1. r−d=4. W M warunek M*=M*+e* daje e*=0, w J M*=M*+2e* daje również e*=0; obie mają M*=4.
2. M ze startem 1: pierwszy wiersz M=1,y=4,e=3,M'=4; trzy następne M=4,y=7,e=0,M'=4.
3. J ze startem 1: wiersze (M,y,e,M') kolejno (1,4,3,7), (7,10,−3,1), (1,4,3,7), (7,10,−3,1). Naprzemienne M=1 i 7; żaden stan nie jest równy 4.
4. Start 4 daje w obu M stale 4, lecz z 1 obie sekwencje różnią się. Stały odczyt z jednego początku nie identyfikuje przebiegu z innego.
5. J: M'=8−M; M''=8−(8−M)=M. Jeśli M=4, M'=4, oba stany są identyczne. Dla innego M są różne i nie zbiegają do 4.
6. Obie mają punkt stały 4. Z początku 1 M dochodzi do niego po jednym przejściu, a J ma cykl 1,7. Nie wystarcza samo sprawdzenie równania punktu stałego.

## Stacja D

1. D1: 2+1+e₁−1=5, więc e₁=3. Stany 2,3,6,5.
2. D2: 2+e₀+2+e₂=5, zatem e₀+e₂=1. Możliwe listy (0,2,1), (3,2,−2); stany odpowiednio (2,2,4,5), (2,5,7,5). Nie znamy odrębnie obu brakujących liczb.
3. Po pierwszym dodaniu M=3, ale reset przed krokiem 1 ustawia 0. Zatem 0+e₁−1=5, e₁=6. Nie wolno pominąć dodatkowej reguły.
4. D3:

| n | dₙ | Mₙ | yₙ | eₙ | Mₙ₊₁ |
|---|---:|---:|---:|---:|---:|
| 0 | 2 | 0 | 2 | 6 | 6 |
| 1 | 5 | 6 | 11 | −3 | 3 |
| 2 | 5 | 3 | 8 | 0 | 3 |
| 3 | 2 | 3 | 5 | 3 | 6 |

Wiersze 1 i 2 mają to samo d, ale M różne, dlatego e różni się. Wiersze 0 i 3 również mają d=2, ale różne M oraz e.
5. Dla d=2 M*=6, dla d=5 M*=3. Nie ma jednej wspólnej wartości spełniającej oba równania przy r=8. Stały punkt odnosi się do hipotetycznej niezmiennej karty, nie do stanu przed krokiem z tabeli.
6. Przykład: „W D1 brakujący składnik sumy jest jednoznaczny tylko przy określonej regule; reset zmienia odpowiedź. W D2 identyfikujemy sumę, nie jej dwa składniki; w D3 karta d się zmienia, więc punkty stałe dwóch podanych kart są różne.”

## Samoocena bez punktów

| Umiejętność | Samodzielnie | Po przykładzie | Wracam do teorii |
|---|---|---|---|
| Rozróżniam bieżące e i pamięć | A1–3 | A4 | W |
| Oddzielam równanie algebraiczne od drogi | B1–6 | B4 | 2.2 |
| Rozumiem punkt stały bez gwarancji dojścia | C2–6 | C1 | 2.3 |
| Zachowuję brak zamiast zera | D1–3 | D2 | 2.1 |
| Rozróżniam zmienną kartę i stały punkt | D4–6 | B4 | 2.4 |

Wróć do stacji, gdzie najtrudniej było nazwać stan przed i po kroku. Zapisz jedno konkretne obliczenie, które rozróżnia statusy. Jeżeli pomyliłeś punkt stały z dojściem do niego, przeanalizuj kontrprzykład C. Nie jest to ocena kompetencji zawodowych ani instruktaż fizjologiczny, medyczny lub techniczny.
