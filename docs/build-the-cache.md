# Build the cache

<!-- agent-hint
covers: what gen_cache.py and the workflow do, how to run them, their limits
source: gen_cache.py, .github/workflows/generate_cache.yml
generated: no
verify: python3 docs/check_examples.py
see: cache-layout.md
-->

This page is for maintainers. It tells you how the script and the workflow make the models.

## What the script does

`gen_cache.py` starts the skills and the intent service of `ovos-core` on a bus inside the process (`FakeBus`). Padatious trains the intents that the skills register, and writes the models into the repository.

```mermaid
flowchart TD
    L[Set 12 languages] --> P[Take the next profile]
    P --> S[Start IntentService and SkillManager on FakeBus]
    S --> W{Is the flag set?}
    W -->|no, wait 10 seconds| W
    W -->|yes| E[Wait 5 seconds and shut down]
    E --> P
```

There are 8 profiles, one for each combination of `domain_engine`, `stem` and `cast_to_ascii`. The script puts `intent_cache` and the three settings into `intents.ovos-padatious-pipeline-plugin`. It sets `intent_cache` to the `intent_cache` folder beside the script, and Padatious adds [the suffixes](use-the-cache.md#choose-the-folder).

## When a profile ends

The script keeps one flag. The message `mycroft.ready.check` sets the flag. [`ovos-skill-boot-finished`](https://github.com/OpenVoiceOS/ovos-skill-boot-finished) sends that message. These messages clear the flag:

- `padatious:register_intent`
- `register_intent`
- `register_vocab`
- `mycroft.skills.train`

The script reads the flag each 10 seconds. It does not wait for `mycroft.skills.trained`, so the end of a profile does not show that all training is complete.

## The workflow

The [`Update cache` workflow](../.github/workflows/generate_cache.yml) defines three start events:

- A push to `dev`.
- A daily schedule at 00:00 UTC.
- A manual start.

GitHub disables a scheduled workflow in a public repository that has no activity for 60 days. The workflow then does not start until a maintainer enables it on the Actions page.

It uses Python 3.11. It installs `ovos-core` and `ovos-padatious` with the [alpha constraints](https://github.com/OpenVoiceOS/OpenVoiceOS/blob/main/constraints-alpha.txt) of OpenVoiceOS. Then it installs, with `--pre`, the skills in the [skill list](https://github.com/OpenVoiceOS/OpenVoiceOS/blob/main/lists/skills.list). It runs the script. When a file changed, it commits all changes as `Update intent_cache`. Then it pushes to `dev`.

## Run the script

The workflow installs the system packages in [its first steps](../.github/workflows/generate_cache.yml). Then it runs these commands from the repository root:

```bash
python -m venv venv
source venv/bin/activate
uv pip install requests langcodes ovos-core ovos-padatious -c https://github.com/OpenVoiceOS/ovos-releases/raw/refs/heads/main/constraints-alpha.txt
uv pip install --pre -r https://raw.githubusercontent.com/OpenVoiceOS/OpenVoiceOS/refs/heads/main/lists/skills.list
python gen_cache.py
```

The script reads the `mycroft.conf` of the machine and loads each skill of the environment. It writes into the cache folders of your clone.

## Limits

- The script reads the `intents.padatious` section. If no `mycroft.conf` of the machine has that section, the script stops with a `KeyError`. The default `mycroft.conf` of the `ovos-config` prereleases that the alpha constraints allow does not have it. That file has an `intents.ovos-padatious-pipeline-plugin` section.
- The alpha constraints install an `ovos-padatious` prerelease later than 2.0.5. Models that these releases write do not work with 1.x releases.

---
[← Prev](cache-layout.md) · [Home](index.md)
