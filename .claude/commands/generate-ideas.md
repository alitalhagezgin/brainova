---
description: "Generate ideas with selected roles and an optional hybrid round. / Kullanıcının seçtiği üreticilerle fikir ve isteğe bağlı hibrit üretir."
argument-hint: "<slug>"
---

<!-- Üretilmiştir: python scripts/build_adapters.py. Ortak kaynağı düzenleyin. -->

Request: `generate-ideas $ARGUMENTS` (shared workflow: `fikir-uret`). Read `brainova/language.md`, `brainova/kurallar.md` and `brainova/formatlar.md`, then `brainova/akislar/fikir-uret.md`. Use the saved workspace language; for a new workspace follow the user’s explicit preference or request language. An English command name alone does not change an existing workspace language. Parse arguments as user input; never interpolate them directly into shell code.
