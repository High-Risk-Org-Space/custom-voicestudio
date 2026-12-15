# VoiceStudio — License Notice

## Abbreviation

AGPL-3.0-only

## Notice

Copyright 2024-present Palash Debnath and VoiceStudio contributors.

VoiceStudio is **free and open-source software, licensed under the GNU
Affero General Public License, Version 3 (AGPL-3.0)**. You are free to use,
copy, modify, and redistribute it. That **includes commercial and internal
business use** of the application itself. Model weights, tokenizers, and other
third-party assets retain their own terms; this application license does not
grant or summarize rights under those separate terms.

Because this is the **Affero** GPL, one additional obligation applies: if you
modify VoiceStudio and make that modified version available to others over
a network, you must also offer those users the complete corresponding source
code of your modified version under these same AGPL-3.0 terms. See the full
text in [`LICENSE`](LICENSE).

Commercial use under the AGPL-3.0 is free. What is paid is a **commercial
license** for organizations that want to embed VoiceStudio in a closed-source or
proprietary product or service without the AGPL-3.0 copyleft obligations, and
the VoiceStudio Pro features. See the plans at <https://voicestudio.sh/pro>; for
other inquiries contact `hi@voicestudio.sh`.

Contributors license their contributions to Yupcha Softwares Private Limited,
the company that maintains VoiceStudio, under the
[Contributor License Agreement](.github/CLA-1.0.md). While a contribution is
in the public repository, it stays available there under the AGPL-3.0 or
another OSI-approved licence (CLA section 4).

(This Notice is a plain-language summary; the binding terms are the full GNU
AGPL-3.0 text in [`LICENSE`](LICENSE).)

### Scope

These terms cover the VoiceStudio application — the Electron desktop and web
app (`electron/`), its native desktop helper (`native/`), the FastAPI backend
(`backend/`), the unified command package (`cli/`), and supporting build / packaging files (`scripts/`, `deploy/`,
`.github/`). Electron components adapted from T3 Code keep their MIT notice in
`electron/T3CODE-LICENSE.txt`.

The bundled `omnivoice/` Python package — the underlying TTS model by Han Zhu —
is **separately licensed under Apache License 2.0** by its upstream authors and
is not relicensed here. Apache License 2.0 is compatible with, and may be
combined under, the GNU AGPL-3.0. See `pyproject.toml`.

Downloaded model weights are not relicensed by VoiceStudio. The default
`k2-fsa/OmniVoice` model card identifies its code as Apache-2.0 and pretrained
weights as CC-BY-NC. Its `audio_tokenizer/LICENSE` contains separate Boson
Higgs Audio 2 and Meta Llama community terms. A commercial license for
VoiceStudio-owned code does not replace any of those terms.

The maintained About panel displays selected model credits and required literal
Higgs Audio and Llama attribution text. See [model credit sources](docs/model-credits.md)
for evidence and remaining gaps. These visible credits do not establish complete
notice compliance or permission for a particular use.

The [model licence records](backend/config/model_licenses.json) distinguish
inspected non-commercial terms from unreviewed upstream metadata. A false
commercial-use flag includes unresolved review; it is not a claim that every
listed model forbids commercial use. No commercial clearance is asserted by
the initial inventory.

The Model Manager's versioned notices distinguish commercial model use,
commercial output use, redistribution and voice/recording consent. An unknown
assessment is not permission and is not a finding that all uses are prohibited.
Evidence for one revision or conversion does not automatically cover another.

The optional [reviewed-file workflow](docs/licensing/model-review-workflow.md)
records a local acknowledgement of the displayed notice and exact evidence.
It does not accept agreements with a provider, grant provider access, grant
commercial rights, verify voice consent or add a waiver. It does not alter
rights granted by the application's AGPL licence. Existing engine settings and
ordinary download/first-use paths remain separate and unchanged; no production
model currently has the complete evidence needed for this reviewed workflow.

Third-party dependencies retain their own licenses. See `bun.lock`, `uv.lock`,
and `native/desktop-bridge/Cargo.lock` for the resolved set.

The desktop's terminal command bundles a Python interpreter using PyInstaller
(build pin in `electron/cli-bundle.mjs`). Interpreter and bootloader notices ship
under `resources/cli/_internal/licenses` (`Contents/Resources` on macOS).

The locked PyAV 15.1.0 wheel is **not bundled in the installer**. On first-run
setup the app downloads it, hash-pinned by `uv.lock`, from PyPI (or a public
PyPI file mirror) as a transitive dependency of faster-whisper. That wheel
bundles FFmpeg 7.1.1 libraries plus x264 and x265 shared libraries; PyAV's own
BSD-3-Clause licence does not describe those binaries' terms. The FFmpeg
libraries report LGPL-3.0-or-later (`--enable-version3`); x264 and x265 are
GPL-2.0-or-later, so the wheel's FFmpeg/codec combination is treated here as
GPL-3.0-or-later, which combines with this AGPL-3.0 application under AGPL-3.0
section 13. Corresponding source and build recipe for the exact binaries:
PyAV 15.1.0 <https://github.com/PyAV-Org/PyAV/tree/v15.1.0>, build recipe
<https://github.com/PyAV-Org/pyav-ffmpeg/tree/f665a9654da201e8d5c9ec2b7597ae90fbdedba5>,
FFmpeg 7.1.1 <https://ffmpeg.org/releases/ffmpeg-7.1.1.tar.xz>, x264 commit
`32c3b801191522961102d4bea292cdb61068d0dd`
<https://code.videolan.org/videolan/x264/-/archive/32c3b801191522961102d4bea292cdb61068d0dd/x264-32c3b801191522961102d4bea292cdb61068d0dd.tar.bz2>,
x265 4.1 <https://bitbucket.org/multicoreware/x265_git/downloads/x265_4.1.tar.gz>.
Licence texts: <https://www.gnu.org/licenses/gpl-3.0.txt> and
<https://www.gnu.org/licenses/lgpl-3.0.txt>. The
[wheel audit](docs/licensing/pyav-15.1.0-audit.md) records hashes, build flags,
the upstream licence-label patch, and the distribution verdict. Anyone who
redistributes the wheel itself (for example by bundling a preinstalled Python
environment) takes on the GPL/LGPL notice and corresponding-source duties for
those binaries; this installer does not redistribute them.

Two further FFmpeg sources are likewise **not bundled in the installer**
and are obtained only at runtime. (1) The locked `imageio-ffmpeg` 0.6.0
wheel (a direct dependency in `pyproject.toml`, hash-pinned in `uv.lock`)
is downloaded from PyPI (or a public PyPI file mirror) during first-run
`uv sync`, like the PyAV wheel above; its Python wrapper is
BSD-2-Clause, but the platform wheel also carries a static `ffmpeg`
executable (no `ffprobe`), which the backend resolves via
`imageio_ffmpeg.get_ffmpeg_exe()` and runs as a subprocess. (2) When no
usable ffmpeg/ffprobe resolves, first-run setup (or the media-tools
acquire action) downloads the pinned static ffmpeg/ffprobe 8.0 zip for
the platform from `zackees/ffmpeg_bins` at commit
`df95abcb0ce6efff710dda5ef28a2f6f1dc21493`, verifies its size and
SHA-256 against constants in `backend/services/media_tools.py`, and
extracts only the two executables into a user-writable data directory.
Neither download is conveyed with the installer, so the conveyance
duties for those binaries rest with their distributors; this notice
records their terms and source pointers. FFmpeg itself is
LGPL-2.1-or-later, but a build configured with `--enable-gpl` (as
static builds carrying GPL codecs such as libx264/libx265 are) is
GPL-2.0-or-later, `--enable-version3` upgrades that to
GPL-3.0-or-later, and a `--enable-nonfree` build is not redistributable
at all; the exact terms of a given binary are set by its build
configuration, reported by `ffmpeg -version`. See
<https://ffmpeg.org/legal.html> for the licence analysis, licence texts
at <https://www.gnu.org/licenses/gpl-3.0.txt> and
<https://www.gnu.org/licenses/lgpl-3.0.txt>, FFmpeg source at
<https://ffmpeg.org/releases/> (8.0:
<https://ffmpeg.org/releases/ffmpeg-8.0.tar.xz>), the `imageio-ffmpeg`
project at <https://github.com/imageio/imageio-ffmpeg> (BSD-2-Clause
wrapper; wheel binaries are upstream static builds pinned there), and
the pinned `ffmpeg_bins` tree at
<https://github.com/zackees/ffmpeg_bins/tree/df95abcb0ce6efff710dda5ef28a2f6f1dc21493/v8.0>.
Anyone who redistributes either binary — for example by bundling a
preinstalled Python environment containing the `imageio-ffmpeg` wheel,
or by shipping the `ffmpeg_bins` executables inside an app bundle (the
Mac App Store media staging in `scripts/stage_mas_media.py` is private
validation only, marked not redistribution-approved) — takes on the
GPL/LGPL notice and corresponding-source duties for the exact build
shipped, and must first confirm that build is not `--enable-nonfree`.

Voice-gallery content is **not bundled in the installer** and is not part of
this source tree (there is no gallery submodule). Pre-rendered voice previews,
community gallery items, and dubbing demo clips are downloaded at runtime, only
after the user opts in or opens the gallery, from the separate gallery content
repository <https://github.com/debpalash/voicestudio-gallery> (formerly
`omnivoice-gallery`). That repository's tooling and docs are MIT; each gallery
item carries its own `license` field in its manifest (designed presets are
OpenRAIL-M; community recorded voices are CC-BY-4.0 or as declared per item),
and the app surfaces the per-item author and licence. Those terms govern the
downloaded content; this application's AGPL-3.0 licence does not relicense it,
and no gallery source needs to accompany the installer because none of it is
conveyed with the installer.

### Reference

The full canonical text of the GNU Affero General Public License, Version 3 is
reproduced verbatim in [`LICENSE`](LICENSE). The authoritative copy lives at
<https://www.gnu.org/licenses/agpl-3.0.txt>.

> **Why this notice is a separate file:** `LICENSE` must contain the verbatim
> AGPL-3.0 text and nothing else, so GitHub's license detection (and the
> corporate license scanners that gate adoption) can identify it as
> `AGPL-3.0-only` rather than falling back to "Other" / `NOASSERTION`.

