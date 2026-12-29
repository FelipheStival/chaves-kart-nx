<p align="center">
  <img src="assets/banner.jpg" alt="Chaves Kart" width="720">
</p>

<h1 align="center">Chaves Kart — Nintendo Switch (deko3d) 🇧🇷</h1>

<p align="center"><b>Português</b> · <a href="README.en.md">English</a></p>

<p align="center">Port não oficial, feito no Brasil, de <b>El Chavo Kart (Xbox 360, Title ID <code>475807D7</code>)</b>, rodando nativo no Nintendo Switch por recompilação estática com <b>ReXGlue</b> e o renderizador <b>deko3d do reNut</b> (<code>chaves.nro</code>), compilado com LTO e PGO.</p>

> [!IMPORTANT]
> **Você precisa da sua própria cópia do jogo.** O port não traz os arquivos do jogo: os shaders são montados no seu computador, a partir da sua cópia. O pacote da release inclui o `chaves.nro`, que contém o código do jogo recompilado para o Switch, e o `shaders.patch`, com pequenos trechos dos shaders que não estão nos arquivos do jogo.

> **Novidades na 0.0.6:** geração de quadros **opcional** com o Lossless Scaling ([como ativar](#geração-de-quadros-opcional)). Quem já tem uma versão anterior deve rodar o `setup` de novo, substituir os arquivos no cartão SD e manter a pasta `user`.

---

## Índice

1. [Versão do jogo necessária](#versão-do-jogo-necessária)
2. [O que você precisa](#o-que-você-precisa)
3. [Como instalar](#como-instalar)
4. [Pacote do setup e verificação](#pacote-do-setup-e-verificação)
5. [Como abrir no Switch](#como-abrir-no-switch)
6. [Controles](#controles)
7. [Menu do port](#menu-do-port)
8. [Geração de quadros (opcional)](#geração-de-quadros-opcional)
9. [Configuração](#configuração)
10. [Desempenho](#desempenho)
11. [Problemas conhecidos](#problemas-conhecidos)
12. [Como funciona](#como-funciona)
13. [Agradecimentos](#agradecimentos)
14. [Aviso legal](#aviso-legal)
15. [Licença](#licença)

---

## Versão do jogo necessária

> [!IMPORTANT]
> O port foi feito para **um executável específico**. Outra versão, região ou plataforma tem endereços diferentes e **não funciona**.

| Item | Valor |
|---|---|
| Jogo | *El Chavo Kart* |
| Plataforma | **Xbox 360**, versão em disco |
| Title ID | `475807D7` |
| Media ID | `5C2ECDD6` |
| Versão do executável | `0.0.0.3` (disco 1 de 1) |
| Região | livre |
| Title Update | **não precisa** (o port usa o executável do disco) |

**Não servem:** as versões de PlayStation 3 e Android.

### Confira o seu `default.xex`

| Arquivo | Tamanho | SHA-256 |
|---|---|---|
| `default.xex` | 30.003.200 bytes (28,61 MiB) | `1db4e96b413d5629206ffe63e73c0e1cfaca9eea24bcf6fced6db9b135ce120f` |

MD5: `7f58ca71fe661ae3fb1191d7c1bb0963`

Para calcular no seu computador:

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

Se o resultado for diferente, sua cópia não é a mesma usada no port.

---

## O que você precisa

- Um Nintendo Switch com **Atmosphère** (custom firmware).
- Sua cópia de *El Chavo Kart* para Xbox 360 **já extraída** em uma pasta. Se você tem uma imagem ISO, extraia antes (por exemplo, com o `extract-xiso`).
- Um computador com **Windows 10 ou 11 (64 bits)**, **Python 3**, cerca de **5 GB livres** e uns 20 minutos. O pacote traz os programas auxiliares só para Windows.
- Internet na primeira execução: o `setup` baixa o compilador de shaders da Microsoft (31 MB).
- Cerca de 2,5 GB livres no cartão SD.

A pasta do jogo precisa ter pelo menos isto:

```
PastaDoJogo/
├── default.xex
├── ChavoKartGame/
│   └── CookedXbox360/
└── Engine/
```

---

## Como instalar

1. Baixe o `chaves-kart-nx-0.0.6.zip` na [página de releases](https://github.com/FelipheStival/chaves-kart-nx/releases) e extraia em uma pasta. Não use o botão "Source code": ele não traz os programas nem o `chaves.nro`.
2. Abra o `setup.bat` (ou rode `python setup.py` no terminal).
3. Arraste a pasta do jogo para a janela e aperte **Enter**.
4. Espere as 7 etapas terminarem:

   | Etapa | O que aparece na janela |
   |---|---|
   | 1/7 | Lendo os shaders do jogo |
   | 2/7 | Preparando os shaders |
   | 3/7 | Compilando os shaders (a etapa mais demorada) |
   | 4/7 | Convertendo para o Switch |
   | 5/7 | Empacotando |
   | 6/7 | Compilando o cache do console (evita travadas) |
   | 7/7 | Montando a pasta do cartão SD |

5. Copie a pasta `sd/switch` para a **raiz do cartão SD**.

O `setup` lê os shaders dos seus arquivos, converte para o Switch e monta isto:

```
sdmc:/switch/chaves-nx/
├── chaves.nro           <- o port
├── chaves.toml          <- configuração
├── deko3d_glsl.bin      <- shaders, gerados no seu computador
├── deko3d_shaders.bin   <- cache já compilado, gerado no seu computador
└── game/                <- cópia dos arquivos do seu jogo
    ├── default.xex
    ├── ChavoKartGame/
    └── Engine/
```

Depois de jogar, o console cria na mesma pasta:

- `user/` com os seus dados salvos;
- `logs/` com os registros, úteis para relatar problemas;
- novos shaders compilados, acrescentados ao `deko3d_shaders.bin`.

> [!TIP]
> Ao atualizar o port, junte as pastas e substitua os arquivos. Não apague a pasta `user/`.

---

### Se algo der errado

A janela mostra qual etapa falhou, e os detalhes ficam em `sd/setup.log`.

| Mensagem | O que fazer |
|---|---|
| `não é a pasta do jogo` | Escolha a pasta que tem `default.xex`, `ChavoKartGame/` e `Engine/`. |
| `não consegui baixar` | Confira a internet e rode o `setup` de novo. |
| `o pacote do setup está incompleto` | Extraia o pacote inteiro outra vez. |

### Opções pelo terminal

```powershell
python setup.py --game D:\ElChavoKart --out D:\saida
```

| Opção | O que faz |
|---|---|
| `--game` | Pasta do jogo extraído (sem ela, o `setup` pergunta). |
| `--out` | Onde montar a pasta do cartão SD (padrão: `sd`, ao lado do `setup.py`). |
| `--no-copy` | Não copia os arquivos do jogo, útil para atualizar só o port. |
| `--jobs` | Quantos processos usar em paralelo. |
| `--logs` | Pasta `logs` copiada de `switch/chaves-nx/` no cartão. Os shaders que o console compilou jogando entram em `data/variants.txt` e no cache, e não travam de novo. |

Depois de umas corridas, rode de novo com `--logs` e copie o `deko3d_shaders.bin` novo para o cartão (apague o `deko3d_shaders.bin.idx` antigo). Para contribuir, envie o `data/variants.txt` atualizado: ele só tem hashes e números, sem dados do jogo.

---

## Pacote do setup e verificação

```
setup/
├── setup.bat       <- abra este
├── setup.py
├── bin/windows/    <- programas que extraem e convertem os shaders
├── data/           <- chaves.nro, chaves.toml e complementos dos shaders
└── scripts/        <- etapas da conversão
```

O `setup` **não compila o port**: o `chaves.nro` já vem pronto em `data/`. No seu computador são gerados os shaders e a pasta do cartão SD.

Para conferir se o download está íntegro:

| Arquivo | Tamanho | SHA-256 |
|---|---|---|
| `data/chaves.nro` | 97.378.796 bytes | `0058d8e6ea3f369a046bc42c7bdd25a0184ed879c0db76a38f773652b8e25318` |
| `data/chaves.toml` | 447 bytes | `067ad9de380d2bd92442679cfd6c8d7cde9736e1a3d0225d5c2874983441b521` |
| `bin/windows/XenosRecomp.exe` | 1.398.272 bytes | `ac5a15cb27bc69c329c8aa5f073076bff561bcf04a2499e3921d07a61f885df5` |
| `bin/windows/ue3_shader_scan.exe` | 307.200 bytes | `92af532427cf33ad53f36b07f23c27df1d2c9d65f884ad85c90d31096d35d7a7` |
| `bin/windows/spirv-cross.exe` | 3.359.744 bytes | `e2192e7c4d581d0d7284e6e94a0e4a3a7ed08497c838398ed7e1234ddb68a0f5` |
| `bin/windows/zstd.exe` | 888.320 bytes | `945c0730da9469d4c62f026aecb761adb6be37553031a454567e5db745ccc491` |
| `bin/windows/uam.exe` | 2.447.872 bytes | `a2d754dae2ef460c55b3becce0c78e7ee26b32d7598007a0f37c83e8a1bc4a05` |

---

## Como abrir no Switch

> [!IMPORTANT]
> **O modo applet não funciona** (abrir o Homebrew Menu pelo Álbum): falta memória.

1. No menu do Switch, escolha um jogo instalado.
2. Segure **R** enquanto abre o jogo, para entrar no Homebrew Menu em **modo aplicativo**.
3. Escolha **Chaves Kart**.

---

## Controles

Os botões seguem a **posição** do controle de Xbox 360, e os ícones que aparecem no jogo são os do Xbox.

| Switch | Botão do Xbox 360 | Na corrida |
|---|---|---|
| Analógico esquerdo | Analógico esquerdo | Virar |
| `ZR` | `RT` | Acelerar |
| `ZL` | `LT` | Frear / ré |
| `B` (embaixo) | `A` | Pular / confirmar nos menus |
| `Y` (esquerda) | `X` | Usar item |
| `X` (em cima) | `Y` | Olhar para trás |
| `A` (direita) | `B` | Turbo / voltar nos menus |
| `+` | `Start` | Pausar |
| `−` | `Back` | Voltar |

Se preferir que os botões sigam a **letra** (o `A` do Switch agindo como `A`), acrescente ao `chaves.toml`:

```toml
input_xbox_layout = false
```

---

## Menu do port

Segure os dois analógicos para dentro (**L3 + R3**) a qualquer momento para abrir o menu. Enquanto ele está aberto, os botões não vão para o jogo.

| Botão | O que faz no menu |
|---|---|
| Direcional ou analógico esquerdo, para cima e para baixo | Escolhe a opção |
| Direcional ou analógico esquerdo, para os lados | Muda o valor |
| `L` / `R` | Troca de aba |
| `+` | Fecha e salva |

As abas são **Configurações**, **Conquistas** e os **controles de cada jogador** (1 a 4), onde dá para remapear os botões.

Em **Configurações** estão, entre outras: limite de quadros, resolução fixa e dinâmica (portátil e TV separadas), anti-aliasing, filtro de ampliação, brilho, vibração, idioma, os botões que abrem o menu e a aparência dele.

As mudanças são gravadas no `chaves.toml` quando o menu fecha. A resolução e o MSAA são aplicados ao fechar; as opções marcadas com `*` só valem depois de reiniciar o jogo.

---

## Geração de quadros (opcional)

Com o **Lossless Scaling** (programa pago da Steam), o port pode mostrar 60 fps a partir de 30 quadros reais. Vem **desligada**. Sem esses arquivos o jogo funciona normalmente, e a opção nem aparece no menu.

1. Compre o Lossless Scaling na Steam.
2. Na biblioteca, clique com o botão direito nele, vá em **Propriedades → Betas** e escolha **`lsfg-vk`**. Os outros canais não funcionam.
3. Instale o [Node.js](https://nodejs.org).
4. Rode o `setup.bat`. Quando ele pedir o `Lossless.dll`, arraste o arquivo (normalmente em `C:\Program Files (x86)\Steam\steamapps\common\Lossless Scaling`).
5. Copie a pasta `sd/switch` para o cartão. Os arquivos ficam em `switch/chaves-nx/lsfg`.
6. No jogo, aperte **L3 + R3** e escolha **30 x2** em "Geração de fotogramas (LSFG)", com a qualidade em **Desempenho**.

Testado só no modo portátil e por pouco tempo: com **30 x2 / Desempenho** o console mostrou 58 a 60 fps, com a resolução entre 612 e 648 linhas. O modo **Qualidade** não se sustentou. Não compartilhe a DLL nem os arquivos gerados.

---

## Configuração

O arquivo `chaves.toml` já vem ajustado. Os itens que mais interessam:

| Chave | O que faz |
|---|---|
| `banjo_renut_dynamic_resolution_handheld` | No modo portátil, baixa a resolução quando a cena pesa. Vem ligado. |
| `banjo_renut_dynamic_gpu_ms` | Tempo de GPU por quadro que a resolução dinâmica tenta manter. Vem em `27.0`. |
| `frame_cap` | Limite de quadros. Vem em `"30"`; `"Off"` desliga. |
| `banjo_renut_upscale_filter` | Filtro de ampliação da imagem 3D. Vem em `5` (FSR Lite); `0` é bilinear. |
| `input_menu_combo` | Botões que abrem o menu do port. Vem em `"LSTICK+RSTICK"` (L3 + R3); `+` fecha. |
| `input_xbox_layout` | `true` (padrão): botões por posição. `false`: por letra. |
| `log_level` | Quanto o port registra em `logs/`. Vem em `info`. |

O disco traz português do Brasil, espanhol (México e Espanha) e inglês. Nos testes, o jogo abriu em **português do Brasil**.

---

## Desempenho

Travado em **30 FPS** no modo portátil. Algumas pistas ainda caem para cerca de 25, porque o processador não acompanha; a resolução dinâmica não resolve esses casos. O modo TV ainda não foi testado nesta versão.

---

## Problemas conhecidos

- O `setup` já compila parte dos shaders no seu computador. Os que faltam são compilados pelo console na primeira vez que aparecem, com travadas curtas, e ficam salvos no cartão SD.

---

## Como funciona

1. O gerador de código do ReXGlue converte o executável PowerPC do Xbox 360 em C++.
2. Os passes de otimização reescrevem esse C++ (registradores em variáveis locais, escritas redundantes removidas).
3. Os ganchos do renderizador reNut substituem as chamadas Direct3D do jogo por deko3d.
4. Os shaders do jogo são traduzidos para o formato do Switch.
5. O devkitA64 compila tudo para ARM64, com LTO e PGO treinado no próprio jogo.

---

## Agradecimentos

Este port só existe por causa do **reNut**. Obrigado!

- [**reNut**](https://github.com/masterspike52/reNut), de masterspike52 e equipe: o renderizador Direct3D.
- [**renut_nx_ultimate_base**](https://github.com/ChanseyIsTheBest/renut_nx_ultimate_base), de ChanseyIsTheBest: a base deste port, com o renderizador deko3d e as correções reunidas de muitos ports.
- [**ReXGlue SDK**](https://github.com/rexglue/rexglue-sdk), de Tom Clay, com partes do [**Xenia**](https://xenia.jp): a recompilação estática.
- [**XenosRecomp**](https://github.com/hedge-dev/XenosRecomp), de hedge-dev e colaboradores: a tradução dos shaders.
- [**nfsmw-nx**](https://github.com/StevensND/nfsmw-nx), de StevensND: a camada do Switch e o método de PGO.
- **plume**, **deko3d**, **uam**, **libnx** e **devkitPro**.

A lista completa, com todos os ports que contribuíram para a base, está em [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

## Aviso legal

Projeto de fãs, **gratuito**, sem afiliação nem endosso dos donos de *El Chavo* / *Chaves*, dos desenvolvedores do jogo, da Microsoft ou da Nintendo. Todas as marcas e personagens pertencem aos seus donos. A imagem do logo é do jogo original.

Rodar homebrew exige custom firmware, e um console modificado pode ser banido se usado online. Use por sua conta e risco.

---

## Licença

GPL-3.0 para o código do port ([`LICENSE`](LICENSE)). O SDK é BSD-3-Clause e o XenosRecomp é MIT. O reNut não tem arquivo de licença. Veja [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
