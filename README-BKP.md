# AttackFrameOS - Warmachine (DragonOS Noble build)

A cyberpunk penetration-testing distro: an **Ubuntu** base with a neon-HUD **GNOME** desktop, and two tool layers that run side by side as **Docker** containers — the full **Kali** repository and the full **BlackArch** repository. All artwork is original.

```
 ▄▀█ ▀█▀ ▀█▀ ▄▀█ █▀▀ █▄▀ ▞▞ █▀▀ █▀█ ▄▀█ █▀▄▀█ █▀▀
 █▀█  █   █  █▀█ █▄▄ █ █ ▞▞ █▀  █▀▄ █▀█ █ ▀ █ ██▄
```

## Why containers?

Kali is Debian (`.deb`/apt) and BlackArch is Arch (`.pkg.tar.zst`/pacman). Their packages can't share one root filesystem without breaking each other's libraries, and neither should break the host. AttackFrame keeps the host a clean Ubuntu LTS and puts each tool distro in its own box:

| Layer | Source | How | On the ISO |
| --- | --- | --- | --- |
| Host | **Ubuntu** (24.04 LTS by default) + GNOME | apt, casper live boot | desktop, drivers, Docker, distrobox |
| Kali | **kali-rolling** (every Kali metapackage) | distrobox `kali` on Docker — host network, raw sockets, shared `$HOME`, display | curated core image, baked in |
| BlackArch | **Arch + BlackArch** (~2,800 tools, 50+ categories) | distrobox `blackarch` on Docker — same | curated core image, baked in |

Both images ship pre-built inside the ISO (`/usr/share/attackframe/images/*.tar`) and are loaded into Docker the first time a box is created, so it works offline. Tools listed in `tools.tsv` get a shim in `/usr/local/bin`, so `nmap`, `sudo nmap`, `burpsuite`, `katana` … work straight from the host shell and the app grid. Anything else: `kali <cmd>` / `blackarch <cmd>`.

## Build

Needs Docker with the Compose plugin (`sudo apt install docker.io docker-buildx docker-compose-v2`), ~60 GB free disk, a few GB RAM, and a good connection. Works on any Linux host. `build.sh` uses your Docker daemon directly if you're in the `docker` group, otherwise it re-runs itself with sudo.

The build runs in a privileged Ubuntu builder container defined in `docker-compose.yml` (`docker compose run --rm builder`). The builder uses your host's Docker daemon (socket mount) to build the Kali and BlackArch images, so they stay cached between builds.

```bash
./build.sh
```

| Variable | Default | Meaning |
| --- | --- | --- |
| `TOOLSET` | `core` | `minimal` = no images (pulled on first use) · `core` = curated Kali + BlackArch images · `large` = `kali-linux-default` + whole BlackArch groups in `BA_GROUPS` |
| `UBUNTU_SUITE` | `noble` | Ubuntu release to build on (e.g. `resolute` for 26.04) |
| `UBUNTU_MIRROR` | archive.ubuntu.com | apt mirror for the host system |
| `KERNEL_PKG` | `linux-generic-hwe-24.04` on noble | kernel metapackage |
| `KALI_META` | — | extra Kali metapackage baked into the Kali image |
| `BA_GROUPS` | recon webapp exploitation cracker wireless | groups used by `TOOLSET=large` |
| `STRAP_SHA1` | — | enforce BlackArch `strap.sh` checksum (published on blackarch.org/downloads) |
| `SQUASHFS_LEVEL` | `15` | zstd level for the root filesystem |

The ISO and its `.sha256` land in `out/`. Package names that vanish from the repos are skipped with a warning (inside the images they're logged to `/var/log/attackframe-skipped.txt`). Work files live in `.work/`, download caches in `.cache/` (both git-ignored).

Test it in a VM:

```bash
qemu-system-x86_64 -enable-kvm -m 8G -smp 4 -cdrom out/attackframe-*.iso -vga virtio -display gtk,gl=on
# UEFI: add  -bios /usr/share/ovmf/OVMF.fd
```

## Using it

The live session auto-logs in as `ghost` (passwordless sudo and the `docker` group, live only). On the live ISO Docker's storage lives in RAM, and a baked image is copied into it the first time its box is used. Loading an image briefly needs about twice its size in RAM, and the core Kali image is several GB. On a live USB, either give the machine plenty of RAM or let Docker use a disk instead:

```bash
# once: make a partition (on the boot USB's free space or any disk) and label it AF-DOCKER
sudo mkfs.ext4 -L AF-DOCKER /dev/sdX3
```

At boot, AttackFrame puts Docker's storage on a partition labelled `AF-DOCKER` when it finds one, so images load to disk and the boxes persist across live boots. An installed system doesn't need any of this.

| Command | What it does |
| --- | --- |
| `attackframe-arsenal menu` | interactive manager (also the **AttackFrame Arsenal** app) |
| `attackframe-arsenal status` | state of both boxes |
| `attackframe-arsenal install ba:webapp kali:tools-wireless katana` | install into either layer (bare names: BlackArch category → BlackArch, else Kali) |
| `attackframe-kali setup` [core\|default\|large\|everything\|top10\|tools-*] | create/extend the Kali box |
| `attackframe-blackarch setup` [core\|&lt;category&gt;\|full] | create/extend the BlackArch box |
| `kali <tool>` / `kali` | run a Kali tool / open a Kali shell |
| `blackarch <tool>` / `blackarch` (`ba`) | run a BlackArch tool / open a BlackArch shell |
| `attackframe-kali export <bin>` | put any box binary on the host PATH (`attackframe-blackarch export` likewise) |
| `attackframe-box sync` | re-index both boxes, rewrite shims + app-grid launchers |
| `target 10.10.11.5` | set the engagement target (shown in prompt + top-bar HUD, `$TGT`) |
| `lhost` | your VPN IP if a tunnel is up, else LAN IP (`$LHOST`) |
| `scan`, `fullscan` | nmap presets against `$TGT` |

`sudo <tool>` runs the tool as root inside its box (raw sockets, monitor mode, privileged ports).

### Install to disk

From the live session:

```bash
sudo attackframe-install /dev/sda --user ghost
```

Wipes the disk (GPT: BIOS-boot + 512 MiB EFI + ext4 root), copies the live system including the baked Kali/BlackArch images, creates your user and installs GRUB for both UEFI and legacy BIOS. UEFI boot works with Secure Boot on (Ubuntu's signed shim, GRUB and kernel), for both the ISO and the installed system. Your user is added to the `docker` group so the boxes and app-grid launchers work without a password prompt. Membership of `docker` is root-equivalent; add `--no-docker-group` to leave it out, in which case the boxes run through sudo.

## The look

-   **Palette** — void `#05070d`, cyan `#00f0ff`, magenta `#ff2bd6`, yellow `#f5ff3b`, ice `#c8f7ff`
-   **Shell theme** — built at boot from the stock GNOME dark theme + `overrides.css` (rebuilt by an apt hook after GNOME upgrades)
-   **HUD extension** — top bar shows `◢ LAN │ VPN │ TGT`, click to copy any of them
-   **App grid** — tools grouped into folders `01 // RECON` … `10 // PIVOT+C2` with hex icons; each launcher notes which box it runs in
-   **Terminal** — neon gnome-terminal profile, JetBrains Mono Nerd Font, operator prompt + banner showing both boxes
-   **GTK** — libadwaita/adw-gtk3 recoloured to match; Papirus-Dark icons; neon-framed overview dash

## Layout

```
build.sh                       host entry point (checks Docker, runs the builder via Docker Compose)
docker-compose.yml             the privileged Ubuntu builder service
scripts/build-in-container.sh  debootstrap + casper rootfs, layer images, squashfs, hybrid GRUB ISO
containers/kali/Containerfile       Kali layer image
containers/blackarch/Containerfile  Arch + BlackArch (strap.sh) layer image
packages/base.txt              Ubuntu base / live / installer packages
packages/desktop.txt           GNOME desktop + shell tools
packages/kali-core.txt         tools baked into the Kali image
packages/blackarch-core.txt    tools baked into the BlackArch image
scripts/gen-assets.py          regenerates assets/*.svg
scripts/gen-wallpapers{,2,3}.py  regenerate the 50-wallpaper pack
scripts/gen-wallpapers-sigint.py Warmachine SIGINT wallpapers (af-sig-*)
scripts/gen-sigint-icons.py      SDR / wardriving icons for both icon themes
scripts/install-sigint.sh        add the Warmachine radio layer to an installed DragonOS Noble
packages/sigint.txt            SDR / SIGINT / wardriving packages for the host
scripts/render-wallpapers.sh   renders the pack to 4K PNGs in assets/wallpapers/png/
assets/                        wallpaper, boot splash, icons (SVG sources)
profile/airootfs/              files overlaid on the Ubuntu root filesystem
```

Use only on systems you own or are authorised to test.

## Warmachine: DragonOS Noble base (SDR / SIGINT / wardriving)

This branch builds **AttackFrame Warmachine**. In place of a plain debootstrapped Ubuntu it starts from the **DragonOS Noble** live image (Ubuntu 24.04 + a full SDR stack), puts the AttackFrame GNOME desktop on top, and adds a radio layer. Kali and BlackArch still run as Docker boxes. Radio tools run **natively** on the host, because they need USB radios, GPS and low latency. When a tool exists both natively and in a box, the native one wins.

```bash
./build.sh                                   # BASE=dragonos SIGINT=1 TOOLSET=core
DRAGONOS_ISO=.cache/dragonos/DragonOS_Noble_R9.iso ./build.sh   # reuse an ISO you already downloaded
BASE=ubuntu ./build.sh                       # the original Ubuntu AttackFrame
```

| Variable | Default | Meaning |
| --- | --- | --- |
| `BASE` | `dragonos` | `dragonos` = unpack the DragonOS Noble ISO's root filesystem · `ubuntu` = debootstrap |
| `SIGINT` | `1` | install `packages/sigint.txt` + the Warmachine tools, icons and launchers |
| `DRAGONOS_URL` | SourceForge `DragonOS_Noble_R9.iso` | where to download the base ISO (cached in `.cache/dragonos/`, resumable) |
| `DRAGONOS_ISO` | — | use a local ISO instead (must be inside this repo) |
| `DRAGONOS_SHA256` | published `.sha256` | expected checksum; the build stops on a mismatch |

Budget about **100 GB** free disk: a 4 GB ISO, a ~15 GB DragonOS root, GNOME and the two tool images. With `BASE=dragonos` the kernel comes from DragonOS. GDM + GNOME become the default session, and DragonOS's LXQt session stays installed as a fallback. snapd is removed and Firefox comes from Mozilla's apt repo, as on the Ubuntu build. Output: `out/attackframe-warmachine-<date>-amd64.iso`.

**Packages** (`packages/sigint.txt`) come from Ubuntu noble, the **DragonOS Noble PPA** (`alphafox02.github.io/noble_ppa`: SDR++, SDRangel, gqrx, FALCON, JTDX, QLog, SDRconnect …) and the **Kismet** repo. Each line can name a binary. If DragonOS already built that binary from source, the apt package is skipped so the source build isn't shadowed.

| Folder | Tools (launchers appear only for what's installed — `profile/airootfs/usr/share/attackframe/sigint.tsv`) |
| --- | --- |
| `11 // SDR` | Gqrx, SDR++, SDRangel, CubicSDR, GNU Radio Companion, Inspectrum, URH, CyberEther, SDRconnect, SDRReceiver, HackRF tools, bladeRF, Signal SDR Pro, Spectrum Sweep, SoapySDR probe, SDR Doctor |
| `12 // WARDRIVE` | Wardrive, Wi-Fi Adapters, WiFi Pineapple, Kismet Web UI, GPS Status, WiGLE Export, Airodump-ng, Wavemon, horst, hcxdumptool, Ubertooth, BTScanner, GpsPrune, Viking |
| `13 // SIGINT` | rtl_433, dump1090, multimon-ng, Dire Wolf, gr-gsm, FALCON, LTE Cell Scanner, SDRTrunk, DSD-FME, Kalibrate, AIS-catcher, welle.io, RfCat (YARD Stick One) |
| `14 // HAM+SAT` | SatDump, Gpredict, GNSS-SDR, WSJT-X, JTDX, JS8Call, Fldigi, QSSTV, QLog, CHIRP, Xastir, FreeDV |
| `15 // DEVICES` | qFlipper, Flipper CLI, USB Rubber Ducky encoder |

DragonOS's own menu entries for the same programs are hidden in GNOME only (LXQt keeps them). The icon themes also cover the upstream icon names (`gqrx`, `sdrpp`, `gnuradio-grc`, `wsjtx_icon` …), so stock launchers match the look too.

### Supported hardware (native, on the host)

Drivers, firmware and udev rules ship in the image — plug the device in and it works, no per-device setup. Non-root access is through the `plugdev` group (the live user is added at boot); stable `/dev` symlinks are created (`/dev/hackrf-one`, `/dev/bladerf`, `/dev/yardstickone`, …). Rules: `profile/airootfs/etc/udev/rules.d/90-attackframe-hardware.rules` (validated with `udevadm verify`).

| Device | How it's supported |
| --- | --- |
| **RTL-SDR** (RTL2832U) | `rtl-sdr` + SoapySDR; the DVB-T TV driver is blacklisted so the stick is free for SDR |
| **HackRF One** and **HackRF Pro** | `hackrf` host tools + libhackrf; the Pro is backward-compatible and uses the same tools and workflow as the One |
| **bladeRF** (x40/x115 and 2.0 micro xA4/xA5/xA9) | `bladerf` + libbladeRF, with the **FX3 firmware and all FPGA bitstreams** baked in (`/usr/share/Nuand/bladeRF`); `af-sdr bladerf` shows and flashes them |
| **Signal SDR Pro** (signalens, AD9361) | runs in its two compatibility modes — **ADALM-Pluto** via `libiio`/`libad9361`, and **USRP B210** via `uhd-host` — so GQRX, GNU Radio and SDR++ reach it. `af-sdr signalsdr` probes both |
| **ALFA USB Wi-Fi — the whole line-up** | every current ALFA adapter is recognised and gets the right driver (`af-wifi` names the chipset + driver per device). In-kernel, firmware only: **AR9271** (AWUS036NHA, Tube-UNA), **RT3070/3572** (AWUS036NH/NEH, AWUS051/052), **RTL8187L** (AWUS036H/EW), **RTL8188EUS** (AWUS036NHV), **RTL8188RU** (AWUS036NHR), **MT7610U** (AWUS036ACHM), **MT7612U** (AWUS036ACM), **MT7921AU** (AWUS036AXM/AXML/EAXM), **CYW4373E** (AWUS4374). DKMS: **RTL8811AU/8812AU/8821AU** (AWUS036AC/ACH/ACS/EAC/Tube-UAC) via `rtl8812au-dkms`; **RTL8814AU** (AWUS1900), **RTL8821CU** (AWUS036EACS) and **RTL8812BU** (AWUS036ACU) built from morrownr's repos by `af-wifi install-drivers` (baked into the image at build). The Tube-U4G LTE sticks get `usb-modeswitch` |
| **ALFA AWUS036AXML** quirk | `af-wifi fix-axml` works around the MT7921AU Bluetooth-vs-Wi-Fi init bug on kernels that hit it |
| **Hak5 WiFi Pineapple** (Mark IV–VII, Nano, Tetra, Enterprise) | recognised as a USB-Ethernet gadget; `af-pineapple` sets up host networking and optional internet sharing, and opens the web UI |
| **Flipper Zero** | `qFlipper` desktop app + udev rules (serial `0483:5740` and DFU `0483:df11`); `af-flipper` gives a serial CLI, one-shot commands, and a screen capture over USB. ModemManager is kept off its port |
| **USB Rubber Ducky** (classic + 2022) | `af-ducky` compiles DuckyScript to `inject.bin` and deploys it to the microSD. It uses the Hak5 `duckencoder.jar` or a built-in DuckyScript 1.0 encoder, so it works offline. DuckyScript 3.0 control-flow still needs Hak5 Payload Studio |
| **Ubertooth One** | `ubertooth` tools + udev; Bluetooth/BLE sniffing (also a Kismet capture source) |
| **YARD Stick One** | **RfCat** (installed from PyPI — not in Ubuntu) + udev; ModemManager is kept off the CDC-ACM port. `rfcat -r` or the RFCAT launcher |

Also covered by the same rules: Airspy, LimeSDR, Ettus USRP B2xx, ADALM-Pluto, FUNcube. HackRF add-ons (Opera Cake, PortaPack) work through the HackRF tools as usual.

### Radio commands

| Command | What it does |
| --- | --- |
| `af-sdr` | list connected SDRs / GPS / Wi-Fi (monitor-capable?) / Bluetooth, driver + group checks |
| `af-sdr test` | each radio's self-test: `rtl_test`, `hackrf_info`, `bladeRF-cli`, `uhd_find_devices`, `iio_info`, `LimeUtil`, `SoapySDRUtil`, `ubertooth-util`, YARD Stick One |
| `af-sdr fix` | blacklist the DVB-T driver that grabs RTL-SDR sticks, build the ALFA ACH driver, reload udev, add you to `plugdev`/`dialout`/`wireshark`/`kismet` |
| `af-sdr sweep 400:470` | wideband survey to `~/sigint/sweeps/*.csv` (`hackrf_sweep`, else `rtl_power`) |
| `af-sdr bladerf` | bladeRF firmware / FPGA bitstream status, and how to flash them |
| `af-sdr signalsdr` | Signal SDR Pro: probe its ADALM-Pluto (libiio) and USRP B210 (UHD) compatibility modes |
| `af-wifi` | ALFA AWUS036ACH / AXML: chipset + driver status, monitor mode (`af-wifi mon wlan1`), MAC randomise, `fix-axml` BT workaround |
| `af-wifi install-drivers` | build the out-of-kernel Realtek DKMS drivers (RTL8814AU / 8821CU / 8812BU) from morrownr for the running kernel |
| `af-pineapple` | Hak5 WiFi Pineapple (all versions): find the USB-Ethernet NIC, configure it, open the UI, `share` your uplink to it |
| `af-flipper` | Flipper Zero: `qFlipper`, `af-flipper cli` (serial shell), `af-flipper cmd "device_info"`, `af-flipper screenshot` |
| `af-ducky` | USB Rubber Ducky: `af-ducky run payload.txt` encodes DuckyScript → `inject.bin` and copies it to the SD card; `af-ducky new` for a starter |
| `af-gps` | point gpsd at a USB GPS and show `cgps`; `af-gps fix` prints a one-line position |
| `af-wardrive start [-i wlan1] [-b] [-r] [-a] [-n name]` | Kismet session with GPS in `~/wardrive/<date>`. Wi-Fi radios are picked automatically, never your uplink. Optional Bluetooth, rtl_433 and ADS-B sources |
| `af-wardrive stop` | stop Kismet and export **WiGLE CSV** (`.csv.gz`), **KML** and pcapng |
| `af-wardrive status` / `ui` | live device count + GPS fix / open the Kismet web UI (login pre-seeded, in `~/.config/attackframe/kismet-web.txt`) |
| `af-wardrive export all --upload` | re-export every session; `--upload` sends the CSVs to your WiGLE account (`WIGLE_API_NAME`, `WIGLE_API_TOKEN`) |

Kismet's web UI listens on localhost only (`/etc/kismet/kismet_site.conf`). gpsd picks up USB receivers on hotplug (`/etc/default/gpsd`). The live user `ghost` is added to `plugdev`, `dialout`, `bluetooth`, `wireshark` and `kismet` at boot.

### Already running DragonOS Noble?

Add the layer without rebuilding:

```bash
sudo ./scripts/install-sigint.sh                     # PPA + Kismet repo, packages, tools, icons, wallpapers, launchers
sudo ./scripts/install-sigint.sh --wallpaper af-sig-warmachine
sudo ./scripts/install-sigint.sh --assets-only       # just icons, wallpapers, launchers
```

### Artwork

- `scripts/gen-sigint-icons.py`: 56 tool icons plus 5 folder badges (SD, WD, SI, HS) for both the Neon and Ghost themes. Previews are in `assets/icon-themes/preview-SIGINT-*.png`.
- `scripts/gen-wallpapers-sigint.py`: 14 wallpapers (`af-sig-*`): Warmachine (the new default), Waterfall, Spectrum, Constellation, ADS-B Scope, Wardrive Map, Orbits, Yagi, Tuning Dial, Smith Chart, Cell Survey, Decode Wall, Oscilloscope and BLE Swarm. Callsigns, SSIDs and readings in them are made up.
- `scripts/render-wallpapers.sh` regenerates everything and renders 4K PNGs.

Only capture, decode or transmit where you are licensed and permitted to. Wardrive only where surveying is lawful, and treat the data you collect accordingly.

## Console

The console gives you access to Kali and BlackArch on the same instance. BlackArch has some interesting tools that Kali does not have.

![](console-1.png)

![](console-2.png)

![](console-3.png)

![](console-4.png)

![](console-5.png)

![](console-6.png)



