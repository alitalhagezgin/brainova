---
description: "Compare options and record the user’s choice, including an existing idea. / Fikirleri karşılaştırır; kullanıcının havuzdan veya dışarıdan seçimini kaydeder."
argument-hint: "<slug>"
---

<!-- Üretilmiştir: python scripts/build_adapters.py. Ortak kaynağı düzenleyin. -->

Request: `compare-ideas $ARGUMENTS` (shared workflow: `fikir-ele`). Read `brainova/language.md`, `brainova/kurallar.md` and `brainova/formatlar.md`, then `brainova/akislar/fikir-ele.md`. Use the saved workspace language; for a new workspace follow the user’s explicit preference or request language. An English command name alone does not change an existing workspace language. Parse arguments as user input; never interpolate them directly into shell code.
