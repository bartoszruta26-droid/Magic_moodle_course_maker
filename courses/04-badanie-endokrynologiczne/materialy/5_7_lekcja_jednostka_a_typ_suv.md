# 5.7. Jednostka zapisu PET a sposób normalizacji SUV

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [SUV maksymalne a średnia obszaru](5_7_lekcja_suv_maksimum_a_srednia_obszaru.md).

## Cel

Po lekcji odróżnisz jednostkę wartości obrazu PET od typu normalizacji SUV i wskażesz, kiedy jednakowe liczby nie opisują tej samej wielkości.

## Teoria

SUV jest znormalizowaną miarą wychwytu. Sposób normalizacji ma znaczenie: w jednym wariancie odniesieniem jest masa ciała (**BW**), w innym beztłuszczowa masa ciała (**LBM**, z różnymi możliwymi metodami obliczenia). Oba mogą wystąpić z tym samym oznaczeniem jednostki **GML** w module serii klasycznego obrazu PET DICOM. Rozróżnienie wymaga pola **SUV Type** (0054,1006), a nie samej wartości na ekranie. Pole **Units** (0054,1001) opisuje jednostkę po przeskalowaniu wartości zapisanych w obrazie. W tym module kod **BQML** oznacza Bq/mL, jednostkę stężenia aktywności, a nie typ SUV.

W tym konkretnym module standard DICOM przewiduje domyślną interpretację **BW**, jeśli pole **SUV Type** rzeczywiście nie występuje, a **Units** to **GML**. Nie stosuj tej reguły do samego zrzutu ekranu z napisem „g/mL”: nie znamy wówczas modułu ani tego, czy pole istnieje w źródle. Nie uogólniaj też reguły na inne typy obiektów DICOM.

## Przykład rozwiązany

Fikcyjna karta A pokazuje **4,0**, a jej źródłowy moduł serii podaje **GML** i **BW**. Karta B również pokazuje **4,0** i **GML**, ale ma pole **SUV Type = LBM**. Obie liczby są takie same, lecz oznaczają wyniki o innej normalizacji. Z liczb nie wynika identyczny wychwyt ani porównywalność badań.

Na niezależnej karcie C widnieje **4,0 Bq/mL** z kodem **BQML**. To stężenie aktywności, a nie kolejny rodzaj SUV. Nie stawiamy tych trzech liczb obok siebie jako jednego pomiaru.

## Praktyka samodzielna

Porównaj cztery fikcyjne etykiety, wszystkie z odczytem **6,0**:

| Karta | Dane do odczytu |
|---|---|
| D | Moduł serii klasycznego PET DICOM: GML, SUV Type = BW |
| E | Ten sam typ modułu: GML, SUV Type = LBMJANMA |
| F | Ten sam typ modułu: GML, w pełnych danych brak atrybutu SUV Type |
| G | Tylko zrzut ekranu z napisem „6,0 g/mL”; brak danych źródłowych |

1. Ustal sposób normalizacji dla D, E i F. Czy w F typ jest zapisany jawnie?
2. Których kart nie można porównać jako wartości o wspólnej normalizacji na podstawie tych danych? Uzasadnij wybór na przykładzie E i G.
3. D i F mają to samo wskazanie liczbowe i ten sam typ normalizacji. Czy to wystarczy, by stwierdzić, że odpowiadają tej samej obserwacji?

## Odpowiedzi z uzasadnieniem

1. **D:** BW jawnie. **E:** LBM obliczona metodą Janmahasatiana. **F:** BW przyjęte zgodnie z regułą tego modułu, nie zapisane jawnie.
2. **E** nie ma normalizacji BW, więc nie zestawiamy jej jako tego samego typu z D i F. Dla **G** typu nie można ustalić ze zrzutu. Nie wiadomo, czy obowiązuje tam reguła użyta w F.
3. **Nie.** Zgodność typu i wartości nie dowodzi zgodności obrazu, miejsca pomiaru ani warunków uzyskania wyniku. To dopiero dwa elementy sprawdzania porównywalności, nie rozpoznanie.

Źródło: [DICOM PS3.3, C.8.9.1 i C.8.9.1.1.3: PET Series Module i jednostki](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.9.html). Wyłącznie fikcyjne etykiety; ćwiczenie nie dotyczy oceny pacjenta ani zaleceń klinicznych.
