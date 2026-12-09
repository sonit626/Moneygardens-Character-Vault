# Character Vault — D&D 2024

A personal, local-first D&D 2024 character manager designed for GitHub Pages.

## Upload this project to GitHub

The ZIP is laid out so its contents belong directly in the repository root. Keep the hidden `.github` directory; it contains the **Build SRD data** workflow.

1. On GitHub, create an empty repository named `character-vault-2024`. Do not add a README, license, or `.gitignore`.
2. Install and open GitHub Desktop, sign in, and choose **File → Clone repository**. Clone `character-vault-2024` to your computer.
3. Extract this ZIP. Copy all of its contents, including the hidden `.github` directory, into the cloned `character-vault-2024` folder. `index.html` and `.github` must be directly inside that folder.
4. In GitHub Desktop, review the changed files, enter a summary such as `Add Character Vault`, click **Commit to main**, then click **Push origin**.
5. On GitHub, open **Actions**. The **Build SRD data** workflow should appear. Open it and choose **Run workflow**. Wait for it to finish; its first complete data fetch can take around 18–25 minutes.
6. Open **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/(root)`, then save.

Expected repository-root entries include:

```text
.github/workflows/build-srd-data.yml
index.html
manifest.webmanifest
scripts/build_srd.py
sw.js
README.md
data/README.md
```

If **Build SRD data** is missing from Actions, check that the repository's Code view shows `.github/workflows/build-srd-data.yml` at exactly that path and that the file is on the default branch. Uploading through a browser file picker can omit hidden `.github` files; GitHub Desktop preserves them.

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
