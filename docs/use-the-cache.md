# Use the cache

<!-- agent-hint
covers: which folder to copy, where it goes, installers that copy it, log messages
source: intent_cache*/; OpenVoiceOS/ovos-padatious-pipeline-plugin@1.4.3:ovos_padatious/opm.py and training_manager.py; OpenVoiceOS/ovos-installer:ansible/roles/ovos_virtualenv/tasks/intent_cache.yml; OpenVoiceOS/raspOVOS:build_raspOVOS_base_lite.sh
generated: no
verify: python3 docs/check_examples.py
see: cache-layout.md
-->

This page shows which folder to copy and how to see that Padatious reuses the models.

## Check your release

The models are for `ovos-padatious` 1.4 releases. Run this command in the Python environment of OpenVoiceOS:

```bash
uv pip show ovos-padatious
```

Prereleases from 1.6 to 2.0.0 reuse only a part of the models. Prereleases from 2.0.1 to 2.0.4 do not find most of them. Prereleases from 2.0.5 do not use them, so do not copy the models for those releases.

## Choose the folder

Padatious makes the folder name from three settings. It starts with `intent_cache` and adds one suffix for each setting that is `true`:

| Setting | Default | Suffix |
|---|---|---|
| `domain_engine` | `false` | `_domain` |
| `stem` | `false` | `_stemmer` |
| `cast_to_ascii` | `false` | `_normalized` |

The suffixes come in the order of the table. For example, `stem` and `cast_to_ascii` together give `intent_cache_stemmer_normalized`.

The stable channel runs `ovos-core` 1.3, which reads these settings from `intents.padatious` in `mycroft.conf`. Releases that load Padatious as a pipeline plugin read `intents.ovos-padatious-pipeline-plugin`.

## Copy the folder

Replace `intent_cache` with the name of your folder:

```bash
git clone --depth 1 https://github.com/OpenVoiceOS/padatious_cache
mkdir -p ~/.local/share/mycroft
cp -r padatious_cache/intent_cache ~/.local/share/mycroft/
```

The command replaces each file that has the same name in your folder. Restart OpenVoiceOS after the copy.

The default path is `~/.local/share/mycroft/intent_cache`. These settings change it:

- `XDG_DATA_HOME` replaces `~/.local/share`.
- `OVOS_CONFIG_BASE_FOLDER` replaces `mycroft`.
- The `intent_cache` setting in the Padatious section replaces the whole path. Padatious adds the suffixes to that path too.

## Installers that copy it

- [`ovos-installer`](https://github.com/OpenVoiceOS/ovos-installer/blob/main/ansible/roles/ovos_virtualenv/tasks/intent_cache.yml) takes the `dev` branch of this repository. It copies only the `intent_cache` folder. When it copies, it renames a folder that exists to `intent_cache.bak`.
- The [`raspOVOS` base image script](https://github.com/OpenVoiceOS/raspOVOS/blob/dev/build_raspOVOS_base_lite.sh) clones the whole repository into `~/.local/share/mycroft`.

## See that a model is reused

Set the log level to `DEBUG`. Then read the log of `ovos-core`. A 1.4 release writes these messages:

| Message | Meaning |
|---|---|
| `Loading <name> from intent cache` | Padatious reuses the model. |
| `<name> training data changed! retraining` | A model file exists, but your intent has other training data. |
| `First time training '<name>` | The folder has no model for this intent. |
| `Failed to load intent from cache: <name> - <error>` | The files do not load, so Padatious trains the intent. |

An intent that does not match the cache trains on your device. The other intents still use their cached models.

---
[Home](index.md) · [Next →](cache-layout.md)
