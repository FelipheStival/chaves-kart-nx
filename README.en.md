<p align="center">
  <img src="assets/banner.jpg" alt="Chaves Kart" width="720">
</p>

<h1 align="center">Chaves Kart — Nintendo Switch (deko3d)</h1>

<p align="center"><a href="README.md">Português</a> · <b>English</b></p>

<p align="center">Unofficial port, made in Brazil, of <b>El Chavo Kart (Xbox 360, Title ID <code>475807D7</code>)</b>, running natively on Nintendo Switch through static recompilation with <b>ReXGlue</b> and <b>reNut's deko3d renderer</b> (<code>chaves.nro</code>), built with LTO and PGO.</p>

> [!IMPORTANT]
> **You need your own copy of the game.** The port ships no game files: the shaders are assembled on your computer from your copy. The release package includes `chaves.nro`, which contains the game's code recompiled for the Switch, and `shaders.patch`, with small pieces of shaders that are not in the game files.

> **New in 0.0.6:** **optional** frame generation with Lossless Scaling ([how to enable](#frame-generation-optional)). If you have an earlier version, run the `setup` again, replace the files on the SD card and keep the `user` folder.

> [!NOTE]
> The setup tool's messages are in Portuguese. This page explains each of them.

---

## Table of Contents

1. [Required game version](#required-game-version)
2. [What you need](#what-you-need)
3. [How to install](#how-to-install)
4. [Setup package and checksums](#setup-package-and-checksums)
5. [How to launch](#how-to-launch)
6. [Controls](#controls)
7. [Port menu](#port-menu)
8. [Frame generation (optional)](#frame-generation-optional)
9. [Settings](#settings)
10. [Performance](#performance)
11. [Known issues](#known-issues)
12. [How it works](#how-it-works)
13. [Credits](#credits)
14. [Legal](#legal)
15. [License](#license)

---

## Required game version

> [!IMPORTANT]
> The port was built for **one specific executable**. Another version, region or platform has different addresses and **will not work**.

| Item | Value |
|---|---|
| Game | *El Chavo Kart* |
| Platform | **Xbox 360**, disc release |
| Title ID | `475807D7` |
| Media ID | `5C2ECDD6` |
| Executable version | `0.0.0.3` (disc 1 of 1) |
| Region | free |
| Title Update | **not needed** (the port uses the disc executable) |

**Not supported:** the PlayStation 3 and Android versions.

### Check your `default.xex`

| File | Size | SHA-256 |
|---|---|---|
| `default.xex` | 30,003,200 bytes (28.61 MiB) | `1db4e96b413d5629206ffe63e73c0e1cfaca9eea24bcf6fced6db9b135ce120f` |

MD5: `7f58ca71fe661ae3fb1191d7c1bb0963`

```powershell
# Windows (PowerShell)
Get-FileHash .\default.xex -Algorithm SHA256
```

```bash
# macOS
shasum -a 256 default.xex
# Linux
sha256sum default.xex
```

---

## What you need

- A Nintendo Switch running **Atmosphère** (custom firmware).
- Your copy of *El Chavo Kart* for Xbox 360, **already extracted** to a folder. If you have an ISO image, extract it first (for example, with `extract-xiso`).
- A computer with **Windows 10 or 11 (64-bit)**, **Python 3**, about **5 GB free** and some 20 minutes. The package ships helper programs for Windows only.
- Internet on the first run: the setup downloads Microsoft's shader compiler (31 MB).
- About 2.5 GB free on the SD card.

The game folder must contain at least:

```
GameFolder/
├── default.xex
├── ChavoKartGame/
│   └── CookedXbox360/
└── Engine/
```

---

## How to install

1. Download `chaves-kart-nx-0.0.6.zip` from the [releases page](https://github.com/FelipheStival/chaves-kart-nx/releases) and extract it. Do not use "Source code": it has neither the programs nor `chaves.nro`.
2. Open `setup.bat` (or run `python setup.py` in a terminal).
3. Drag the game folder onto the window and press **Enter**.
4. Wait for the 7 steps:

   | Step | Message on screen | Meaning |
   |---|---|---|
   | 1/7 | Lendo os shaders do jogo | Reading the game's shaders |
   | 2/7 | Preparando os shaders | Preparing the shaders |
   | 3/7 | Compilando os shaders | Compiling the shaders (the longest step) |
   | 4/7 | Convertendo para o Switch | Converting for the Switch |
   | 5/7 | Empacotando | Packing |
   | 6/7 | Compilando o cache do console (evita travadas) | Compiling the console cache (less stutter) |
   | 7/7 | Montando a pasta do cartão SD | Building the SD card folder |

5. Copy the `sd/switch` folder to the **root of the SD card**.

The result:

```
sdmc:/switch/chaves-nx/
├── chaves.nro           <- the port
├── chaves.toml          <- settings
├── deko3d_glsl.bin      <- shaders, generated on your computer
├── deko3d_shaders.bin   <- precompiled cache, generated on your computer
└── game/                <- copy of your game files
```

After you play, the console creates `user/` (save data), `logs/` in the same folder, and adds newly compiled shaders to `deko3d_shaders.bin`.

> [!TIP]
> When updating the port, merge the folders and replace the files. Do not delete `user/`.

### If something goes wrong

The window shows which step failed, and the details are in `sd/setup.log`.

| Message | What to do |
|---|---|
| `não é a pasta do jogo` (not the game folder) | Pick the folder with `default.xex`, `ChavoKartGame/` and `Engine/`. |
| `não consegui baixar` (download failed) | Check your internet connection and run the setup again. |
| `o pacote do setup está incompleto` (incomplete package) | Extract the whole package again. |

### Command line options

```powershell
python setup.py --game D:\ElChavoKart --out D:\output
```

| Option | What it does |
|---|---|
| `--game` | Extracted game folder (without it, the setup asks). |
| `--out` | Where to build the SD card folder (default: `sd`, next to `setup.py`). |
| `--no-copy` | Does not copy the game files, useful to update only the port. |
| `--jobs` | How many processes to run in parallel. |
| `--logs` | The `logs` folder copied from `switch/chaves-nx/` on the card. The shaders the console compiled while you played go into `data/variants.txt` and into the cache, so they do not stutter again. |

After a few races, run it again with `--logs` and copy the new `deko3d_shaders.bin` to the card (delete the old `deko3d_shaders.bin.idx`). To contribute, send the updated `data/variants.txt`: it holds only hashes and numbers, no game data.

---

## Setup package and checksums

The setup **does not compile the port**: `chaves.nro` is prebuilt. Your computer generates the shaders and the SD card folder.

| File (inside `setup/`) | Size | SHA-256 |
|---|---|---|
| `data/chaves.nro` | 97,378,796 bytes | `0058d8e6ea3f369a046bc42c7bdd25a0184ed879c0db76a38f773652b8e25318` |
| `data/chaves.toml` | 447 bytes | `067ad9de380d2bd92442679cfd6c8d7cde9736e1a3d0225d5c2874983441b521` |
| `bin/windows/XenosRecomp.exe` | 1,398,272 bytes | `ac5a15cb27bc69c329c8aa5f073076bff561bcf04a2499e3921d07a61f885df5` |
| `bin/windows/ue3_shader_scan.exe` | 307,200 bytes | `92af532427cf33ad53f36b07f23c27df1d2c9d65f884ad85c90d31096d35d7a7` |
| `bin/windows/spirv-cross.exe` | 3,359,744 bytes | `e2192e7c4d581d0d7284e6e94a0e4a3a7ed08497c838398ed7e1234ddb68a0f5` |
| `bin/windows/zstd.exe` | 888,320 bytes | `945c0730da9469d4c62f026aecb761adb6be37553031a454567e5db745ccc491` |
| `bin/windows/uam.exe` | 2,447,872 bytes | `a2d754dae2ef460c55b3becce0c78e7ee26b32d7598007a0f37c83e8a1bc4a05` |

---

## How to launch

> [!IMPORTANT]
> **Applet mode does not work** (Homebrew Menu opened from the Album): not enough memory.

1. On the Switch home menu, pick an installed game.
2. Hold **R** while opening it, to enter the Homebrew Menu in **application mode**.
3. Choose **Chaves Kart**.

---

## Controls

Buttons follow the **position** of the Xbox 360 controller, and the in-game icons are the Xbox ones.

| Switch | Xbox 360 button | In the race |
|---|---|---|
| Left stick | Left stick | Steer |
| `ZR` | `RT` | Accelerate |
| `ZL` | `LT` | Brake / reverse |
| `B` (bottom) | `A` | Jump / confirm in menus |
| `Y` (left) | `X` | Use item |
| `X` (top) | `Y` | Look back |
| `A` (right) | `B` | Boost / back in menus |
| `+` | `Start` | Pause |
| `−` | `Back` | Back |

To make the buttons follow the **letter** instead (Switch `A` acting as `A`), add to `chaves.toml`:

```toml
input_xbox_layout = false
```

---

## Port menu

Press both sticks in (**L3 + R3**) at any time to open the menu. While it is open, button presses do not reach the game.

| Button | In the menu |
|---|---|
| D-pad or left stick, up and down | Choose an option |
| D-pad or left stick, left and right | Change the value |
| `L` / `R` | Switch tabs |
| `+` | Close and save |

The tabs are **Settings**, **Achievements** and **each player's controls** (1 to 4), where buttons can be remapped.

**Settings** has, among others: frame rate cap, fixed and dynamic resolution (handheld and TV separately), anti-aliasing, upscaling filter, brightness, rumble, language, the buttons that open the menu and how it looks.

Changes are written to `chaves.toml` when the menu closes. Resolution and MSAA apply on closing; options marked with `*` take effect after restarting the game.

---

## Frame generation (optional)

With **Lossless Scaling** (a paid Steam program), the port can show 60 fps from 30 real frames. It ships **off**. Without these files the game runs as usual and the option does not appear in the menu.

1. Buy Lossless Scaling on Steam.
2. In your library, right-click it, open **Properties → Betas** and choose **`lsfg-vk`**. The other branches do not work.
3. Install [Node.js](https://nodejs.org).
4. Run `setup.bat`. When it asks for `Lossless.dll`, drag the file in (usually in `C:\Program Files (x86)\Steam\steamapps\common\Lossless Scaling`).
5. Copy the `sd/switch` folder to the card. The files go to `switch/chaves-nx/lsfg`.
6. In the game, press **L3 + R3** and set "Frame generation (LSFG)" to **30 x2**, with LSFG quality on **Performance**.

Tested only in handheld mode and briefly: with **30 x2 / Performance** the console showed 58 to 60 fps, with the resolution between 612 and 648 lines. **Quality** mode did not keep up. Do not share the DLL or the generated files.

---

## Settings

| Key | What it does |
|---|---|
| `banjo_renut_dynamic_resolution_handheld` | In handheld mode, lowers the resolution on heavy scenes. On by default. |
| `input_xbox_layout` | `true` (default): buttons by position. `false`: by letter. |
| `banjo_renut_dynamic_gpu_ms` | GPU time per frame that dynamic resolution aims for. Ships as `27.0`. |
| `frame_cap` | Frame limit. Ships as `"30"`; `"Off"` removes it. |
| `banjo_renut_upscale_filter` | Upscaling filter of the 3D image. Ships as `5` (FSR Lite); `0` is bilinear. |
| `input_menu_combo` | Buttons that open the port menu. Ships as `"LSTICK+RSTICK"` (L3 + R3); `+` closes it. |
| `log_level` | How much the port writes to `logs/`. Ships as `info`. |

The disc has Brazilian Portuguese, Spanish (Mexico and Spain) and English. In testing, the game started in **Brazilian Portuguese**.

---

## Performance

Capped at **30 FPS** in handheld mode. Some tracks still drop to about 25 because the CPU cannot keep up; dynamic resolution does not help there. TV mode has not been tested in this version.

---

## Known issues

- The setup precompiles part of the shaders on your computer. The console compiles the rest the first time they appear, with short stutters, and saves them to the SD card.

---

## How it works

1. ReXGlue's code generator turns the Xbox 360 PowerPC executable into C++.
2. Optimisation passes rewrite that C++ (registers into local variables, redundant writes removed).
3. reNut's renderer hooks replace the game's Direct3D calls with deko3d.
4. The game's shaders are translated to the Switch format.
5. devkitA64 builds everything for ARM64, with LTO and PGO trained on the game itself.

---

## Credits

This port only exists thanks to **reNut**.

- [**reNut**](https://github.com/masterspike52/reNut), by masterspike52 and team: the Direct3D renderer.
- [**renut_nx_ultimate_base**](https://github.com/ChanseyIsTheBest/renut_nx_ultimate_base), by ChanseyIsTheBest: the base of this port, with the deko3d renderer and the fixes gathered from many ports.
- [**ReXGlue SDK**](https://github.com/rexglue/rexglue-sdk), by Tom Clay, with parts of [**Xenia**](https://xenia.jp): static recompilation.
- [**XenosRecomp**](https://github.com/hedge-dev/XenosRecomp), by hedge-dev and contributors: shader translation.
- [**nfsmw-nx**](https://github.com/StevensND/nfsmw-nx), by StevensND: the Switch layer and the PGO method.
- **plume**, **deko3d**, **uam**, **libnx** and **devkitPro**.

Full list in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

## Legal

A **free** fan project, not affiliated with or endorsed by the owners of *El Chavo* / *Chaves*, the game's developers, Microsoft or Nintendo. All trademarks and characters belong to their owners. The logo image comes from the original game.

Running homebrew requires custom firmware, and a modded console may be banned if used online. Use at your own risk.

---

## License

GPL-3.0 for the port's code ([`LICENSE`](LICENSE)). The SDK is BSD-3-Clause and XenosRecomp is MIT. reNut has no license file. See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
