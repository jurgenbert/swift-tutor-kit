# Swift-tutor kit – handleiding voor de leerkracht

Een set **agent skills** voor Claude Code (en andere agents die `AGENTS.md` en
`SKILL.md` lezen) die leerlingen **naar** een oplossing begeleidt in plaats van ze te geven.
Doelgroep: leerlingen die Swift, SwiftUI en SwiftData leren in Xcode. Voertaal: Nederlands.

## Inhoud

```text
swift-tutor-kit/
├── AGENTS.md                      # altijd-geldende klasregels (Nederlands)
├── CLAUDE.md                      # laadt AGENTS.md voor Claude Code
├── .claude/
│   ├── settings.json              # rechten: agent mag geen .swift/.xcodeproj bewerken
│   └── skills/
│       ├── swift-tutor/           # HOOFDSKILL: 4 pedagogische regels + hintladder
│       │   ├── SKILL.md
│       │   ├── references/
│       │   │   ├── hintladder.md          # 3 niveaus, uitgewerkt voor Swift/SwiftUI/SwiftData
│       │   │   ├── analoge-voorbeelden.md # syntax tonen in een ander domein
│       │   │   ├── swift-valkuilen.md     # beginnersfouten + richtvragen
│       │   │   ├── leerlijn.md            # fases; pas aan aan je jaarplanning
│       │   │   └── vakkennis/             # naslag uit de Swift-skills van Paul Hudson (MIT)
│       │   └── scripts/
│       │       ├── verify_step.py         # deterministische controle
│       │       ├── regels/moderne-swift.json   # stijlwaarschuwingen (verouderde API…)
│       │       └── oefeningen/<id>/       # oefening.json + verborgen Swift Testing-tests
│       ├── swift-rubber-duck/     # eerst plannen, één vraag tegelijk, geen code
│       ├── swift-debug-coach/     # debuggen in Xcode: voorspel, observeer, vergelijk
│       ├── swift-code-reviewer/   # werkende code verbeteren, één punt per keer
│       └── swift-concept-drill/   # mini-oefening met één fout, in oefenplaats/
├── oefeningen/                    # opdrachten + startbestanden voor leerlingen
│   ├── 01-even-totaal/            # Swift-basis: for-lus, %
│   ├── 02-takenlijst-model/       # struct, @Observable, @MainActor, computed property
│   ├── 03-swiftui-takenlijst/     # NavigationStack, List, ForEach, @State, TextField
│   └── 04-swiftdata-notities/     # @Model, modelContainer, @Query, insert/delete
└── oefenplaats/                   # hier zet swift-concept-drill oefenfragmenten
```

## Hoe de 4 pedagogische regels zijn ingebouwd

| Regel | Waar |
| --- | --- |
| 1. Nooit de eindoplossing, enkel voorbeelden uit een ander domein | `SKILL.md` regel 1, `AGENTS.md` harde regel 3, `analoge-voorbeelden.md`, en technisch: `settings.json` verbiedt de agent `.swift`-bestanden te bewerken |
| 2. Hintladder (vraag → regel + soort fout → invul-skelet) | `SKILL.md` regel 2, uitgewerkt in `hintladder.md` |
| 3. Leerling legt uit waarom de fix werkt | `SKILL.md` regel 3, ook in elke deelskill |
| 4. Deterministisch verifiëren | `scripts/verify_step.py` (zie hieronder) |

## Installatie (per leerling of klasrepo)

1. Kopieer `AGENTS.md`, `CLAUDE.md`, `.claude/`, `oefeningen/` en `oefenplaats/` naar de
   map waarin de leerling werkt (bv. een map "Swift-oefeningen" met daarin de Xcode-projecten).
2. Open **Claude Code in die map** (Terminal: `cd` naar de map, dan `claude`;
   of de Claude-desktopapp met die map). De skills worden automatisch geladen.
3. Vereisten op de Mac: Xcode 16 of nieuwer (geeft `swift`, `xcodebuild` en `python3`).
   Open Xcode één keer om de licentie te aanvaarden.
4. (Aangeraden) maak de regels alleen-lezen zodat leerlingen ze niet aanpassen:
   `chmod -R a-w .claude AGENTS.md CLAUDE.md`

Leerlingen hoeven niets speciaals te typen: "Ik zit vast bij oefening 02" of
"Klopt mijn oefening 01?" is genoeg. Ze kunnen een skill ook expliciet oproepen met
`/swift-rubber-duck`, `/swift-debug-coach`, `/swift-code-reviewer` of `/swift-concept-drill`.

## Gebruiken met een lokaal AI-model (bv. op een Mac Studio)

De kit werkt ook zonder cloud. Er hoeft niets aan de kit te veranderen.

### Optie 1 – Claude Code met een lokaal model via Ollama (aanrader)
Ollama kan Claude Code rechtstreeks met een lokaal model laten werken. Dan werken
`.claude/skills`, `CLAUDE.md`/`AGENTS.md` en de schrijfbeveiliging uit `settings.json` zoals ze zijn.

```bash
cd ~/Swift-oefeningen      # map met de kit
ollama launch claude
```

Of handmatig:

```bash
export ANTHROPIC_AUTH_TOKEN=ollama
export ANTHROPIC_API_KEY=""
export ANTHROPIC_BASE_URL=http://localhost:11434
claude --model qwen3.5
```

- Kies een model dat **tool calling** ondersteunt (filter "tools" op ollama.com).
  `qwen3.5` is het voorbeeld uit de documentatie van Ollama.
- Zet de contextlengte op **minstens 64k tokens**.

### Optie 2 – OpenCode (open source)
OpenCode leest `.claude/skills` uit de projectmap ook automatisch. **Let op:** `settings.json`
is specifiek voor Claude Code. In OpenCode is de agent dus niet technisch geblokkeerd om
`.swift`-bestanden te bewerken. Daarvoor zijn aparte rechten nodig in een `opencode.json`.

### Belangrijk bij lokale modellen
Kleinere lokale modellen houden zich minder strikt aan "geef nooit de oplossing" dan Claude.
Test het eerst zelf: speel leerling en dring aan op het antwoord. Het controlescript
(`verify_step.py`) blijft even betrouwbaar, want dat is gewone Python en geen AI.

Bronnen: [Ollama – Claude Code](https://docs.ollama.com/integrations/claude-code),
[OpenCode – Skills](https://opencode.ai/docs/skills)

## Het controlescript

```bash
python3 .claude/skills/swift-tutor/scripts/verify_step.py --lijst
python3 .claude/skills/swift-tutor/scripts/verify_step.py --oefening 02-takenlijst-model oefeningen/02-takenlijst-model
python3 .claude/skills/swift-tutor/scripts/verify_step.py --vrij MijnApp      # eigen project
```

Het werkt in fases en stopt bij de eerste fase met fouten:

1. **bestanden** – staan de gevraagde bestanden er (gezocht op naam, ook in een Xcode-project)?
2. **statisch** – broncode-analyse met regelnummers: verplichte constructies (bv. `for`-lus,
   `@Observable`, `@Query`) en verboden constructies (bv. `reduce`, `NavigationView`,
   force unwraps). Commentaar en strings worden genegeerd.
3. **swift-test** – de verborgen tests (Swift Testing) draaien in een tijdelijk Swift-pakket
   samen met de code van de leerling. De leerling ziet de tests nooit; de tutor vertaalt
   fouten naar hints.
4. **xcode-build** – (oefening 03, 04 en `--vrij`) bouwt het Xcode-project van de leerling
   voor de iOS-simulator en geeft compileerfouten met bestand en regel.

Uitvoer is JSON. `passed: true` = alles gecontroleerd en goed, `false` = fouten,
`null` = niet alles kon gecontroleerd worden (bv. geen Xcode aanwezig).

## Een eigen oefening toevoegen

1. Maak `.claude/skills/swift-tutor/scripts/oefeningen/<id>/oefening.json`
   (kopieer er een bestaande als sjabloon):
   - `files`: bestandsnamen die de leerling moet maken (wildcards mogen, bv. `*App.swift`)
   - `required` / `forbidden`: regex-regels met een Nederlandse `message` en een `concept`
     (optioneel `file` om een regel tot één bestand te beperken)
   - `tests`: `{"kind": "swiftpm"}` als er verborgen tests zijn
     (`source_files` beperkt welke leerlingbestanden meegaan, bv. enkel het model)
   - `xcode_build`: `true` om het Xcode-project te laten bouwen
2. Zet verborgen tests in `<id>/Tests/*.swift` met `import Testing` en
   `@testable import Oefening`. Geef elke test een duidelijke Nederlandse naam
   (`@Test("lege lijst geeft 0")`): die naam gebruikt de tutor om een hint te formuleren.
3. Zet de opdracht voor de leerling in `oefeningen/<id>/OPDRACHT.md` (+ startbestanden).
4. Voeg de oefening toe aan `references/leerlijn.md`.

## Eerlijk over de grenzen

- **Getest:** de statische controles, de vrije modus en het vertalen van compiler- en
  testuitvoer (met goede en foute voorbeeldcode). **Niet getest:** het echte `swift test`
  en `xcodebuild` op een Mac, want daar had ik geen Mac voor. Probeer elke oefening dus
  eerst zelf met je eigen voorbeeldoplossing én met een foute versie.
- Statische controles met regex zijn een *hulpmiddel*: een creatieve leerling kan ze
  omzeilen. De verborgen tests en jouw eigen beoordeling blijven de echte maatstaf.
- Een leerling die echt wil, kan de testbestanden openen of de agent buiten deze map
  gebruiken. De opstelling maakt "vibe coding" lastig, niet onmogelijk. Laat leerlingen
  hun gesprek met de tutor mee indienen (Claude Code: `/export`) zodat je ziet *hoe* ze
  tot de oplossing kwamen.
- De vakkennis in `references/vakkennis/` mikt op de nieuwste iOS/Swift-versies. De tutor
  is gevraagd eerst het deployment target van het project te bekijken.

## Bronnen en licentie

De bestanden in `references/vakkennis/` komen uit de open-source agent skills van
Paul Hudson (SwiftUI Pro, SwiftData Pro, Swift Concurrency Pro, Swift Testing Pro en
SwiftAgents), MIT-licentie – zie `LICENSE-Paul-Hudson-MIT.txt`. Ze zijn ongewijzigd,
behalve `moderne-swift-regels.md` (rol-instructie verwijderd, Nederlandse kop toegevoegd).
De originele `*-pro`-skills zelf zijn bewust **niet** geïnstalleerd: die zijn gemaakt om
code te schrijven en te verbeteren, en zouden de tutorregels ondergraven.
