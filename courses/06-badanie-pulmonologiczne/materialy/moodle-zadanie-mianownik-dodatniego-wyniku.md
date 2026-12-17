# Zadanie oceniane: dwie różne odpowiedzi o wyniku dodatnim

**Cel:** rozróżnisz odsetek wykrytych obiektów z cechą od odsetka obiektów z cechą wśród dodatnich wskazań. Powiązanie: moduł 12.4. Model papierowych kart nie przedstawia rzeczywistego testu ani progu postępowania.

## Teoria i przykład

Skaner ćwiczeniowy ocenia, czy na karcie znajduje się trójkąt. Znamy zawartość każdej karty, więc możemy odróżnić poprawne wskazanie dodatnie od fałszywego alarmu. Pytanie „ile kart z trójkątem wykryto?” ma w mianowniku wszystkie karty z trójkątem. Pytanie „ile dodatnich wskazań dotyczyło kart z trójkątem?” ma w mianowniku wszystkie dodatnie wskazania, w tym fałszywe alarmy.

Jeśli skaner wykrył 8 z 10 kart z trójkątem i dał 2 fałszywe alarmy, obie odpowiedzi przypadkiem wynoszą 80%: odpowiednio 8/10 kart z cechą oraz 8/(8 + 2) wskazań dodatnich. To nadal dwa różne pytania.

## Ćwiczenie

Każdy stos ma 1000 kart. Skaner w obu stosach wykrywa 80% kart z trójkątem i błędnie wskazuje 10% kart bez trójkąta.

| Stos | Karty z trójkątem | Karty bez trójkąta |
| --- | ---: | ---: |
| A | 100 | 900 |
| B | 200 | 800 |

1. Dla A i B oblicz liczbę poprawnych wskazań dodatnich i liczbę fałszywych alarmów.
2. Jaki procent dodatnich wskazań w każdym stosie dotyczy kart z trójkątem? Podaj działanie i nazwij mianownik.
3. Czy A i B mają różny odsetek wykrytych kart **wśród kart z trójkątem**? Dlaczego odpowiedź różni się od porównania z punktu 2?

## Klucz

- A: 80 poprawnych dodatnich i 90 fałszywych alarmów. Wśród 170 dodatnich wskazań 80 dotyczy kart z trójkątem: około 47,1%.
- B: 160 poprawnych dodatnich i 80 fałszywych alarmów. Wśród 240 dodatnich wskazań 160 dotyczy kart z trójkątem: około 66,7%.
- Wśród kart z trójkątem wykryto 80/100 i 160/200, czyli w obu stosach 80%. W drugim stosie częściej występuje cecha, więc zmieniają się udziały poprawnych wskazań i fałszywych alarmów w puli **dodatnich wyników**. Nie zmieniono reguł działania skanera.

**Ocena (6 pkt):** 1 pkt za obie liczby dla A, 1 pkt za obie liczby dla B, po 1 pkt za każdy odsetek dodatnich wskazań z poprawnym mianownikiem, 1 pkt za oba odsetki wykrycia i 1 pkt za wyjaśnienie wpływu składu stosu. Akceptuj odsetki zaokrąglone do pełnego procentu z poprawnym działaniem.
