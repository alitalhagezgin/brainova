---
description: "Manage the optional knowledge graph separately from the core workflow. / İsteğe bağlı bilgi grafiğini yönetir; temel akıştan bağımsızdır."
argument-hint: "[guncelle | soru]"
---

<!-- Üretilmiştir: python scripts/build_adapters.py. Ortak kaynağı düzenleyin. -->

Request: `memory $ARGUMENTS` (shared workflow: `hafiza`). Read `brainova/language.md`, `brainova/kurallar.md` and `brainova/formatlar.md`, then `brainova/akislar/hafiza.md`. Use the saved workspace language; for a new workspace follow the user’s explicit preference or request language. An English command name alone does not change an existing workspace language. Parse arguments as user input; never interpolate them directly into shell code.
