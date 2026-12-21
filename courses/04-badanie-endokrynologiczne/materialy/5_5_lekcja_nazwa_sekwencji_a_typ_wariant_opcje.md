# 5.5. Lekcja: nazwa sekwencji MR nie zastępuje typu, wariantu ani opcji

**Cel:** przypisać oznaczenia MR do właściwych pól DICOM i wyjaśnić, dlaczego identyczna lokalna nazwa nie gwarantuje identycznych metadanych.

## Teoria

W klasycznym module MR Image są odrębne pola:
- **Scanning Sequence** (0018,0020) opisuje typ rejestrowanych danych, np. **GR** dla echa gradientowego.
- **Sequence Variant** (0018,0021) opisuje wariant, np. **SP** lub **NONE**, gdzie NONE oznacza brak wariantu.
- **Scan Options** (0018,0022) opisuje opcje, np. **RG** dla synchronizacji z oddechem. Pole typu 2 może być obecne z pustą wartością; nie przepisujemy wtedy do niego NONE z pola wariantu.
- **Sequence Name** (0018,0024) to nazwa nadana przez użytkownika systemu. Nie zastępuje dwóch wymaganych pól typu 1: Scanning Sequence i Sequence Variant.

## Przykład rozwiązany

Fikcyjna karta A zawiera **GR / SP / RG**, a B **GR / NONE / RG**. W obu nazwę lokalną zapisano jako „Seria A”. Typ sekwencji i zapisana opcja są takie same, lecz wariant jest inny. Porównanie samych nazw przeoczyłoby różnicę. Oznaczenie RG mówi o zapisanej opcji, nie o jakości synchronizacji ani o wyniku badania.

## Zadanie do samodzielnego wykonania

W karcie C zapisano Scanning Sequence = **GR**, Sequence Variant = **SP**, Scan Options = **puste pole**, Sequence Name = **Próba 1**. W karcie D zapisano tę samą nazwę i ten sam wariant, lecz Scanning Sequence pominięto, a Scan Options ma wartość **RG**.

1. Co można powiedzieć o wariancie i opcji każdej karty?
2. Czy w D można uzupełnić GR tylko na podstawie nazwy lub wariantu?
3. Czy puste Scan Options w C oznacza to samo co brak wymaganego Scanning Sequence w D?

## Odpowiedź i uzasadnienie

1. Obie karty mają wariant **SP**. W D zapisano opcję **RG**; w C pole opcji nie podaje wartości, więc nie potwierdza ani nie wyklucza tej opcji.
2. **Nie.** D nie zawiera wymaganej wartości typu sekwencji. Nazwa i wariant nie są jej zastępstwem; trzeba sprawdzić metadane źródłowe.
3. **Nie.** W C element typu 2 jest obecny bez wartości. W D brakuje elementu typu 1, dla którego wymagane jest podanie wartości.

Źródła: [DICOM PS3.3, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html) oraz [DICOM PS3.5, typy elementów danych](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/sect_7.4.html). Karty są fikcyjne i nie są instrukcją konfiguracji urządzenia.
