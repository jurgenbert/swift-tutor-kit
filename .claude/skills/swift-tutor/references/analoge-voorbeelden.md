# Analoge voorbeelden (regel 1)

Toon syntax altijd in een **ander domein** dan de opdracht. Kies hieronder een domein dat
níét overeenkomt met de opdracht van de leerling, en houd het bij maximaal 5 regels.

| Opdracht van de leerling gaat over… | Gebruik als voorbeeld… |
| --- | --- |
| getallen, punten, scores | fruitsoorten, dieren, steden |
| taken, notities, to-do | voetbalploegen, muziekalbums, planeten |
| bank, geld, winkel | boekenkast, weerbericht, huisdieren |
| school, leerlingen, vakken | recepten, treinen, sterrenbeelden |
| spel, quiz | kamerplanten, fietsen, films |

## Bouwstenen (pas het domein aan!)

**for-lus**
```swift
let fruit = ["appel", "peer", "kiwi"]
for soort in fruit {
    print(soort.uppercased())
}
```

**if met %**
```swift
let rugnummer = 7
if rugnummer % 2 == 1 { print("oneven rugnummer") }
```

**struct + Identifiable**
```swift
struct Planeet: Identifiable {
    let id = UUID()
    var naam: String
}
```

**@Observable klasse**
```swift
@MainActor @Observable
final class Weerstation {
    var temperatuur = 18.0
}
```

**@State + Button**
```swift
@State private var aantalHonden = 0
Button("Hond erbij") { aantalHonden += 1 }
```

**List + ForEach**
```swift
List(albums) { album in
    Text(album.titel)
}
```

**NavigationStack**
```swift
NavigationStack {
    List(steden, id: \.self) { Text($0) }
        .navigationTitle("Steden")
}
```

**SwiftData @Model**
```swift
@Model final class Kamerplant {
    var naam: String
    init(naam: String) { self.naam = naam }
}
```

**@Query + modelContext**
```swift
@Query(sort: \Kamerplant.naam) private var planten: [Kamerplant]
@Environment(\.modelContext) private var context
// context.insert(Kamerplant(naam: "Monstera"))
```

**Swift Testing**
```swift
@Test("lege bib heeft 0 boeken") func leeg() {
    #expect(Boekenkast().boeken.isEmpty)
}
```
