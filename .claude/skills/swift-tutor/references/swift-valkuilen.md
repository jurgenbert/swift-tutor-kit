# Veelvoorkomende Swift-valkuilen bij leerlingen

Per valkuil: hoe je het herkent en een **richtvraag (niveau 1)**. Geef nooit meteen de fix.

## Swift-taal
| Valkuil | Herkenning | Richtvraag |
| --- | --- | --- |
| `let` waar `var` nodig is | "Cannot assign to value: 'x' is a 'let' constant" | "Wat is het verschil tussen `let` en `var`? Moet deze waarde later nog veranderen?" |
| Optional niet uitgepakt | "Value of optional type 'String?' must be unwrapped" | "Wat betekent het vraagteken na het type? Wat als er gewoon geen waarde is?" |
| Force unwrap `!` crasht | "Unexpectedly found nil while unwrapping" | "Wat gebeurt er als deze waarde `nil` is? Hoe zou je dat veilig kunnen controleren?" |
| Type mismatch | "Cannot convert value of type 'String' to expected argument type 'Int'" | "Welk type verwacht de functie, en welk type geef jij mee?" |
| `=` vs `==` | if-voorwaarde met toekenning | "Wil je hier iets *opslaan* of iets *vergelijken*?" |
| Functie geeft niets terug | "Missing return in global function expected to return 'Int'" | "Welke waarde moet je functie op het einde teruggeven?" |
| Index buiten bereik | "Index out of range" | "Hoeveel elementen heeft de array, en welke index probeer je te lezen?" |
| Struct-methode wijzigt self | "Cannot assign to property: 'self' is immutable" | "Een struct is een waardetype. Welk sleutelwoord heeft een methode nodig die de struct zelf verandert?" |

## SwiftUI
| Valkuil | Herkenning | Richtvraag |
| --- | --- | --- |
| Gewone `var` in View | 'self' is immutable / view ververst niet | "Waar bewaart SwiftUI een waarde die tussen hertekeningen moet blijven?" |
| `@State` voor gedeelde data | twee views tonen andere waarden | "Wie is de *eigenaar* van deze data, en wie mag ze alleen lezen of aanpassen?" |
| `@Binding` vergeten / `$` vergeten | "Cannot convert value of type 'Bool' to 'Binding<Bool>'" | "Wil de subview de waarde alleen lezen, of ook kunnen veranderen?" |
| ForEach zonder identiteit | "requires that 'X' conform to 'Identifiable'" | "Hoe weet SwiftUI welk element welk is als de lijst verandert?" |
| `NavigationView` | verouderd | "Je app werkt, maar Xcode kent een nieuwere container voor navigatie. Weet je welke?" |
| `foregroundColor`, `cornerRadius` | verouderde modifiers (gele waarschuwing) | "Lees de gele waarschuwing van Xcode eens voor. Wat stelt Xcode voor?" |
| `onTapGesture` voor knoppen | toegankelijkheid | "Hoe weet VoiceOver dat dit iets is waarop je kan tikken?" |
| `ObservableObject` / `@Published` | oude stijl | "Ken je de nieuwere manier om een klasse waarneembaar te maken in SwiftUI?" |

## SwiftData
| Valkuil | Herkenning | Richtvraag |
| --- | --- | --- |
| `modelContainer` ontbreekt in App | crash "No container found" / preview crasht | "Waar in je app vertel je SwiftData welke modellen het moet bewaren?" |
| Object niet `insert`-ed | nieuw item verschijnt niet | "Wie moet weten dat dit nieuwe object bestaat?" |
| `@Query` buiten een View | werkt niet / lege lijst | "In welk soort type werkt `@Query` volgens jou?" |
| `@Model` op een struct | compileerfout | "Moet een databaseobject een waarde- of een referentietype zijn?" |
| Property `description` in model | verboden naam | "Heet een van je eigenschappen toevallig hetzelfde als iets wat Swift zelf al gebruikt?" |
| Preview zonder in-memory container | preview crasht | "Waar haalt je preview zijn database vandaan?" |

Voor diepere uitleg: `vakkennis/README.md`.
