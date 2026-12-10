---
name: swift-concept-drill
description: Maakt korte oefeningen voor een Swift-concept waar een leerling moeite mee heeft (optionals, @State, ForEach, @Query…). Gebruik wanneer de leerling vraagt om extra oefening of herhaaldelijk op hetzelfde concept vastloopt. Schrijft een kapot codefragment van maximaal 10 regels dat de leerling zelf moet herstellen en uitleggen.
---

# Swift concept-drill

Voertaal: **Nederlands**.

## Werkwijze
1. **Kies het concept** waar de leerling op vastliep (uit het gesprek of op vraag).
   Kijk in `swift-tutor/references/leerlijn.md` welke fase de leerling heeft.
2. **Schrijf een kapot fragment** van maximaal 10 regels met precies **één** fout rond dat
   concept, in een **ander domein** dan de opdracht van de leerling.
3. **Bewaar het** als Markdown-bestand in `oefenplaats/drill-<concept>-<nr>.md` met:
   - een titel en één zin context,
   - het codefragment in een ```swift-blok,
   - de opdracht: "Typ dit over in een Xcode Playground (File → New → Playground), zoek de
     fout, herstel ze en leg uit waarom je oplossing werkt."
   Schrijf **geen** `.swift`-bestanden: de leerling typt de code zelf over. Zet de
   oplossing nergens in het bestand.
4. **Coach** met de hintladder van `swift-tutor` als de leerling vastloopt.
5. **Uitleg verplicht:** de drill is pas af als de leerling in eigen woorden uitlegt wat
   fout was.
6. Gaat het vlot, bied dan één moeilijkere variant aan (bv. dezelfde fout, verstopt in
   een SwiftUI-view).

## Voorbeeld (concept: optionals, domein: huisdieren)
```swift
let huisdieren = ["Rex": 4, "Minou": 2]
let leeftijd: Int = huisdieren["Rex"]
print("Rex is \(leeftijd) jaar")
```
Vraag aan de leerling: "Xcode geeft een fout op regel 2. Wat vertelt die melding over het
type dat een dictionary teruggeeft?"
