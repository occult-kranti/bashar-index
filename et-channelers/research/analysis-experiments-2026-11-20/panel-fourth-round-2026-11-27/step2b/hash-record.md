# Fourth-round panel, step 2b: hash record (index)

Exploratory; not a test of H1-H10. Every time is UTC, from `date -u`: the amendment, guard and code rows carry their own times; the file table was taken at **2026-12-02T20:46:09Z**, after the corrections of 2026-12-02. Paths are relative to the step's folder; files under `private/` and `common/` stay private (code, amendments, extracts, sets, guard files, results and logs) and are cited here by hash only. Superseded file tables, and the rows of the private set, guard, extract, count, log and scan files, are kept in the private hash record. This file does not hash itself.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these recordings and how the creators present it.

## Amendments (each hashed before any output of its rows)

| Entry | File | Hashed (UTC) | SHA-256 |
|---|---|---|---|
| f4-Q01 | `f4-Q01/private/amendment.md` | 2026-11-27T20:32:56Z | `ebb00518a6bc12393dc11cb0a5cb4e3fe93ea779d78b6030f8d11d39b1ce00f7` |
| f4-Q03 | `f4-Q03/private/amendment.md` | 2026-11-27T20:32:56Z | `1920eff1fc52fa8b7b1f6343476c7dcd6c867442cd10be7baec97d2f5ccc3fff` |
| f4-Q06 | `f4-Q06/private/amendment.md` | 2026-11-27T20:32:56Z | `f8ff55477438d4320d9a298044461b9dad0e588bbb24358959fde348fb1b3711` |
| f4-Q10 | `f4-Q10/private/amendment.md` | 2026-11-27T20:32:56Z | `8aeae2221b068ba46d94bfa75ed24880a433c03cca72627b52dea96192e0bf87` |
| all | step 2's `common/prespec-common.md` (binds with this step) | 2026-11-27T19:26:17Z | `fc668938a1902b1dbdf5eac1d0158a52c10db14d3e240cdb33429853bb052d44` |

## Rule G0's outcome and the code

The step's seven code files were hashed at 2026-11-27T20:37:44Z, before any run (`common/hash-record.md`). The rows below are the outcome of rule G0 and the later changes.

| Time (UTC) | File | SHA-256 | Note |
|---|---|---|---|
| 2026-11-27T20:38:39Z | rule G0's outcome file | (in the private hash record) | rule G0's outcome, before the rows |
| 2026-11-27T20:42:00Z | `common/code/s2b_extract.py` | `bc412505246e90636d83cc4a79533e69f509bc5d3ff764dbeecacf547a34eb6c` | the fix of f4-Q01's lookup of the forms the two authors placed differently (first hash `78352d1e14b48c60edac5745dc4125564c7395cef91f4395bd5992c5e4d38a1f`); no rule changed; rerun at 20:53:22Z to 20:54:01Z |
| 2026-11-27T20:42:00Z | `common/code/s2b_publish.py` | `0eaad9d01bdf6f9a500abc83094f5e77359fe57327c9eac8ef21c776e2634311` | the permutation band prints to 2 decimals; a mode combination whose modes are thin reads "not computed" |
| 2026-12-02T20:10:42Z | `common/code/s2b_publish.py` | `a5598194de8816eeababfd40e0c3031925cb6e8d5eb59634856f0c6483cab85e` | the registered recognizer sentence in f4-Q01's CSV header; no value changed |
| 2026-12-02T20:12:20Z | `common/code/s2b_scan.py` | `51ebc7e87685e21f00dcf321ce742717edafa4b1073e69cba954921c5c6e40a0` | new: step 2's scan code, unchanged, over step 2b |
| 2026-12-02T20:41:47Z | `common/code/s2b_publish.py` | `08afd50cf32a4f716c8200b551c5ed9c98b9681f162f612dc7f973ffc7556591` | the corrections of 2026-12-02: general words for rows that are not printed, with nothing else in the row; the amendment's printed form for "other combinations"; empty margin cells beside rows without an estimate; rows not computed in this round; the figures' footers; hashed before its run (20:41:56Z to 20:41:58Z); no value recomputed |

## Every public file of the step, with its code, prespecifications, amendments, entry results and entry hash records (at 2026-12-02T20:46:09Z)

| File | SHA-256 |
|---|---|
| `common/code/run_step2b.sh` | `dcd81fac317ab6c178b06cc7b2e57e68e07f49afccaabe9f52acac8c6371bf44` |
| `common/code/s2b_extract.py` | `bc412505246e90636d83cc4a79533e69f509bc5d3ff764dbeecacf547a34eb6c` |
| `common/code/s2b_publish.py` | `08afd50cf32a4f716c8200b551c5ed9c98b9681f162f612dc7f973ffc7556591` |
| `common/code/s2b_q01q06.py` | `01ce3199b5e918caea23f44403bcf2b6dfc5e489bb1e8c90414ae1e096d5a020` |
| `common/code/s2b_q03.py` | `694097dc4251c463e13e5a322809a557558c7d8c283a8a872c0a99a2c90e6d79` |
| `common/code/s2b_q10.py` | `cd0fac6c712d9321e4beb3a8b8b5171a997bfdd79852711aa4e5db9c52b2cc0f` |
| `common/code/s2b_scan.py` | `51ebc7e87685e21f00dcf321ce742717edafa4b1073e69cba954921c5c6e40a0` |
| `common/code/s2b_sets.py` | `a40089936dfaea90c583893b62d22bc3665f57fc97c2bb84b5ff2cb79d47d8f8` |
| `common/guard/code/guard_compare.py` | `22e9e05f53d26b557b4e1a127501e75d27b3f766d14b3b41e50604ced18b54c4` |
| `f4-Q01/contacts.md` | `cc0c0b50598945eefa9a2c71b2a08fef97e50831d67ebd0c8bdb6fc5c249d590` |
| `f4-Q01/private/amendment.md` | `ebb00518a6bc12393dc11cb0a5cb4e3fe93ea779d78b6030f8d11d39b1ce00f7` |
| `f4-Q01/private/hash-record.md` | `a64af58162f0e12aa0edfc3f71d919393031ce228b0f210f3e225fa3729fec63` |
| `f4-Q01/private/results-first-run.private.json` | `f5779a3ecbcc095cd7782a03c6953757ce599aa5e6486b77f4afcb9a7efe2ee0` |
| `f4-Q01/private/results.private.json` | `611e1efeeb0dd61ba4076328a7698f98d23db7cd40297a866f65ccaac23a5780` |
| `f4-Q01/public/data-f4-Q01-prevalence.csv` | `1841bea07be5808f9f7be12196239bc2d6142545c6b0ef24323cbae38e867d0a` |
| `f4-Q01/public/fig-f4-Q01-prevalence.pdf` | `aabf9a593915dfce9d7d15b028d92a80dd4bb3e88ad56ec6de5e3a2ab2356a9c` |
| `f4-Q01/public/fig-f4-Q01-prevalence.png` | `01826e0a466e5184527c9d9b498ab92656e1bb7a6b0197a8ea3e94740a5f8308` |
| `f4-Q01/README.md` | `60bcc746e63aec6dd0d17a8a44cfaacdd19a61607e927f2ddc1ede50c34b46de` |
| `f4-Q01/status.json` | `104c28dde75b615e137f8dd890bc46430500f6653dd6172176e8a3dc982a704b` |
| `f4-Q03/contacts.md` | `8b8f2f30f7ea272d07e2f5e1b3a79fb1433c76446edf1b35838a9b128278948a` |
| `f4-Q03/private/amendment.md` | `1920eff1fc52fa8b7b1f6343476c7dcd6c867442cd10be7baec97d2f5ccc3fff` |
| `f4-Q03/private/hash-record.md` | `ea11445fb4aee3f759b53034a51eb344c834ef3d8e2d69988da6a36acbb7622b` |
| `f4-Q03/private/results.private.json` | `904f64150297c125fdc0771c8680fd4b9dcdbbbb8f4f074bb25224f6d3d80ccb` |
| `f4-Q03/public/data-f4-Q03-variance-shares.csv` | `e363d40382f3249e9c16bbd40b3a73e2264a7bc598506c651b79c7f3742efd5a` |
| `f4-Q03/public/fig-f4-Q03-variance-shares.pdf` | `0f1cde4c351cbbc84a9fd8cedf5ff587d8b99eceede4af78e88c91b49f34a120` |
| `f4-Q03/public/fig-f4-Q03-variance-shares.png` | `cb132abec55cf3a811f3279a52a8f0dc36f188506be63babac3fe3bf517a733a` |
| `f4-Q03/README.md` | `74b4c15230ebde3c091334cf4f184c987949e5666685693a819637e1f38eb24c` |
| `f4-Q03/status.json` | `3486f1846345bcf833486690c016571b8bf6c405785d657c0c6ba468639be616` |
| `f4-Q06/contacts.md` | `765520018c377b5b103f08fa31f5389b68befd32628ca91c29aec8be2a60fab2` |
| `f4-Q06/private/amendment.md` | `f8ff55477438d4320d9a298044461b9dad0e588bbb24358959fde348fb1b3711` |
| `f4-Q06/private/hash-record.md` | `c9f0fa340e413cb60e5da87679fc0aa1939cff36b4d07d779d9e034d6cf1bedb` |
| `f4-Q06/private/results-first-run.private.json` | `06709b945097539c4514cefce2459e2619473dfa58fdfaa4f896ff3ec2dd222f` |
| `f4-Q06/private/results.private.json` | `972639a394510635d773a53ff516fabbe06f7f4fce8d29929e4a0d6a48c5481f` |
| `f4-Q06/public/data-f4-Q06-mode-combinations.csv` | `bde0ba3c867e55e08e7450e58e40cbc23025349a3ea396696665c58defd08c99` |
| `f4-Q06/public/data-f4-Q06-modes-two-bases.csv` | `54eb87a0964085e90578311f48a8cf0d948e164d99a04562469100a3cebc27a4` |
| `f4-Q06/public/data-f4-Q06-page-speech.csv` | `bf94e505fb3b838f1cd220642ffce5c38d923c7e88ef9f6f28855205eff47ea8` |
| `f4-Q06/public/data-f4-Q06-prevalence.csv` | `782bce5f3dfc9695426085055926235b6e1cb2eb9bbf992c27ce59eefece60bc` |
| `f4-Q06/README.md` | `1ad047d4742a8d966a552af863d515a4c417135a6287cac2ff01eeda65f2a339` |
| `f4-Q06/status.json` | `eb99721355b23474e03b5ecf637a3732715d963cd59b0ebe714348b31ab03928` |
| `f4-Q10/contacts.md` | `0839eea5891016c0ae31e8b05eddafd67b58661093991176ce94d07bf02d15ef` |
| `f4-Q10/private/amendment.md` | `8aeae2221b068ba46d94bfa75ed24880a433c03cca72627b52dea96192e0bf87` |
| `f4-Q10/private/hash-record.md` | `613890b73a6acde6e3489a7a9576ebdd2c66806eed60e4ade1e5170fbda53119` |
| `f4-Q10/private/results.private.json` | `9162dfedc9a4852ff85647dd905ba6965fed3c98f43d681e250b8ebe21770b5d` |
| `f4-Q10/public/data-f4-Q10-word-counting-forest.csv` | `8a267f7509bfece7220b76d7cad62c1156c204ddd1f9bf156385ffad7bb15a45` |
| `f4-Q10/public/fig-f4-Q10-word-counting-forest.pdf` | `698c15f7f4a348e852bfbc4704164e6e5076589bfe8f97b32f76ce718f384b1e` |
| `f4-Q10/public/fig-f4-Q10-word-counting-forest.png` | `93f20ac98600028d23fe8a299c30b140af59e0887fc4c9b6a1ec4026ba648cb7` |
| `f4-Q10/README.md` | `a78a2d6e89e22e1fbdef0629b8283710c3953230cb1a9ca9c9676c0ffbd8218b` |
| `f4-Q10/status.json` | `c24b50b24628038ed150e05532416a0ef13d8bacfacfbcb74111a6b16fae033a` |
| `README.md` | `bc25c232aaaf9cd9b52aa1528bb0ae7055b3b1dc41e3fd483cee0a8c34bded1d` |

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these recordings and how the creators present it.
