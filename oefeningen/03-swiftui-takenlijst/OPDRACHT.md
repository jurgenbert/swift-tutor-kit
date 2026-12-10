# Oefening 03 – SwiftUI-scherm voor de takenlijst

**Fase:** SwiftUI · **Bestanden:** `TakenlijstView.swift` + je `Taak.swift` en `Takenlijst.swift` uit oefening 02

## Voorbereiding in Xcode
1. File → New → Project → iOS → App. Interface: SwiftUI, Storage: None.
2. Sleep `Taak.swift` en `Takenlijst.swift` uit oefening 02 in je project
   (vink "Copy items if needed" en je app-target aan).
3. Maak een nieuw bestand `TakenlijstView.swift` (File → New → File → SwiftUI View).
4. Toon `TakenlijstView()` in je App-struct in plaats van `ContentView()`.

## Wat het scherm moet kunnen
- Bovenaan een titel, bv. "Mijn taken" (gebruik een navigatiecontainer).
- Een tekstveld + knop om een nieuwe taak toe te voegen (gebruik `voegToe(titel:)`).
  Na het toevoegen is het tekstveld weer leeg.
- Een lijst met alle taken. Elke rij toont de titel en of de taak klaar is
  (bv. met een SF Symbol `circle` / `checkmark.circle.fill`).
- Tikken op het rondje vinkt de taak af of terug aan (gebruik `wisselStatus(van:)`).
- Vegen om een taak te verwijderen.
- Ergens het aantal open taken (`aantalOpen`).
- Een `#Preview`.

## Voorwaarden
- De view is eigenaar van de `Takenlijst` (welke property wrapper?).
- Geen `NavigationView`, `foregroundColor`, `onTapGesture`, `ObservableObject`, force unwraps.

## Denk na over
- Waarom moet de tekst van het tekstveld een `@State` zijn?
- Waarom ververst de lijst automatisch als je model verandert?
- Wat gebeurt er als je op de knop tikt met een leeg tekstveld? Wat *zou* er moeten gebeuren?

## Testen
Bekijk de Preview (⌥⌘↩) en draai de app in de Simulator (⌘R).
Vraag daarna aan je tutor: *"Klopt mijn oefening 03?"*
