# Gedetailleerde Vergelijking: hymnal.json vs hymnal-dutch.json

## Overzicht

| File | Aantal Entries | Genummerde Entries | Ongenummerde Entries |
|------|----------------|-------------------|---------------------|
| hymnal.json | 533 | 533 (100%) | 0 (0%) |
| hymnal-dutch.json | 611 | 78 (13%) | 533 (87%) |
| **Verschil** | **+78** | **-455** | **+533** |

## Eerste 50 Entries - Direct Vergelijk

| Index | hymnal.json num | hymnal-dutch.json num | Match? | Eerste tekstregel (hymnal.json) |
|-------|-----------------|----------------------|--------|--------------------------------|
| 0     | 001             | (leeg)               | ✗      | Prijst de Heer met blijde galmen |
| 1     | 002             | 001                  | ✗      | Grote God, U loven wij |
| 2     | 003             | (leeg)               | ✗      | Buigt, volken, voor Jehova's troon |
| 3     | 004             | (leeg)               | ✗      | Groot is Uw trouw, o God, mijn Vader |
| 4     | 005             | (leeg)               | ✗      | Komt, buigt voor Hem die ons heeft lief |
| 5     | 006             | (leeg)               | ✗      | Komt, buigt en laat ons knielend' huldigen |
| 6     | 007             | (leeg)               | ✗      | Met heel mijn hart, Heer, zal ik U danken |
| 7     | 008             | 006                  | ✗      | Alle glorie zij aan Jezus |
| 8     | 009             | (leeg)               | ✗      | Looft God, laat d' aard' Hem grootmaken |
| 9     | 010             | (leeg)               | ✗      | Wat kan 't ons schelen die 't geloven |
| 10    | 011             | (leeg)               | ✗      | Leer mij, o Heer, Uw heil'ge wegen |
| 11    | 012             | 009                  | ✗      | Dit is de dag, de roem der dagen |
| 12    | 013             | (leeg)               | ✗      | Hebt lief elkander, sprak de Heer |
| 13    | 014             | 010                  | ✗      | Als ik, omringd door tegenspoed |
| 14    | 015             | (leeg)               | ✗      | Hoe groot de diepte zij van zonden |
| 15    | 016             | (leeg)               | ✗      | Opwaarts! opwaarts, aanvaard de roeping |
| 16    | 017             | (leeg)               | ✗      | Zingt voor Jezus, Vredevorst |
| 17    | 018             | (leeg)               | ✗      | Hoor, hoe de zoete klanken zwellen |
| 18    | 019             | (leeg)               | ✗      | Hemelse stemmen, juichende koren |
| 19    | 020             | (leeg)               | ✗      | Wij komen als kind'ren, wij knielen voor U |
| 20    | 021             | (leeg)               | ✗      | Als de morgen komt en vroeg het daglicht daalt |

## Patroon: Waar Verschijnen de Nummers in hymnal-dutch.json?

Alleen de volgende 78 indices hebben een nummer in hymnal-dutch.json:

| Index | Nummer | Verschuiving | Opmerking |
|-------|--------|--------------|-----------|
| 1     | 001    | 0            | Eerste genummerde entry |
| 7     | 006    | -1           | 5 entries overgeslagen |
| 11    | 009    | -2           |  |
| 13    | 010    | -3           |  |
| 30    | 026    | -4           | Grote gap van 16 indices |
| 35    | 030    | -5           |  |
| 37    | 031    | -6           |  |
| 38    | 031    | -7           | Dubbel nummer! |
| 53    | 045    | -8           |  |
| 58    | 049    | -9           |  |
| 66    | 056    | -10          |  |
| 71    | 060    | -11          |  |
| 74    | 062    | -12          |  |
| 84    | 071    | -13          |  |
| 87    | 073    | -14          |  |
| 126   | 111    | -15          | Grote gap van 39 indices |
| ...   | ...    | ...          | ... |
| 605   | 528    | -77          | Laatste genummerde entry |

## Kritieke Bevindingen

### 1. Dubbele Nummers
Er zijn dubbele nummers gevonden in hymnal-dutch.json:
- Index 37 en 38: beide hebben num="031"
- Index 189 en 190: beide hebben num="169"
- Index 192 en 193: beide hebben num="170"

Dit zijn waarschijnlijk de "(vervolg)" entries die een dubbel nummer hebben gekregen.

### 2. Grote Gaps
Er zijn grote gaps tussen genummerde entries:
- Van index 87 (num="073") tot index 126 (num="111") = **39 ongenummerde entries**
- Van index 13 (num="010") tot index 30 (num="026") = **16 ongenummerde entries**

### 3. Specifiek Probleem 518/519

**In hymnal.json:**
| Index | Nummer | Tekst |
|-------|--------|-------|
| 516   | 517    | Een dierbare Heiland is Jezus, mijn Heer |
| 517   | 518    | Welk een omkeer heeft God in mijn leven gewrocht |
| 518   | 519    | Er komen stromen van zegen |
| 519   | 520    | Als verdwijnen zal de duisternis der nacht |

**In hymnal-dutch.json:**
| Index | Nummer | Tekst |
|-------|--------|-------|
| 516   | (leeg) | 1. |
| 517   | (leeg) | 1. |
| 518   | (leeg) | 1. |
| 519   | (leeg) | 1. |

**ALLE vier de entries rond nummer 518 hebben GEEN nummer in hymnal-dutch.json!**

### 4. Laatste Genummerde Entry

**hymnal.json:**
- Index 532: num="533" (laatste entry, correct)

**hymnal-dutch.json:**
- Index 605: num="528" (laatste genummerde entry)
- Index 606-610: num="" (geen nummer, maar entries bestaan wel!)

Dit betekent dat hymnal-dutch.json liederen 529-533 WEL heeft, maar zonder nummer.

## Conclusie per Sectie

### Begin (001-100)
- hymnal.json: Volledig genummerd 001-100
- hymnal-dutch.json: Slechts 9 entries genummerd, rest zonder nummer
- **Impact:** Gebruikers kunnen liederen 002-008 niet vinden op nummer in dutch versie

### Midden (200-400)
- hymnal.json: Volledig genummerd 200-400
- hymnal-dutch.json: Zeer sporadische nummering, meeste entries zonder nummer
- **Impact:** App kan niet betrouwbaar liederen opzoeken

### Einde (500-533)
- hymnal.json: Volledig genummerd 500-533
- hymnal-dutch.json: GEEN ENKELE entry in dit bereik heeft een nummer
- **Impact:** Liederen 500-533 zijn niet vindbaar in de dutch versie

## Aanbeveling

**OPTIE A: Re-genereer hymnal-dutch.json**
1. Fix het convert.py script
2. Voeg logica toe voor "(vervolg)" entries
3. Genereer opnieuw vanuit hymnal.txt
4. Valideer dat er 533 entries zijn met correcte nummering

**OPTIE B: Synchroniseer nummering**
1. Kopieer de "num" velden van hymnal.json naar hymnal-dutch.json
2. Verwijder de 78 extra entries (waarschijnlijk duplicaten door "(vervolg)")
3. Valideer tekstuele inhoud komt overeen

**OPTIE C: Gebruik alleen hymnal.json**
1. Hernoem hymnal.json naar hymnal-dutch.json
2. Archiveer de oude hymnal-dutch.json
3. Update alle referenties

**AANBEVELING: Start met OPTIE A** - dit geeft de meest betrouwbare en traceerbare oplossing.
