# Cache layout

<!-- agent-hint
covers: cache folders, languages, the files of one model, when Padatious reuses a model
source: intent_cache*/, gen_cache.py; OpenVoiceOS/ovos-padatious-pipeline-plugin@1.4.3:ovos_padatious/training_manager.py, intent.py, simple_intent.py, opm.py; the same repository@1.6.0a1:ovos_padatious/opm.py, @2.0.1a1:ovos_padatious/opm.py, @2.0.5a1:ovos_padatious/training_manager.py
generated: no
verify: python3 docs/check_examples.py
see: use-the-cache.md, build-the-cache.md
-->

This page lists what the repository holds and tells you when Padatious reuses a model.

## Folders

Each folder is for one set of the three Padatious settings.

| Folder | `domain_engine` | `stem` | `cast_to_ascii` | Languages |
|---|---|---|---|---|
| `intent_cache` | `false` | `false` | `false` | 12 |
| `intent_cache_domain` | `true` | `false` | `false` | 12 |
| `intent_cache_stemmer` | `false` | `true` | `false` | 12 |
| `intent_cache_domain_stemmer` | `true` | `true` | `false` | 12 |
| `intent_cache_normalized` | `false` | `false` | `true` | 12 |
| `intent_cache_domain_normalized` | `true` | `false` | `true` | 12 |
| `intent_cache_stemmer_normalized` | `false` | `true` | `true` | 12 |
| `intent_cache_domain_stemmer_normalized` | `true` | `true` | `true` | 4 |

Each folder holds one subfolder for each language that it has models for. The subfolder name is the language tag.

## Languages

Padatious reads only the subfolders that have the same tag as a language of your configuration. For example, an `es-CO` device does not use the `es-ES` models. The Basque subfolder is `eu`, so a configuration with `eu-ES` does not read it.

| Language | Folders with models |
|---|---|
| pt-PT | 7 of 8 |
| pt-BR | 7 of 8 |
| es-CO | 0 of 8 |
| fr-FR | 7 of 8 |
| it-IT | 7 of 8 |
| de-DE | 7 of 8 |
| nl-NL | 7 of 8 |
| da-DK | 7 of 8 |
| kab | 0 of 8 |
| hi-IN | 0 of 8 |
| bn-IN | 0 of 8 |
| mwr | 0 of 8 |
| ca-ES | 8 of 8 |
| en-US | 7 of 8 |
| es-ES | 8 of 8 |
| eu | 8 of 8 |
| gl-ES | 8 of 8 |

The folder `intent_cache_domain_stemmer_normalized` has models only for `ca-ES`, `es-ES`, `eu` and `gl-ES`.

## Files of one model

The name of a model is usually the skill identifier and the intent file, for example `ovos-skill-alerts.openvoiceos:missed_alerts.intent`. Some names have no skill identifier. The folders also hold models under two identifiers of one skill, for example `skill-ovos-date-time.openvoiceos` and `ovos-skill-date-time.openvoiceos`.

| File | Content |
|---|---|
| `<name>.hash` | A hash of the training data |
| `<name>.intent.net` | The neural network, in the FANN text format |
| `<name>.intent.ids` | The words that are the inputs of the network |
| `<name>.pos` | The list of slots of the intent |
| `<name>.pos.<slot>.<l or r>.net` | The network for the left or right edge of a slot |
| `<name>.pos.<slot>.<l or r>.ids` | The words for that network |

With `domain_engine`, a folder also has one model for each skill. Padatious uses it to choose the skill.

## When Padatious reuses a model

A 1.4 release computes a hash from the sorted training lines of the intent and a fixed version value. It loads the model when `<name>.hash` holds the same hash. In other cases it trains the intent and writes the files again. The code is in [`training_manager.py`](https://github.com/OpenVoiceOS/ovos-padatious-pipeline-plugin/blob/1.4.3/ovos_padatious/training_manager.py).

So a model is reused only when these two items agree:

- The skill identifier and the intent file name on your device.
- The training lines of the intent. A different skill version, translation or Padatious release can change them. For example, releases before 1.6 remove the closing brace of a slot at the end of a sentence. Releases from 1.6 keep the brace and change each sentence to lower case.

Prereleases from 2.0.1 remove `.intent` from the intent name, so they look for other file names. Prereleases from 2.0.5 also put another value into the hash, so no model of this repository matches.

The cache does not hold the exact-match patterns of Padatious. Padatious builds them at each start.

## Age of the models

This command shows the date of the last commit that changed the default folder:

```bash
git log -1 --format=%cs -- intent_cache
```

Run it in a full clone, not in a clone with `--depth 1`.

---
[← Prev](use-the-cache.md) · [Home](index.md) · [Next →](build-the-cache.md)
