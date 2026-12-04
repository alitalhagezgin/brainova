# Languages and translation contributions

[Türkçe](../diller.md) · [English home](../../README.en.md)

## What is localized

Turkish (`tr`) and English (`en`) include workspace templates, readable state output,
next-step/error messages and user documentation. The assistant writes the brief, idea
cards, reports, synthesis and presentation in the workspace language. English requests
and English command aliases route to the same shared workflows as Turkish requests.

The shared role/workflow source is maintained in Turkish. Instructions are not copied
into separate language-specific role engines. Tool entry descriptions are bilingual,
and the [shared language policy](../../brainova/language.md) explicitly governs output.

## Stable machine information

Paths, IDs, JSON keys and stage codes do not change language. New reports use stable
`Input`, `Input SHA256`, `Round`, `Date`, `Verdict` and `Score` metadata. `Verdict` is
`strong`, `conditional` or `weak`; visible report prose/headings can be localized freely.
Legacy Turkish metadata and decision/score sections remain readable without migration.

Changing language must not invalidate an otherwise current report, change the approved
brief's hash or overwrite existing work. Historical decisions retain their original text.
English route names `discover`, `existing-idea`, `presentation` map to the unchanged state
IDs `kesif`, `fikrim-var`, `sunum`.

## Add another packaged language

1. Add `brainova/locales/<code>.json` with the same message keys and format placeholders
   as the existing packs. Use an appropriate short base language code.
2. Add `brainova/sablonlar/<code>/00-yonelim.md` and `00-ekip.md`; keep the
   `BRAINOVA_TEMPLATE` marker until the assistant records real answers.
3. Add a quickstart and language links. Keep filenames/IDs and report metadata stable.
4. Extend the shared language policy's declared support and add continuation tests in
   that language. Include an explicitly fictional example where useful.
5. Run the repository checks and report any actual live model testing separately.

Do not translate user work as part of adding a language. Do not claim new language
support solely because a model can translate a paragraph. Workflow/state behavior must
also remain valid. See [contribution checks](../../CONTRIBUTING.en.md).

Only Turkish and English are packaged in this version. The language registry discovers
installed packs, but a new pack still needs documentation, policy and tests before release.
