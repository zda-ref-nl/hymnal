#!/usr/bin/env python3
"""
Diepere analyse van het nummeringsprobleem
"""
import json

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def main():
    hymnal = load_json('/home/user/hymnal/hymnal.json')
    hymnal_dutch = load_json('/home/user/hymnal/hymnal-dutch.json')

    hymns = hymnal['hymns']
    hymns_dutch = hymnal_dutch['hymns']

    print("=" * 80)
    print("ANALYSE VAN GENUMMERDE ENTRIES IN HYMNAL-DUTCH.JSON")
    print("=" * 80)
    print()

    # Verzamel alle genummerde entries uit hymnal-dutch.json
    numbered_entries = []
    empty_entries = []

    for i, hymn in enumerate(hymns_dutch):
        num = hymn.get('num', '').strip()
        if num:
            numbered_entries.append((i, num))
        else:
            empty_entries.append(i)

    print(f"Totaal entries in hymnal-dutch.json: {len(hymns_dutch)}")
    print(f"Entries MET nummer: {len(numbered_entries)}")
    print(f"Entries ZONDER nummer: {len(empty_entries)}")
    print()

    print("=" * 80)
    print("ALLE GENUMMERDE ENTRIES IN HYMNAL-DUTCH.JSON")
    print("=" * 80)
    print(f"{'Index':<8} {'Nummer':<10} {'Verwacht':<10} {'Verschil':<10} {'Eerste tekstlijn':<50}")
    print("-" * 80)

    for idx, num in numbered_entries[:50]:  # Eerste 50
        expected_num = f"{idx+1:03d}"
        diff = int(num) - idx if num.isdigit() else "?"

        # Haal eerste tekstlijn op
        first_line = ""
        if hymns_dutch[idx]['stanzas']['verses']:
            for verse_line in hymns_dutch[idx]['stanzas']['verses']:
                if verse_line and len(verse_line) > 0:
                    text = verse_line[0].strip()
                    if text and not text.startswith(('1.', '2.', '3.', '4.')):
                        first_line = text[:45]
                        break

        print(f"{idx:<8} {num:<10} {expected_num:<10} {diff:<10} {first_line:<50}")

    if len(numbered_entries) > 50:
        print(f"\n... en nog {len(numbered_entries) - 50} genummerde entries")

    print()
    print("=" * 80)
    print("PATROON ANALYSE: Verschil tussen index en nummer")
    print("=" * 80)

    # Analyseer het patroon van verschuiving
    shifts = {}
    for idx, num in numbered_entries:
        if num.isdigit():
            shift = int(num) - idx
            if shift not in shifts:
                shifts[shift] = []
            shifts[shift].append((idx, num))

    print("\nVerschuivingen gevonden:")
    for shift in sorted(shifts.keys()):
        count = len(shifts[shift])
        print(f"  Verschuiving {shift:+3d}: {count:3d} entries (bijv. index {shifts[shift][0][0]} -> nummer {shifts[shift][0][1]})")

    print()
    print("=" * 80)
    print("TEKSTUELE VERGELIJKING: Zoek overeenkomende teksten")
    print("=" * 80)

    # Probeer te matchen op basis van tekstuele inhoud
    def get_first_real_text(hymn):
        """Haal de eerste echte tekstlijn op (geen nummer indicatoren)"""
        if not hymn['stanzas']['verses']:
            return ""

        for verse_line in hymn['stanzas']['verses']:
            if verse_line and len(verse_line) > 0:
                text = verse_line[0].strip()
                if text and len(text) > 5 and not text.startswith(('1.', '2.', '3.', '4.', '1 ', '2 ')):
                    return text.lower().replace(' ', '')[:30]
        return ""

    # Maak een mapping van tekst -> hymnal.json nummer
    text_to_original_num = {}
    for i, hymn in enumerate(hymns):
        text = get_first_real_text(hymn)
        if text:
            text_to_original_num[text] = hymn.get('num', '')

    # Probeer nummers te matchen in hymnal-dutch.json op basis van tekst
    print("\nPoging om te matchen op basis van tekstinhoud (eerste 20 genummerde entries):")
    print(f"{'Dutch Index':<12} {'Dutch Num':<12} {'Match Num':<12} {'Status':<15}")
    print("-" * 80)

    matches = 0
    mismatches = 0

    for idx, dutch_num in numbered_entries[:20]:
        dutch_text = get_first_real_text(hymns_dutch[idx])

        if dutch_text in text_to_original_num:
            matched_num = text_to_original_num[dutch_text]
            status = "✓ MATCH" if matched_num == dutch_num else "✗ MISMATCH"
            if matched_num == dutch_num:
                matches += 1
            else:
                mismatches += 1
            print(f"{idx:<12} {dutch_num:<12} {matched_num:<12} {status:<15}")
        else:
            print(f"{idx:<12} {dutch_num:<12} {'NOT FOUND':<12} {'✗ NO MATCH':<15}")
            mismatches += 1

    print()
    print(f"Matches: {matches}, Mismatches: {mismatches}")

    print()
    print("=" * 80)
    print("SPECIFIEKE ANALYSE: Nummer 518/519 probleem")
    print("=" * 80)

    # Zoek waar nummer 518 en 519 zijn in beide bestanden
    print("\nIn hymnal.json:")
    for i, hymn in enumerate(hymns):
        if hymn.get('num') in ['518', '519', '520']:
            text = get_first_real_text(hymn)
            print(f"  Index {i}: nummer {hymn.get('num')} - {hymns[i]['stanzas']['verses'][0][0][:60] if hymns[i]['stanzas']['verses'] and hymns[i]['stanzas']['verses'][0] else ''}")

    print("\nIn hymnal-dutch.json:")
    # Zoek entries met nummer 518, 519
    for i, hymn in enumerate(hymns_dutch):
        num = hymn.get('num', '').strip()
        if num in ['518', '519', '520']:
            first_line = ""
            if hymn['stanzas']['verses']:
                for verse_line in hymn['stanzas']['verses']:
                    if verse_line and len(verse_line) > 0:
                        text = verse_line[0].strip()
                        if text and not text.startswith(('1.', '2.', '3.')):
                            first_line = text[:60]
                            break
            print(f"  Index {i}: nummer {num} - {first_line}")

if __name__ == "__main__":
    main()
