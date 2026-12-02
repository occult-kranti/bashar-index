# Fourth-round panel, step 2: hash record (index)

Exploratory; not a test of H1-H10. Every time is UTC, from `date -u`: the prespecification, guard and code rows carry their own times; the file table was taken at **2026-12-02T20:46:09Z**, after the corrections of 2026-12-02. Paths are relative to the step's folder; files under `private/` and `common/` stay private (code, prespecifications, extracts, sets, guard files, counts, results and logs) and are cited here by hash only. Superseded file tables, and the rows of the private set, guard, extract, count, log and scan files, are kept in the private hash record. This file does not hash itself.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these recordings and how the creators present it.

## Prespecifications (each hashed before its entry's counts)

| Entry | File | Hashed (UTC) | SHA-256 |
|---|---|---|---|
| all | `common/prespec-common.md` | 2026-11-27T19:26:17Z | `fc668938a1902b1dbdf5eac1d0158a52c10db14d3e240cdb33429853bb052d44` |
| f4-Q03 | `f4-Q03/private/prespec.md` | 2026-11-27T19:26:17Z |  `6f8fd1f35f91eb575afdfad7191dae5187a9b76426d5a0a723581dc68865effc`  |
| f4-Q04 | `f4-Q04/private/prespec.md` | 2026-11-27T19:26:17Z |  `d155b704dd9495bff25b617bafe37f6b7a14b288891060e557cef224b141c679`  |
| f4-Q06 | `f4-Q06/private/prespec.md` | 2026-11-27T19:26:17Z |  `f49b856d1c16d629b511e75262b4f7e85c8b7e6880a0f66473fbc46f06d8ffb9`  |
| f4-Q08 | `f4-Q08/private/prespec.md` | 2026-11-27T19:26:17Z |  `244000d109281fadfac6df6eb0cd0482f480d76e57c5aef5de1f15e34d5df782`  |
| f4-Q10 | `f4-Q10/private/prespec.md` | 2026-11-27T19:26:17Z |  `6b2c78298ffc77b61acc5759d4c14a49a6b1e6f08edf9332473b8eaaf77a6b03`  |
| f4-Q11 | `f4-Q11/private/prespec.md` | 2026-11-27T19:26:17Z |  `bb2f37def9cf969feae0bca688e2ee8b734f1879766739095e83c06aaec5b2ec`  |
| f4-Q04 | `f4-Q04/private/prespec.md` with its dated line (decision 172), before the run | 2026-11-27T20:01:42Z | `5fc5f69241c26829bde412d5deaa50b2d4e053b2bf46173b9c1a495a365f6c93` |
| f4-Q03 | `f4-Q03/private/prespec-amendment-1.md` (before any rung) | 2026-11-27T19:58:58Z | `8a5202521834060852cff3adc8aeed6d46aded8547510fb5a73b26209370bd57` |
| f4-Q03 | `f4-Q03/public/data-f4-Q03-name-classes.csv` (T-B1a, printed first, before any rung) | 2026-11-27T19:56:13Z | `8c2c338b8b9a114c3f8a2cfa8037a22b900fde7ab942f95ff880c63625c06094` |

## What changed after the first files

The computing agent applied decision 177's corrections to the code and the files on 2026-11-27 (code hashed at 20:50:58Z; f4-Q10's rows rerun at 20:53:08Z to 20:53:15Z; public files written at 20:53:15Z to 20:53:20Z) and then stopped. On 2026-12-02 another model agent checked each point against the files, finished the wording, reran the scans and rehashed every file. No prespecification, no amendment and no value changed in the finishing pass.

The corrections of 2026-12-02 came after a second independent check was stopped: the publication code was changed (hashed at 20:42:24Z) and run from the stored results (20:42:24Z to 20:42:26Z), the READMEs were corrected, and every file was rehashed. No prespecification, amendment, result or value changed.

## Rule G0's outcome file

| Time (UTC) | File | SHA-256 | Note |
|---|---|---|---|
| 2026-11-27T19:58:58Z | `common/out/s2-guard.private.json` | `8e60d761c48ac602a5aba9f46a019134ed5021ca32fabd2d2684f5a6c685cf25` | rule G0's outcome, hashed before any row of step 2 but T-B1a (printed first, as registered) was read |
| 2026-11-27T20:02:31Z | `common/out/s2-guard.private.json` | `55a6f35cbb2fdede0c4138149659052ba1d20f31192874491b6bd9425e7e2d73` | the file as it stands: rewritten when f4-Q10's two control sets and f4-Q04's re-formed sets were added |

## Code changed after its first hash (19:43:11Z)

| Time (UTC) | File | SHA-256 | Change |
|---|---|---|---|
| 2026-11-27T19:49:47Z | `common/code/s2_sets.py` | `4ece1334cc419e24aa90c4aa07600221eab8519522c71036478360a164f1ca83` | before any run: every addendum-1 set is passed to guard_compare.py |
| 2026-11-27T19:58:58Z | `common/code/s2_q03.py` | `5630a2a22baa8c4bddfd522ee54800a155da7ba9ccbcdc67189b49e0373bcaa5` | amendment 1's code, before its run |
| 2026-11-27T20:01:42Z | `common/code/s2_q04.py` | `2b33d8c94def6e1ef39d6c3d1e913d510247c4596f1d69294e5db8bcb3e151e2` | step 1's new stage-B hashes, before its run |
| 2026-11-27T20:02:22Z | `common/code/s2_q10.py` | `394c7c3e5bce82adfac8b964765b659381fd3b340c0f00550f010c3a7cdc86d7` | after its first run (20:00:02Z): the two control sets added to rule G0 |
| 2026-11-27T20:03:31Z | `common/code/s2_publish.py` | `87144bdec2d5aaeb52761f167659d0dfddbb0012921a4b0ba6c3adab7d0fc2d0` | f4-Q03's publication after amendment 1; the thanks shares |
| 2026-11-27T20:50:58Z | `common/code/s2_q10.py` | `593bcfef59012b2e89720f101eb86739b2977fd4d0b06ab062bf1437f1f0b58e` | decision 177.5: the positive control on the prespecified comparison |
| 2026-11-27T20:50:58Z | `common/code/s2lib.py` | `d6d7acd4e55b2e8fccf3063511647baf2701662347d25088b5c03a8def0ce055` | decision 177.1: the CSV headers' wording |
| 2026-11-27T20:50:58Z | `common/code/s2_publish.py` | `58a5a7deb36164ebaefed0767d53da00519cfc986453a9800bdda7c83ff07b7d` | decision 177: the economy strata, the thin families, f4-Q04's header and 71 cells, f4-Q08's term-influence row, f4-Q10's wording and figure, the stricter measure tag disclosed |
| 2026-12-02T20:42:24Z | `common/code/s2_publish.py` | `7b77c5f3d61bed5fb29b56e85b3a7f892f1b1df1e72d10de8314ac20ececdd78` | the corrections of 2026-12-02: general words for rows that are not printed; readings only for f4-Q06's guided-practice row; an open band for f4-Q10's negative control; no signed zero; empty margin cells beside rows without an estimate; f4-Q11's labeller note; rows not computed in this round; the figures' footers; hashed before its run (20:42:24Z to 20:42:26Z); no value recomputed |

`f4-Q03/public/data-f4-Q03-name-classes.csv`, printed first, was rehashed at 2026-11-27T20:50:46Z after one header line was reworded (decision 177.1): `8c2c338b8b9a114c3f8a2cfa8037a22b900fde7ab942f95ff880c63625c06094` became `8e15a079f9b13553365419baddcd8431043804f159aacf65064d2e91fed54b70`; at 2026-12-02T20:44:25Z one clause of its header became general: `fff5aaafed18a3adf6c2e4e6f20a912156cd6f036ac72919cafa5a50123b2d35`. No value changed. The two needle files, which held identifiers for the scan, were deleted at 2026-12-02T20:13:16Z, after a clean scan of every public file (decision 177.8).

## Every public file of the step, with its code, prespecifications, amendments, entry results and entry hash records (at 2026-12-02T20:46:09Z)

| File | SHA-256 |
|---|---|
| `common/code/run_step2.sh` | `52c18f9fc878a6dd04052fd3ab66dcbe3432f4f3f412ab255045c26fe8f07b26` |
| `common/code/s2_extract.py` | `e21b52d214728c23c3504822fdd3aa93972ce8e85f1f31a82d16c809c879bc08` |
| `common/code/s2_lexcommon.py` | `deec24fe00ceb9e7b4706fa368e7473bebda65bc26af6f2f170d4a5438fbff5f` |
| `common/code/s2_publish.py` | `7b77c5f3d61bed5fb29b56e85b3a7f892f1b1df1e72d10de8314ac20ececdd78` |
| `common/code/s2_q03.py` | `5630a2a22baa8c4bddfd522ee54800a155da7ba9ccbcdc67189b49e0373bcaa5` |
| `common/code/s2_q04.py` | `2b33d8c94def6e1ef39d6c3d1e913d510247c4596f1d69294e5db8bcb3e151e2` |
| `common/code/s2_q06.py` | `6ee1deac5e6514b64e87536eb5e165256c81a17cccf58baf02e917e60f0b457a` |
| `common/code/s2_q08.py` | `8fb44450c6def0bfe00b50152a4bc510df11d229056bda5a870768852a51fdac` |
| `common/code/s2_q10.py` | `593bcfef59012b2e89720f101eb86739b2977fd4d0b06ab062bf1437f1f0b58e` |
| `common/code/s2_q11.py` | `5fdd6b949e7d95f73decf13c014b12b605587f376111c10ec44fd231ee8e0229` |
| `common/code/s2_scan.py` | `e3ff9665b4b1e2a000b2e8406114bd68ba66d9f84b77df0b94d6f2d6cf9546d2` |
| `common/code/s2_sets.py` | `4ece1334cc419e24aa90c4aa07600221eab8519522c71036478360a164f1ca83` |
| `common/code/s2lib.py` | `d6d7acd4e55b2e8fccf3063511647baf2701662347d25088b5c03a8def0ce055` |
| `common/guard/code/guard_compare.py` | `22e9e05f53d26b557b4e1a127501e75d27b3f766d14b3b41e50604ced18b54c4` |
| `common/prespec-common.md` | `fc668938a1902b1dbdf5eac1d0158a52c10db14d3e240cdb33429853bb052d44` |
| `f4-Q01/contacts.md` | `87a4289fd88b89d00d865337da5fbd10ac848c1b680e97a17dacd9f92858267c` |
| `f4-Q01/README.md` | `866d1727c27f26160de7bd1e3cd52693ddb2bfada89deda33b300e2d61006900` |
| `f4-Q01/status.json` | `2b3fa536fe8bfa122c184a5068a8cf2d7d7e810a5d756b36ec3757c51e8974b5` |
| `f4-Q03/contacts.md` | `c2c4941c28e18410f1a174f0ec9c414f97ab1c4e65cd4466bc828e907cf6badd` |
| `f4-Q03/private/hash-record.md` | `f503fdb75c510d909400e88298cfafc79010fbe365645c0aac955a2d7855161a` |
| `f4-Q03/private/prespec-amendment-1.md` | `8a5202521834060852cff3adc8aeed6d46aded8547510fb5a73b26209370bd57` |
| `f4-Q03/private/prespec.md` | `6f8fd1f35f91eb575afdfad7191dae5187a9b76426d5a0a723581dc68865effc` |
| `f4-Q03/private/results.private.json` | `3bafd9ba16cdccc4ccd10efd92dc036fdc26db339279ac4c6ece725dc3d57bed` |
| `f4-Q03/public/data-f4-Q03-accounts.csv` | `d12e9260164c2e08eeb79d5c80fe6cff59b19fc50935b60960abfcac8e9b7fe9` |
| `f4-Q03/public/data-f4-Q03-did.csv` | `eeada3af0354ddba5e6fe4d472f696f78d04ff8b296e2dce5f288a1aeb3305c2` |
| `f4-Q03/public/data-f4-Q03-ladder.csv` | `a342a7b649559bc3b92924a2f4e0f85ad34d09d522339979c784297a8174dc62` |
| `f4-Q03/public/data-f4-Q03-name-classes.csv` | `fff5aaafed18a3adf6c2e4e6f20a912156cd6f036ac72919cafa5a50123b2d35` |
| `f4-Q03/public/data-f4-Q03-name.csv` | `e4119bcd558b656c29c35b34aa86345b27eba028a1db283ad4c98651c9e88f03` |
| `f4-Q03/public/data-f4-Q03-register-map.csv` | `d4e5bccf0ef01a121dff402a7e6cd8032c7c503afd2d98fbe1e60f9ff8f3689e` |
| `f4-Q03/README.md` | `a323ca8e69fc87cde778fd7f39f522101283215965fcbd849a4fe6c406a4200e` |
| `f4-Q03/status.json` | `88f753207d30d13e32dfb2b4121c1bb68ebb1960e6876a2d83565a8a2b5fcdff` |
| `f4-Q04/contacts.md` | `bcc5a8ab89af38b92f478799b73afbadfa8b561b754a82b5ecd99a3ae4939ccb` |
| `f4-Q04/private/hash-record.md` | `726af1668249f2a91680734611264732eaae5fd3d5963766df7d6e55e72713af` |
| `f4-Q04/private/prespec.md` | `5fc5f69241c26829bde412d5deaa50b2d4e053b2bf46173b9c1a495a365f6c93` |
| `f4-Q04/private/results.private.json` | `20603b4a6b54305534c3b3a3f587e68d808ddaa97ec0585c8ff84491fae2fba5` |
| `f4-Q04/public/data-f4-Q04-accounts-class3.csv` | `ab55d6421cc944f2d1708d0ecb49ffcfb1eddbb499ab223396854554de21ea5a` |
| `f4-Q04/public/data-f4-Q04-class3.csv` | `a334f43331f14b25459588bec8b4ccf0cec394d94be7aace5311206d7350618e` |
| `f4-Q04/README.md` | `ec5cc798eb3651d56a9d613cc70349fb0275a8be0db89a7352228274673cae37` |
| `f4-Q04/status.json` | `13f740b308149c55911881b733fd4e6f4c8313856f6c9c39fbbe7546336abff3` |
| `f4-Q06/contacts.md` | `42fadc32dc1af83eda0ae6df00926ded9fd63b73fd5e37bcf649b791231054bc` |
| `f4-Q06/private/hash-record.md` | `c9a205c65b0ba0fac3a78e17ce8df70900b6437bc53b697c443b06582395ffde` |
| `f4-Q06/private/prespec.md` | `f49b856d1c16d629b511e75262b4f7e85c8b7e6880a0f66473fbc46f06d8ffb9` |
| `f4-Q06/private/results.private.json` | `6380d96d9bd69e13305bb87ae4971d55fc4585a24cb27a9b65b03e217cbba3a3` |
| `f4-Q06/public/data-f4-Q06-accounts.csv` | `a53d3350e61ed8b93bc9afa87497072ca8e2cfe1b8fb5e330194a374f3761797` |
| `f4-Q06/public/data-f4-Q06-awareness.csv` | `706ce7a0252e4d25e496f0e18ca8e1f8d1259c64530ed693a0a00e9db4e9c7d9` |
| `f4-Q06/public/data-f4-Q06-filing.csv` | `f9484f2845964b8764bc3b069bdb09808236162afbcaff051fce7eaacca867f0` |
| `f4-Q06/public/data-f4-Q06-forest.csv` | `7562f41814b586a926c21bae03f64178eedd32c0e7caa9a163e93ec1ffb30f1d` |
| `f4-Q06/public/data-f4-Q06-position.csv` | `7e6df9118d6e94f6a96bde55cd349751e73d4f8ab41df9de09a8dc3ca52a5e8c` |
| `f4-Q06/public/data-f4-Q06-primary.csv` | `9bda74a1fca38c12b74783161b75983a18230ea2f36efae0c06e189d59125bc5` |
| `f4-Q06/public/fig-f4-Q06-filing.pdf` | `78ae2b029f066475c9a9c3f4f7adaaefcefeeabf0ac28a0d4ed39544f131c22f` |
| `f4-Q06/public/fig-f4-Q06-filing.png` | `7267b7a38fb499866d4752d68230f8b2c1e560e2975d629c8c6aa5659af30a8c` |
| `f4-Q06/public/fig-f4-Q06-forest.pdf` | `dccc5cf6cefcd47e23fa917c5119ee144af4b72b2cf2e580982994664681a687` |
| `f4-Q06/public/fig-f4-Q06-forest.png` | `667a0a44b12872ba6ca22bf8d4a8653a34a99501f0c5ff75b271eb83eb568020` |
| `f4-Q06/public/fig-f4-Q06-position.pdf` | `2f07fe86def29a7d0fc3e5deda79d1e08450aa5da4427734f3ad7daa90a5c4a0` |
| `f4-Q06/public/fig-f4-Q06-position.png` | `31cbc3f6a0007fa6be3b1ccc99dc6699f2b67f4ec4773decf8c989eb74480e9b` |
| `f4-Q06/README.md` | `6fcb9690793acd2512dfe88d2ee2c54c2763a88ced86b7e9826b23d3dbc790f1` |
| `f4-Q06/status.json` | `b83f210e5c9ca14f65c4d39bbf7a56300ad274a0b5779e921136d76f62941477` |
| `f4-Q08/contacts.md` | `35ec24c27ac38be6fd32e9c21d6703ff76310699717b2fe431d477397a33758d` |
| `f4-Q08/private/hash-record.md` | `4e391632d43fd431aa8bc837786d5bb7878c7ddbb1f6ce9946f90cfd93f62bea` |
| `f4-Q08/private/prespec.md` | `244000d109281fadfac6df6eb0cd0482f480d76e57c5aef5de1f15e34d5df782` |
| `f4-Q08/private/results.private.json` | `89c61b544a0728a44dc907b428a48bd1663c3aac579dd57294b9ec67e615a8a7` |
| `f4-Q08/public/data-f4-Q08-accounts.csv` | `7695f3d101a23ec1507e01fb341b079378c95856d210358f424c3b47fe1c97c8` |
| `f4-Q08/public/data-f4-Q08-balance.csv` | `cb93d4a29c76b21ef3161c52835d4f9beed42e6996b8599d98a05d6ddf4c9f73` |
| `f4-Q08/public/data-f4-Q08-co-use-by-voice.csv` | `0bff32b3433a4b75e92f0a74f6088ef6d5a2669f1bb411f587e61a72bffdcc1a` |
| `f4-Q08/public/data-f4-Q08-families-by-voice.csv` | `936379cee6b652d250e057ae422aee9e3581ac477445ee6820c379976e672a6a` |
| `f4-Q08/public/data-f4-Q08-primary.csv` | `81bb070023e77dd424ae2e9d9fad57f96135d69e8eea34497ad8f54303741e08` |
| `f4-Q08/public/data-f4-Q08-repertoires.csv` | `38cb6cd4430c061606ade5e16a008f4d7eea681c82894078ed559fb01c1b2598` |
| `f4-Q08/public/data-f4-Q08-strands.csv` | `1774785aebee6a280f8b00b6e4f021fd4938390c2d02c93c4db1b596186b990f` |
| `f4-Q08/public/data-f4-Q08-term-influence-primary.csv` | `48cd8061f58aff060d610a96ebc4cd2fd8fad3a8f321c01b8fd3906760a67b94` |
| `f4-Q08/public/fig-f4-Q08-families-by-voice.pdf` | `c43896d139d21e2b5cb7d4c5c42611f882bb03b69c0b7522bcc1e42d660c2df1` |
| `f4-Q08/public/fig-f4-Q08-families-by-voice.png` | `8b1990568ef116d305ad3384901e1a67e15a3367895c84b9f2bf5684cffed25a` |
| `f4-Q08/README.md` | `71584411fe208b4de98d1d893bbd10802d7a3a30c30b723c2e95d34f65e77246` |
| `f4-Q08/status.json` | `8ef3efecb02121112c6d44fbd584402e348bea2742e8f88f0d69d3c15c7c9e21` |
| `f4-Q10/contacts.md` | `e8cde4b812c3a124eebc3a8cfe83f0ecba626e3779a24fd862bf919c7ff822e3` |
| `f4-Q10/private/hash-record.md` | `5ea203d2bd10d93d9077ed778b75811cce35ec9c2438d85e6be19aeb70e80a92` |
| `f4-Q10/private/prespec.md` | `6b2c78298ffc77b61acc5759d4c14a49a6b1e6f08edf9332473b8eaaf77a6b03` |
| `f4-Q10/private/results.private.json` | `3ab9b31d2a77276856f1398c255b9e871f5522f59580f786187c505cc33f7417` |
| `f4-Q10/public/data-f4-Q10-filter.csv` | `dc38d9e78d245ee835a34284a7b9ba4a258add21333ff1d9034c637f20c1c733` |
| `f4-Q10/public/fig-f4-Q10-filter.pdf` | `be1566ba171653690918d8586f9c961cb6db7ced2d621abe1fc39a8d1e702a51` |
| `f4-Q10/public/fig-f4-Q10-filter.png` | `51460e65690db6de8927c7ed9e45b5e6c5c4183b8442ff09259c5e9e2a9d2815` |
| `f4-Q10/README.md` | `dad6bdc6d10e4d90f0c22f1ec35ba64f4f5a7b4adf5f57ace9ec62a1fea98aa0` |
| `f4-Q10/status.json` | `b5f3538a9ecd84bb1f48a437c94cd72542a48c08b239b8d733914034541d5d6e` |
| `f4-Q11/contacts.md` | `b13b2ad02c33fffdcab1eb218e0f4e7b5b7769812a6331a3e28aacd41d13172d` |
| `f4-Q11/private/hash-record.md` | `6773507a82ae938c5ff25cd45e41937e5b0f504c7293361ca312394f66b6cda3` |
| `f4-Q11/private/prespec.md` | `bb2f37def9cf969feae0bca688e2ee8b734f1879766739095e83c06aaec5b2ec` |
| `f4-Q11/private/results.private.json` | `dff556eade1c6f9b78ab91a93d37e702bf66f35559d49acc7204689b060003b5` |
| `f4-Q11/public/data-f4-Q11-accounts-by-voice.csv` | `8fa9f227e7d4d454413fcff7b8a0ae64d7f68be0f7c265a1aa578d0f5e65351b` |
| `f4-Q11/public/data-f4-Q11-by-voice.csv` | `f2ffaa7d0c26853776b5a6c2c1e84346e392aa498ba7976c61faaf45eb227df3` |
| `f4-Q11/public/fig-f4-Q11-by-voice.pdf` | `67e4f65464b5376e4af1f4f2829fedd5b041141f8fa9260d253e966c825fbe50` |
| `f4-Q11/public/fig-f4-Q11-by-voice.png` | `6e8b7232068018e381959143324a11b7c34453a97c00504f72c0673e7af4ea25` |
| `f4-Q11/README.md` | `e88cebfd1aab73d610d1455b371375d093cd42a9545fde8033d212862188f48e` |
| `f4-Q11/status.json` | `9758fe2b0885436940ba28744509872ad9c41663958ceca15f15a0af083d0be5` |
| `README.md` | `c6378f13d5c8412c0ab4c2c7f71d8cf46829af7bdd53ba8f7dca05cb171976b6` |

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these recordings and how the creators present it.
