---
description: "Start or continue a competition; establish the user’s route and seek brief/rubric approval. / Yarışmayı ve kullanıcının başlangıç yolunu tanımlar; brief ve rubriği onaya sunar."
argument-hint: "[slug]"
---

<!-- Üretilmiştir: python scripts/build_adapters.py. Ortak kaynağı düzenleyin. -->

Request: `start-competition $ARGUMENTS` (shared workflow: `yarisma-baslat`). Read `brainova/language.md`, `brainova/kurallar.md` and `brainova/formatlar.md`, then `brainova/akislar/yarisma-baslat.md`. Use the saved workspace language; for a new workspace follow the user’s explicit preference or request language. An English command name alone does not change an existing workspace language. Parse arguments as user input; never interpolate them directly into shell code.
