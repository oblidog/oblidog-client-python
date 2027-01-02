## v0.4.1 (2027-01-02)

### Fix

- **category-data**: accept schema proposals from Ledger v0.27.0 without an integration ID and expose the submitting integration ID when provided by Ledger v0.28.x (#92).

## v0.4.0 (2026-12-27)

### Feat

- **category-data**: expose schema registration and proposals (#89)

## v0.3.0 (2026-11-22)

### Feat

- expose payment execution in the public client API (#79)

## v0.2.1 (2026-10-17)

### Fix

- update client for Ledger v0.20.2 error responses (#63)

## v0.2.0 (2026-09-18)

### Feat

- expose component upsert result(#52)

## v0.1.3 (2026-09-16)

### Refactor

- add resilient transport handling and retries (#50)

## v0.1.2 (2026-09-12)

### Refactor

- update client from ledger v0.12.4 (#47)

## v0.1.1 (2026-09-11)

### Fix

- resolve release lockfile online (#43)
- support prerelease package releases (#39)
- read nested integration revision (#37)

## v0.1.0 (2026-09-11)

### Feat

- update client from ledger v0.12.3 (#34)
- add integration health reporting client (#28)
- expose category data and obligation components (#11)
- add high-level Findog SDK facade (#4)

### Fix

- enable GitHub Pages deployment (#35)
- restore green CI for client tests (#6)
- **ci**: support legacy OpenAPI asset name

### Refactor

- rename SDK namespace to Oblidog (#23)
