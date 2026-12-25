# Padatious intent cache documentation

<!-- agent-hint
covers: the reading order of the pages
source: intent_cache*/, gen_cache.py, .github/workflows/generate_cache.yml
generated: no
verify: python3 docs/check_examples.py
see: ../README.md
-->

Copy trained intent models to your device, so Padatious does not train the intents that they match.

The cache has models for **12 languages** in **8 folders**.

To install the models, follow [the install steps in the README](../README.md#install).

| Page | What you get there |
|---|---|
| [Use the cache](use-the-cache.md) | The folder for your settings, installers that copy it, log messages that show a reused model |
| [Cache layout](cache-layout.md) | Folders, languages, files and the rule for when Padatious reuses a model |
| [Build the cache](build-the-cache.md) | What `gen_cache.py` and the workflow do, and how to run them |
