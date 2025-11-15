#!/usr/bin/env python3
"""
Script om de nummering te vergelijken tussen hymnal.json en hymnal-dutch.json
en te identificeren waar de mismatch begint.
"""
import json

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def main():
    print("=" * 80)
    print("VERGELIJKING VAN NUMMERING: hymnal.json vs hymnal-dutch.json")
    print("=" * 80)
    print()

    # Laad beide bestanden
    hymnal = load_json('/home/user/hymnal/hymnal.json')
    hymnal_dutch = load_json('/home/user/hymnal/hymnal-dutch.json')

    hymns = hymnal['hymns']
    hymns_dutch = hymnal_dutch['hymns']

    print(f"Aantal entries in hymnal.json: {len(hymns)}")
    print(f"Aantal entries in hymnal-dutch.json: {len(hymns_dutch)}")
    print()

    # Verzamel alle nummers
    numbers_original = []
    numbers_dutch = []

    for i, hymn in enumerate(hymns):
        num = hymn.get('num', '')
        numbers_original.append((i, num))

    for i, hymn in enumerate(hymns_dutch):
        num = hymn.get('num', '')
        numbers_dutch.append((i, num))

    print("=" * 80)
    print("EERSTE 20 ENTRIES - VERGELIJKING")
    print("=" * 80)
    print(f"{'Index':<8} {'hymnal.json':<15} {'hymnal-dutch.json':<15} {'Match?':<10}")
    print("-" * 80)

    for i in range(min(20, len(hymns), len(hymns_dutch))):
        orig_num = numbers_original[i][1]
        dutch_num = numbers_dutch[i][1]
        match = "✓" if orig_num == dutch_num else "✗"
        print(f"{i:<8} {orig_num:<15} {dutch_num:<15} {match:<10}")

    print()
    print("=" * 80)
    print("MISMATCHES GEVONDEN")
    print("=" * 80)

    mismatches = []
    for i in range(min(len(hymns), len(hymns_dutch))):
        orig_num = hymns[i].get('num', '')
        dutch_num = hymns_dutch[i].get('num', '')

        if orig_num != dutch_num:
            mismatches.append({
                'index': i,
                'original': orig_num,
                'dutch': dutch_num,
                'orig_text': hymns[i]['stanzas']['verses'][0][0][:50] if hymns[i]['stanzas']['verses'] and hymns[i]['stanzas']['verses'][0] else '',
                'dutch_text': hymns_dutch[i]['stanzas']['verses'][0][0] if hymns_dutch[i]['stanzas']['verses'] and len(hymns_dutch[i]['stanzas']['verses'][0]) > 0 else ''
            })

    print(f"Totaal aantal mismatches: {len(mismatches)}")
    print()

    if mismatches:
        print("Eerste 30 mismatches:")
        print(f"{'Index':<8} {'hymnal.json':<15} {'hymnal-dutch.json':<15}")
        print("-" * 80)
        for mm in mismatches[:30]:
            print(f"{mm['index']:<8} {mm['original']:<15} {mm['dutch']:<15}")

    print()
    print("=" * 80)
    print("SPECIFIEKE CHECK: Index 517-520 (Nummer 518/519 probleem)")
    print("=" * 80)

    for i in range(515, min(525, len(hymns), len(hymns_dutch))):
        orig_num = hymns[i].get('num', '')
        dutch_num = hymns_dutch[i].get('num', '')
        match = "✓" if orig_num == dutch_num else "✗ MISMATCH"

        print(f"\nIndex {i}:")
        print(f"  hymnal.json:       num='{orig_num}'")
        print(f"  hymnal-dutch.json: num='{dutch_num}' {match}")

        # Toon eerste regel tekst
        if hymns[i]['stanzas']['verses'] and hymns[i]['stanzas']['verses'][0]:
            print(f"  Original text: {hymns[i]['stanzas']['verses'][0][0][:60]}")
        if hymns_dutch[i]['stanzas']['verses']:
            dutch_first = None
            for verse_line in hymns_dutch[i]['stanzas']['verses']:
                if verse_line and len(verse_line) > 0 and verse_line[0].strip():
                    dutch_first = verse_line[0]
                    break
            if dutch_first:
                print(f"  Dutch text:    {dutch_first[:60]}")

    print()
    print("=" * 80)
    print("ANALYSE: Waar begint de verschuiving?")
    print("=" * 80)

    # Zoek het eerste punt waar de nummering niet meer overeenkomt
    first_mismatch_idx = None
    for i in range(min(len(hymns), len(hymns_dutch))):
        orig_num = hymns[i].get('num', '')
        dutch_num = hymns_dutch[i].get('num', '')

        if orig_num != dutch_num:
            first_mismatch_idx = i
            break

    if first_mismatch_idx is not None:
        print(f"Eerste mismatch gevonden op index: {first_mismatch_idx}")
        print(f"  hymnal.json heeft: {hymns[first_mismatch_idx].get('num', '')}")
        print(f"  hymnal-dutch.json heeft: {hymns_dutch[first_mismatch_idx].get('num', '')}")
        print()
        print("Context rondom eerste mismatch:")
        for i in range(max(0, first_mismatch_idx - 3), min(len(hymns), first_mismatch_idx + 4)):
            orig = hymns[i].get('num', '')
            dutch = hymns_dutch[i].get('num', '')
            match = "=" if orig == dutch else "≠"
            print(f"  Index {i}: {orig} {match} {dutch}")

if __name__ == "__main__":
    main()
