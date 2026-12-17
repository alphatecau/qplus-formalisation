# Build Evidence — Qplus-Engineering-Baseline-v1

Author: Shannon Gill (Workstream 4)
Date: 17 December 2026
Status: Android MVP — UNVERIFIED. audit.py clean install — UNVERIFIED.
No claim is made that either builds or runs.

## Android MVP

### What the evidence establishes

Per the Aegis reply of 7 December 2026 (Q46):

- Consequia OS has a proposed engineering direction based on Android,
  with Samsung One UI identified as a reference environment.
- Historical development references an Android MVP within the III-A.1
  package.
- It cannot be certified that the MVP successfully compiled, installed
  or executed on an Android device.
- The existence of a ZIP package alone does not establish a functioning
  Android MVP.

No source package, build log, APK or device log was available to this
workstream. Nothing further can be established from the available
evidence.

### Evidence package required to verify

The Android MVP moves from UNVERIFIED to VERIFIED only when all of the
following are supplied and reproduced:

1. Source package: the complete Android project source (not only a ZIP
   of unknown contents), with version identifier and SHA-256 hash of
   the package.
2. Dependency manifest: Gradle wrapper version, Android Gradle Plugin
   version, compile/target/min SDK levels, and every dependency with
   exact versions (lockfile or version catalogue).
3. Clean build record: a build from a clean checkout in a clean
   environment, with the exact command, full build log, and exit
   status. "Clean" means no pre-existing build outputs or caches from
   a previous build on that machine.
4. Build artifact: the produced APK (or AAB) with SHA-256 hash, size
   and signing information (debug or release key, stated).
5. Execution evidence: installation and launch logs from an emulator
   (API level and image stated) or a physical device (model and Android
   version stated), including logcat output covering install, first
   launch and the MVP's core flow.
6. Reproducible installation instructions: steps a third party can
   follow from the source package to a running app, with expected
   results at each step.
7. Independent reproduction: a second party repeating steps 3–5 from
   the package alone and recording matching results under the test
   baseline in `test-baseline.md`.

Until that package exists, the correct statement is: an Android MVP is
referenced historically; whether it ever compiled, installed or ran is
unverified.

## audit.py

### What the evidence establishes

Per the Aegis reply of 7 December 2026 (Q47):

- It cannot be established that `audit.py` has been installed and
  executed successfully in a clean environment.
- A SciPy dependency is reported, and no requirements specification
  exists. Both are reproducibility defects.
- No fresh installation or execution was performed for that response.

No `audit.py` source, requirements file or execution output was
available to this workstream.

### Evidence package required to verify

`audit.py` moves from UNVERIFIED to VERIFIED only when all of the
following are supplied and reproduced:

1. Source: `audit.py` with version identifier and SHA-256 hash, plus
   any local modules it imports.
2. Requirements specification: `requirements.txt` (or equivalent)
   created from the actual dependencies, with compatible versions
   established through testing — including whether SciPy is required,
   and at what version.
3. Clean-install record: execution of the clean-environment procedure
   below, with Python version, operating system, dependency versions
   actually installed, and full output recorded.
4. Execution output: the complete output of `python audit.py` on a
   stated input, with exit status, so a third party can compare
   byte-for-byte or by stated tolerance.
5. Independent reproduction under the test baseline in
   `test-baseline.md`.

Clean-install procedure (candidate, from the Aegis reply Q47):

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python audit.py
```

The procedure cannot be run until items 1 and 2 exist. Until then, the
correct statement is: `audit.py` is referenced historically; a clean
installation and successful execution are unverified.

## Summary

| Item | Status | What would change the status |
|---|---|---|
| Android MVP (III-A.1) | UNVERIFIED | Source package, dependency manifest, clean Gradle build log, APK with hash, emulator/device execution logs, reproducible install instructions, independent reproduction |
| audit.py | UNVERIFIED | Source with hash, requirements specification, clean-venv install record, execution output, independent reproduction |

Neither item is claimed to build, install or run. Both are recorded as
outstanding evidence packages for Workstream 5 source recovery.
