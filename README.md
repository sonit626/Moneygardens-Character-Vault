# Character Vault — D&D 2024

A personal, local-first D&D 2024 character manager designed for GitHub Pages.

## Publish on GitHub Pages

1. Create a GitHub repository and upload the complete contents of this folder (including `.github/`, `scripts/`, and `data/`).
2. In GitHub, open **Actions** → **Build SRD data** → **Run workflow**. This fetches the SRD 5.2 reference records and commits them as static JSON files under `data/`.
3. The first full dataset build takes approximately 18–25 minutes because the public API is rate-limited. Let the workflow finish successfully.
4. Open repository **Settings → Pages** and publish from the `main` branch, root folder.
5. Open the published URL. Character Vault loads the static JSON data from the repository. Add it to your phone's home screen if desired.

The workflow can be run manually after changes to the upstream data. It needs repository Actions write permission (the workflow uses `GITHUB_TOKEN` to commit generated files).

## Data architecture

- `data/*.json`: shared, static SRD reference data committed to GitHub. It is fetched by GitHub Actions, not downloaded separately by every user.
- Browser local storage: only personal characters, campaigns, custom imports and settings.
- Service worker: caches the app shell and static SRD files for offline use after the first successful load.
- `scripts/build_srd.py`: retrieves the seven SRD 5.2 resources from The DM's Toolkit public API and writes category JSON files plus `data/manifest.json`.

## Current character engine

- Four-step character creation flow: identity, ability scores, proficiencies, and equipment/details
- Class-specific saving throws and skill proficiency options/counts for the 2024 core classes; armor, shield, and weapon selectors are filtered by class proficiency
- Standard-array validation and 27-point point-buy validation
- Subclass selector restricted to subclass names found inside the selected class record
- Background ability-score increases: choose +2/+1 or +1/+1/+1 from the selected 2024 background's allowed abilities; bonuses are stored separately and applied to final ability scores
- Background origin feat mapping for the 2024 SRD backgrounds, plus background skill/tool/language grants where identifiable in the imported record
- Species and background feature/trait extraction from their own SRD records, displayed on the character sheet and included in the character feature list
- Initial hit points calculated from class Hit Die, Constitution, and average progression (including selected background Constitution increase)
- Class and selected-subclass feature/choice extraction for the selected level, where the source record contains structured progression data
- Level-up choice prompts use only the selected class and selected subclass records; no options from unrelated classes are mixed in
- Automatic ability modifiers, proficiency bonus, initiative, armor class from armor/shield selections, class-based weapon attack/damage modifiers, skill/save modifiers, passive Perception, spell save DC, and spell attack modifier
- Multiple characters and campaigns, searchable SRD reference library, custom JSON imports, character backup/restore, and print-to-PDF

The data adapter is deliberately conservative: if a source record does not expose a structured feature or choice, the app does not invent one. Background ability-score choices and SRD origin-feat mappings are handled; species/background traits and proficiency grants are extracted where present in the source records. Class and selected-subclass progression is kept separate and only matching subclass features/choices are offered. This is not yet a full rules interpreter: some conditional subclass mechanics, spell-slot/preparation rules, multiclassing, weapon mastery, and effects that require tracking resources or combat states still need rule-specific implementation and testing against the completed repository dataset.

## Licensing and attribution

The dataset builder fetches the SRD 5.2 namespace only. The SRD 5.2 is licensed under CC BY 4.0. The attribution is shown in the app and stored in `data/manifest.json`. This is not a copy of the complete paid 2024 Player's Handbook, Dungeon Master's Guide or Monster Manual.

API documentation: https://apisearch.thedmstoolkit.com/
Official SRD: https://www.dndbeyond.com/srd
CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
