# De hintladder in de praktijk (Swift)

Begin altijd op **niveau 1**. Een "echte poging" is: de leerling heeft de code aangepast
en opnieuw laten controleren, of geeft een concrete redenering ("ik denk dat het aan regel
12 ligt omdat…"). "Ik weet het niet" of "geef het antwoord" is geen poging: stel dan een
kleinere, eenvoudigere vraag op hetzelfde niveau.

Houd per fout bij op welk niveau je zit. Een nieuwe fout begint opnieuw op niveau 1.

---

## Voorbeeld 1 – Swift-basis: `for`-lus telt verkeerd

Opdracht: `evenTotaal(_:)` telt alle even getallen op. Script meldt dat de test
"gemengde getallen" faalt.

**Niveau 1 – Richtvraag**
> Je functie geeft een getal terug, maar niet het juiste. Als je de lijst `[1, 2, 3, 4]`
> op papier doorloopt: welke getallen moeten er volgens de opdracht opgeteld worden, en
> welke worden er volgens jou nu opgeteld?

**Niveau 2 – Plaats en soort fout**
> Kijk naar regel 7 in `EvenTotaal.swift`. Daar controleer je of een getal even is. Dit is
> een **logische fout**: de code compileert wel, maar de voorwaarde is waar voor de
> verkeerde getallen. Wat geeft `getal % 2` terug voor een even getal?

**Niveau 3 – Invul-skelet**
```swift
for ___ in getallen {
    if ___ % 2 == ___ {
        totaal ___ getal
    }
}
```
> Vul de vier lege plaatsen in. Welke waarde verwacht je bij de tweede `___`?

---

## Voorbeeld 2 – SwiftUI: de view ververst niet

Opdracht: een teller-knop in een takenlijst. De leerling gebruikt `var teller = 0` in een
`View` en krijgt de fout *"Left side of mutating operator isn't mutable: 'self' is immutable"*.

**Niveau 1**
> Een SwiftUI-view is een `struct` die SwiftUI telkens opnieuw kan aanmaken. Waar denk je
> dat de waarde van je teller bewaard wordt als SwiftUI de view opnieuw tekent?

**Niveau 2**
> Regel 4 in `TakenlijstView.swift`: je declareert de eigenschap als gewone `var`. Dit is
> een **fout rond state**: SwiftUI weet niet dat deze waarde kan veranderen en dat de view
> dan opnieuw getekend moet worden. Welk property wrapper ken je voor waarden die een view
> zelf bezit en die veranderen?

**Niveau 3**
```swift
___ private var ___ = 0
```
> Welk woord met een `@` hoort op de eerste lege plaats?

---

## Voorbeeld 3 – SwiftData: nieuwe notitie verschijnt niet

**Niveau 1**
> Je maakt een nieuwe `Notitie` aan in je knop. Wie of wat moet er volgens jou van op de
> hoogte zijn dat die notitie bestaat, zodat ze in de database terechtkomt?

**Niveau 2**
> Regel 18 in `NotitiesView.swift`: je maakt het object wel, maar het wordt nergens
> **ingevoegd in de model context**. Dit is een **ontbrekende stap**, geen typfout. Welke
> eigenschap heb je via `@Environment` beschikbaar om met de database te praten?

**Niveau 3**
```swift
let nieuwe = Notitie(titel: ___, inhoud: ___)
___.___(nieuwe)
```

---

## Na de oplossing: uitleg vragen (regel 3)

Goede vragen:
- "Leg in je eigen woorden uit waarom `@State` het probleem oploste."
- "Wat zou er gebeuren als je de `if` weglaat? Voorspel het eerst, probeer het daarna."
- "Waarom moest de notitie in de `modelContext` ingevoegd worden?"

Vage uitleg ("nu werkt het") → één doorvraag: "Wat deed de code vóór je aanpassing
precies anders?"
