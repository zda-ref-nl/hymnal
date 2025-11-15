# Analyse van Nummering Mismatch tussen JSON Files

**Datum:** 15 november 2025
**Branch:** claude/fix-json-numbering-mismatch-01PngXsjydJygrMcqat66ibV

## Samenvatting van het Probleem

De gebruiker meldt dat er een nummering mismatch is tussen de JSON files en het fysieke boek, waarbij **nummer 518 eigenlijk 519 zou moeten zijn**. Dit wijst op een verschuiving in de nummering waarbij ergens een lied wordt overgeslagen.

## Bevindingen

### 1. Structuur van de Bestanden

#### hymnal.json (CORRECT)
- **Totaal aantal entries:** 533
- **Nummering:** Sequentieel van 001 tot 533
- **Status:** Alle entries hebben een correct nummer
- **Bron:** Gegenereerd uit `hymnal.txt` via `convert.py`

#### hymnal-dutch.json (PROBLEEM)
- **Totaal aantal entries:** 611 (78 meer dan hymnal.json!)
- **Entries MET nummer:** 78
- **Entries ZONDER nummer:** 533 (86.9%)
- **Probleem:** Meeste entries missen een nummer veld (num="")

#### hymnal.txt (BRON)
- **Totaal:** 9878 regels
- **Nummering:** Correcte LIED headers van 001 tot 533
- **Speciale entries:** Bevat "(vervolg)" headers voor liederen die over meerdere pagina's lopen

### 2. Specifieke Analyse: Nummer 518/519 Probleem

#### In hymnal.txt (CORRECTE BRON):
```
Regel 9571: LIED 518
  - "Welk een omkeer heeft God in mijn leven gewrocht..."

Regel 9593: LIED 519
  - "Er komen stromen van zegen, dat heeft Gods woord ons beloofd..."

Regel 9630: LIED 520
  - "Als verdwijnen zal de duisternis der nacht..."
```

#### In hymnal.json (CORRECT):
```
Index 517: num="518" - "Welk een omkeer heeft God in mijn leven gewrocht..."
Index 518: num="519" - "Er komen stromen van zegen..."
Index 519: num="520" - "Als verdwijnen zal de duisternis der nacht..."
```
**Status:** ✓ Correct genummerd volgens het bronbestand

#### In hymnal-dutch.json (PROBLEEM):
```
Index 517: num="" - (geen nummer)
Index 518: num="" - (geen nummer)
Index 519: num="" - (geen nummer)
```
**Status:** ✗ GEEN nummering aanwezig voor deze liederen!

### 3. Patroon van de Mismatch

#### Verschuiving in hymnal-dutch.json:
De entries die WEL een nummer hebben in hymnal-dutch.json tonen een progressieve verschuiving:

| Index | Nummer | Verwacht | Verschuiving |
|-------|--------|----------|--------------|
| 1     | 001    | 002      | 0            |
| 7     | 006    | 008      | -1           |
| 11    | 009    | 012      | -2           |
| 13    | 010    | 014      | -3           |
| 30    | 026    | 031      | -4           |
| ...   | ...    | ...      | ...          |
| 605   | 528    | 682      | -77          |

De verschuiving loopt op van 0 tot -77, wat betekent dat er **78 extra entries** zijn die de nummering verstoren.

### 4. Oorzaak van het Probleem

#### Hypothese 1: "(vervolg)" entries
In `hymnal.txt` zijn er liederen met "(vervolg)" headers:
```
LIED 001
LIED 001 (vervolg)
LIED 260 (vervolg)
LIED 280
LIED 288 (vervolg)
etc.
```

Totaal gevonden "(vervolg)" entries: **78**
Dit komt EXACT overeen met het aantal extra entries in hymnal-dutch.json!

#### Hypothese 2: Convert.py Bug
Het `convert.py` script heeft een bug op regel 22-24:
```python
num_match = re.search(r"\bLIED\s+(\d+)", lines[0], re.IGNORECASE)
num = num_match.group(1) if num_match else ""
num = re.sub(r"\bLIED\s+\d+", "", lines[0], flags=re.IGNORECASE).strip()  # ← BUG!
```

Regel 24 overschrijft de `num` variabele die net correct was ingesteld in regel 23. Dit zorgt ervoor dat:
- Correcte nummers worden overschreven met de resterende tekst na "LIED \d+"
- Bij "LIED 518" wordt num niet "518" maar de titel (indien aanwezig)

#### Hypothese 3: Verschillende Conversie Methoden
- `hymnal.json` is correct gegenereerd uit `hymnal.txt` via een werkende versie van `convert.py`
- `hymnal-dutch.json` is mogelijk gegenereerd uit `hymnal.doc` (MS Word bestand) via een ander proces (mogelijk OCR of PDF extractie)
- De verschillende generatie methodes hebben geleid tot verschillende structuren

### 5. Tekstuele Vergelijking

Poging om entries te matchen op basis van tekstinhoud tussen beide files:
- **Matches:** 0
- **Mismatches:** 20 (van de eerste 20 geteste entries)

Dit betekent dat de teksten tussen beide files niet goed overeenkomen, wat erop wijst dat ze uit verschillende bronnen komen of anders zijn verwerkt.

## Conclusie

### Hoofdprobleem:
**hymnal-dutch.json heeft 78 extra entries (totaal 611) die geen nummer hebben, waardoor de nummering niet overeenkomt met het fysieke boek (dat 533 liederen heeft zoals hymnal.json).**

### Specifiek Probleem 518/519:
In `hymnal-dutch.json` hebben de entries op index 517, 518, 519 GEEN nummer, terwijl ze in het correcte bestand `hymnal.json` (en in het bronbestand `hymnal.txt`) wel correct genummerd zijn als 518, 519, 520.

### Root Cause:
1. **Primaire oorzaak:** hymnal-dutch.json is waarschijnlijk gegenereerd via een ander proces (mogelijk OCR van PDF/Word document) dat de nummering niet goed heeft geëxtraheerd
2. **Secundaire oorzaak:** De 78 extra entries komen waarschijnlijk van "(vervolg)" pagina's die als aparte liederen zijn geïnterpreteerd
3. **Bug in convert.py:** Het huidige convert.py script heeft een bug die nummers incorrect verwerkt

## Aanbevolen Oplossing

### Optie 1: Re-genereer hymnal-dutch.json vanuit hymnal.txt
- Gebruik het correcte bronbestand `hymnal.txt`
- Fix de bug in `convert.py` (regel 24)
- Voeg logica toe om "(vervolg)" entries correct samen te voegen met hun hoofd-lied

### Optie 2: Corrigeer hymnal-dutch.json door nummering te kopiëren
- Gebruik `hymnal.json` als referentie voor de correcte nummering
- Match entries op basis van tekstinhoud
- Voeg ontbrekende nummers toe aan `hymnal-dutch.json`
- Verwijder of merge de 78 extra entries

### Optie 3: Volledig vervangen
- Gebruik `hymnal.json` als de definitieve versie
- Verwijder of archiveer `hymnal-dutch.json`

## Volgende Stappen

1. ✅ Analyse voltooid en gedocumenteerd
2. ⏳ Beslissen welke oplossing te implementeren
3. ⏳ Implementeer de gekozen oplossing
4. ⏳ Valideer dat alle 533 liederen correct genummerd zijn
5. ⏳ Test met het fysieke boek of PDF
6. ⏳ Commit en push de wijzigingen

## Aanvullende Opmerkingen

- De naam "hymnal-dutch.json" suggereert dat het een Nederlandse versie is, maar beide files hebben `"lang": "nl"` en lijken dezelfde taal te zijn
- Het is onduidelijk waarom er twee verschillende JSON files zijn
- Er zijn geen gescande image files in het project gevonden om direct te vergelijken
