#!/usr/bin/env python3
"""Fetch the official SRD 5.2 corpus into static JSON files for GitHub Pages.

The API is public and rate-limited. This script deliberately makes one detail
request at a time with a 1.05 second pause, so a full refresh takes ~18 minutes.
"""
import json, os, time, urllib.request, urllib.error
from pathlib import Path

BASE = 'https://apisearch.thedmstoolkit.com/api/2024'
OUT = Path('data')
RESOURCES = {
    'classes': 'class', 'species': 'species', 'backgrounds': 'background',
    'feats': 'feat', 'spells': 'spell', 'items': 'item', 'monsters': 'monster'
}
DELAY = float(os.environ.get('SRD_REQUEST_DELAY', '1.05'))


def get_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'CharacterVault-SRD-static-builder/1.0', 'Accept': 'application/json'})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=40) as response:
                return json.loads(response.read().decode('utf-8'))
        except urllib.error.HTTPError as exc:
            if exc.code == 429:
                wait = int(exc.headers.get('Retry-After', '60'))
                print(f'Rate limited; waiting {wait}s', flush=True)
                time.sleep(wait)
            elif exc.code >= 500 and attempt < 4:
                time.sleep(5 * (attempt + 1))
            else:
                raise
        except Exception:
            if attempt == 4:
                raise
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f'Failed to fetch {url}')


def main():
    OUT.mkdir(exist_ok=True)
    manifest = {
        'dataset': 'D&D 2024 System Reference Document 5.2',
        'version': 'SRD 5.2',
        'provider': "The DM's Toolkit public API",
        'api': BASE,
        'license': 'CC BY 4.0',
        'attribution': 'This work includes material from the System Reference Document 5.2 (SRD 5.2) by Wizards of the Coast LLC, licensed under CC BY 4.0.',
        'sourceUrl': 'https://www.dndbeyond.com/srd',
        'generatedAt': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'counts': {}
    }
    total = 0
    for resource, kind in RESOURCES.items():
        listing = get_json(f'{BASE}/{resource}')
        entries = listing.get('data', [])
        records = []
        print(f'{resource}: {len(entries)} entries', flush=True)
        for index, entry in enumerate(entries, 1):
            slug = entry.get('slug')
            if not slug:
                continue
            payload = get_json(f'{BASE}/{resource}/{urllib.parse.quote(slug, safe="")}')
            raw = payload.get('data', payload)
            records.append({
                'id': f'srd-{resource}-{slug}', 'type': kind,
                'name': raw.get('name') or entry.get('name') or slug,
                'slug': raw.get('slug') or slug,
                'description': raw.get('description_md') or raw.get('description') or '',
                'level': raw.get('level') or (raw.get('properties') or {}).get('level'),
                'school': raw.get('school') or (raw.get('properties') or {}).get('school'),
                'source': raw.get('source') or 'SRD 5.2',
                'book': raw.get('book') or 'System Reference Document 5.2',
                'publisher': raw.get('publisher') or 'Wizards of the Coast',
                'properties': raw.get('properties') or {},
                'raw': raw
            })
            if total + index < 986:
                time.sleep(DELAY)
            if index % 50 == 0:
                print(f'  {resource}: {index}/{len(entries)}', flush=True)
        target = OUT / f'{resource}.json'
        target.write_text(json.dumps(records, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        manifest['counts'][kind] = len(records)
        total += len(records)
        print(f'Wrote {target} ({len(records)} records)', flush=True)
    manifest['totalRecords'] = total
    (OUT / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'Complete: {total} SRD records', flush=True)


if __name__ == '__main__':
    import urllib.parse
    main()
