# 5.7. PET/TK: widoczny sygnał nie ustala położenia bez dopasowania obrazów

[Wróć do rozdziału 5.7: Pozytonowa tomografia emisyjna](../course.md#57-pozytonowa-tomografia-emisyjna-petct-i-petmr)

**Cel:** na dwóch papierowych rzędach odróżnisz miejsce sygnału na obrazie PET od przypisania go do obszaru na obrazie TK.

## Teoria

PET przedstawia rozmieszczenie znacznika, a TK pokazuje układ struktur. Nałożenie tych obrazów, zwane współrejestracją, pomaga przypisać sygnał do miejsca. Jeśli warstwy nie są zgodnie dopasowane, widoczny sygnał może wyglądać na położony w innej strukturze. Samo dopasowanie nie określa przyczyny sygnału. W ćwiczeniu sprawdzamy zasadę na papierowych znacznikach, bez poprawiania rzeczywistych obrazów.

## Przykład rozwiązany

Na papierowym rzędzie TK znacznik A ma pozycję **2**, a B **6**. Na rzędzie PET odpowiadające im znaczniki widnieją na pozycjach **3** i **7**. Oba różnią się o **+1**. W tym modelu jednolite przesunięcie rzędu PET o jedno pole w lewo wyrównuje obie pary. Zaznaczony sygnał przechodzi z pola 5 na pole 4 wspólnej siatki, choć jego natężenie się nie zmienia. Na papierze zmieniło się przypisanie miejsca, nie sam sygnał.

## Ćwiczenie samodzielne

W nowym rysunku TK ma znaczniki A i B na pozycjach **2** i **6**, a PET odpowiednio **3** i **8**. Na warstwie PET narysowano sygnał na polu **5**.

1. Oblicz odchylenie położenia znacznika A oraz B.
2. Czy przesunięcie PET o jedno pole w lewo wyrówna oba znaczniki? Podaj położenie B po tym przesunięciu.
3. Napisz, co można stwierdzić o sygnale i czego nie ustalono.

## Odpowiedź i uzasadnienie

1. **A: 3 − 2 = +1. B: 8 − 6 = +2.** Odchylenia są różne.
2. Nie. A trafi na pole 2, ale B trafi na **7**, nie na 6. Zgodność jednego punktu nie wystarcza do potwierdzenia dopasowania.
3. „Na warstwie PET zaznaczono sygnał w polu 5. Dwa znaczniki nie potwierdzają jednolitego dopasowania do warstwy TK, więc z tej nakładki nie przypisuję sygnału do konkretnej struktury”. Nie orzekamy ani o przyczynie niezgodności, ani o przyczynie sygnału.

**Źródło:** [EANM, wytyczne kontroli jakości PET/TK i PET/MR, część o zgodności przestrzennej PET i TK](https://pmc.ncbi.nlm.nih.gov/articles/PMC10068535/). Zadanie nie zawiera obrazów pacjentów, instrukcji korekty medycznej ani kryteriów diagnostycznych.
