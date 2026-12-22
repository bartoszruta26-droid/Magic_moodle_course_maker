# 5.6. Typ filtra wiązki nie mówi, z czego filtr wykonano

**Cel:** rozróżnić typ fizycznego filtra wiązki TK od jego materiału i rozpoznać, kiedy brak pola jest istotny.

## Teoria
W Enhanced CT atrybut `Filter Type (0018,1160)` opisuje typ filtra w wiązce promieniowania, a `Filter Material (0018,7050)` opisuje materiał pochłaniający promieniowanie. Ten drugi może mieć kilka wartości. Są to pola dotyczące akwizycji, nie nazwa algorytmu rekonstrukcji ani filtr nałożony przy wyświetlaniu. W tabeli DICOM dla oryginalnej ramki lub oryginalnego obrazu typ jest wymagany; gdy typ nie jest `NONE`, wymagany jest również co najmniej jeden wpis materiału.

## Przykład rozwiązany
Fikcyjne ramki A i B są oryginalne. Obie mają typ `FLAT`; w A zapisano materiał, a w B tego pola nie ma. Wspólny typ pozwala powiedzieć tylko, że opisano taki sam typ filtra. Nie mogę skopiować materiału z A do B. W B zaznaczam brak wymaganego pola w wyciągu i wracam do pełnego zapisu. Brak materiału nie jest deklaracją `NONE`.

## Zadanie
Ramka C jest oryginalna i ma `Filter Type=NONE`, bez pola materiału. Ramka D także jest oryginalna, lecz w przekazanym wyciągu nie ma ani typu, ani materiału. Opisz różnicę. Czy można przypisać obu ramkom brak filtracji i z tego wyprowadzić jednakowe parametry obrazu?

## Odpowiedź i uzasadnienie
W C `NONE` jest jawnym zapisem typu, więc na tej podstawie materiał nie jest wymagany w opisanym makrze. W D brakuje wymaganego typu w wyciągu: sprawdzam oryginał, nie podstawiam `NONE`. Nie wyprowadzam z obu zapisów jednakowych parametrów, bo wyciąg D jest niepełny, a typ filtra nie ustala pozostałych parametrów akwizycji i rekonstrukcji.

To ćwiczenie z dokumentacji, nie instrukcja ustawiania tomografu ani ocena pacjenta. [DICOM PS3.3, tabela C.8-125](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.9.html#table_C.8-125).
