# 5.8. Klatka, fragment i początek danych w tabeli przesunięć

**Cel:** policzyć, gdzie zaczyna się następna klatka w papierowym schemacie DICOM, kiedy pierwsza klatka zajmuje więcej niż jeden fragment.

## Teoria

W DICOM skompresowany strumień pikseli można zapisać jako elementy zawierające fragmenty. To, czy klatka może zajmować więcej niż jeden fragment, zależy od składni transferu. Wypełniona Basic Offset Table przechowuje przesunięcie do **znacznika pierwszego fragmentu każdej klatki**. Punktem zero jest początek znacznika pierwszego fragmentu po tabeli. Każdy użyty w ćwiczeniu element ma 4 bajty znacznika i 4 bajty pola długości, a następnie podaną liczbę bajtów treści. Nie dodajemy długości samej tabeli. [DICOM PS3.5, załącznik A.4](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/sect_A.4.html).

## Rozwiązany przykład

W składni dopuszczającej kilka fragmentów na klatkę pierwsza klatka ma dwa fragmenty z treścią o długości 4 i 6 bajtów, druga zaczyna się po nich. Pierwszy fragment zajmuje 8+4 = 12 bajtów, drugi 8+6 = 14 bajtów. Wpisy tabeli to więc **0 i 26**, nie 0 i 10. Przesunięcie 26 wskazuje znacznik, a nie treść drugiej klatki.

## Zadanie samodzielne

W fikcyjnym schemacie kolejne fragmenty mają treść 10, 4, 6 i 8 bajtów. Pierwsze dwa należą do klatki A, trzeci do B, czwarty do C. Zakładamy składnię dopuszczającą ten podział.

1. Oblicz przesunięcia do znaczników początkowych trzech klatek od początku pierwszego fragmentu.
2. Ile klatek i ile fragmentów występuje w schemacie? Czy druga klatka rozpoczyna się w drugim fragmencie?
3. Inny poprawny obiekt może mieć element Basic Offset Table o długości zero. Czy z samego tego faktu można wywnioskować, że obiekt nie zawiera klatek?

## Odpowiedź i uzasadnienie

1. **0, 30, 44 bajty.** Do B mija (8+10) + (8+4) = 30 bajtów. Do C dochodzi jeszcze (8+6) = 14 bajtów. Długość treści C nie wpływa na miejsce jej początku.
2. **Trzy klatki, cztery fragmenty.** B zaczyna się w trzecim fragmencie. Drugi fragment nadal należy do A.
3. **Nie.** DICOM dopuszcza zarówno pustą, jak i wypełnioną tabelę. Brak jej wartości nie jest brakiem danych pikselowych. Na rzeczywistym pliku potrzebne są informacje odpowiadające użytej składni; nie wolno po prostu przyjąć, że każdy fragment jest osobną klatką.

To papierowy schemat metadanych. Liczby nie przedstawiają prawdziwego obrazu ani instrukcji interpretacji klinicznej.
