# Padatious intent cache

<!-- agent-hint
covers: what the repository holds, which ovos-padatious releases use it, how to copy it into place
source: intent_cache*/, gen_cache.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This repository holds trained [Padatious](https://github.com/OpenVoiceOS/ovos-padatious-pipeline-plugin) intent models for [OpenVoiceOS](https://github.com/OpenVoiceOS) skills. Padatious trains a small neural network for each intent, and that takes time on a small device. Padatious loads a model from this cache when the model matches your intent, and it does not train that intent.

## Releases that use the models

The models are for `ovos-padatious` 1.4 releases. The stable channel of [ovos-releases](https://github.com/OpenVoiceOS/ovos-releases/blob/main/constraints-stable.txt) allows only these releases.

Some prereleases reuse fewer models or none:

- Prereleases from 1.6 to 2.0.0 prepare some training sentences in a different way. They reuse only a part of the models.
- Prereleases from 2.0.1 to 2.0.4 remove `.intent` from each intent name. They do not find most of the models.
- Prereleases from 2.0.5 do not use the models. They train each intent again.

## Install

The repository is not a Python package. Copy a folder of models into the data folder of OpenVoiceOS:

```bash
git clone --depth 1 https://github.com/OpenVoiceOS/padatious_cache
mkdir -p ~/.local/share/mycroft
cp -r padatious_cache/intent_cache ~/.local/share/mycroft/
```

Then restart OpenVoiceOS.

The `intent_cache` folder is for the default Padatious settings. If you changed `domain_engine`, `stem` or `cast_to_ascii`, [copy a different folder](docs/use-the-cache.md#choose-the-folder).

The repository has models for 12 languages in 8 folders, one folder for each set of those three settings. One of the folders has only 4 languages. See [the language table](docs/cache-layout.md#languages).

## Documentation

| Page | What you get there |
|---|---|
| [Use the cache](docs/use-the-cache.md) | The folder for your settings, installers that copy it, log messages that show a reused model |
| [Cache layout](docs/cache-layout.md) | Folders, languages, files and the rule for when Padatious reuses a model |
| [Build the cache](docs/build-the-cache.md) | What `gen_cache.py` and the workflow do, and how to run them |
| [Padatious pipeline](https://openvoiceos.github.io/beta-technical-manual/padatious-pipeline/) | The pipeline plugin and its settings, in the OpenVoiceOS technical manual |
