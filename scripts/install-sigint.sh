#!/usr/bin/env bash
# AttackFrame Warmachine — put the SDR / SIGINT / wardriving layer on a machine that is
# already running DragonOS Noble (or Ubuntu 24.04), without rebuilding the ISO.
#
#   sudo ./scripts/install-sigint.sh                  # repos + packages + tools + icons + wallpapers
#   sudo ./scripts/install-sigint.sh --assets-only    # just icons, wallpapers and launchers
#   sudo ./scripts/install-sigint.sh --no-packages    # tools + artwork, no apt changes
#   sudo ./scripts/install-sigint.sh --wallpaper af-sig-waterfall   # also set the desktop wallpaper
#
# What it installs:
#   apt   DragonOS Noble PPA + Kismet repo, packages/sigint.txt (skipping anything DragonOS
#         already built from source)
#   bin   af-wardrive, af-sdr, af-gps, af-wifi, af-pineapple, af-flipper, af-ducky, +launchers
#   hw    udev rules (HackRF One/Pro, bladeRF, Ubertooth, YARD Stick One, USRP/B210, Pluto,
#         Flipper Zero), RfCat, the full ALFA Realtek DKMS drivers, the Ducky encoder
#   conf  Kismet site config (gpsd + WiGLE CSV logging), gpsd hotplug, RTL-SDR DVB blacklist
#   art   AttackFrame-Neon / -Ghost icon themes incl. the SDR icons, the Warmachine wallpapers
#   menu  launchers in folders 11 // SDR … 14 // HAM+SAT (GNOME) / Internet menu (LXQt)
set -euo pipefail
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
OV=$HERE/profile/airootfs
C=$'\e[38;2;0;240;255m'; M=$'\e[38;2;255;43;214m'; Y=$'\e[38;2;245;255;59m'; R=$'\e[0m'
log()  { printf '%s[warmachine]%s %s\n' "$C" "$R" "$*"; }
warn() { printf '%s[warmachine:warn]%s %s\n' "$Y" "$R" "$*" >&2; }
die()  { printf '%s[warmachine:error]%s %s\n' "$M" "$R" "$*" >&2; exit 1; }

((EUID == 0)) || exec sudo "$0" "$@"
PKGS=1 TOOLS=1 WALL=""
while (($#)); do
  case $1 in
    --assets-only) PKGS=0; TOOLS=0 ;;
    --no-packages) PKGS=0 ;;
    --wallpaper) WALL=${2:?wallpaper name, e.g. af-sig-warmachine}; shift ;;
    -h|--help) sed -n '2,20p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) die "unknown option: $1" ;;
  esac; shift
done
TARGET_USER=${SUDO_USER:-}
# shellcheck disable=SC1091
. /etc/os-release
[[ ${VERSION_CODENAME:-} == noble || ${UBUNTU_CODENAME:-} == noble ]] || warn "this is meant for DragonOS Noble / Ubuntu 24.04 (found ${PRETTY_NAME:-unknown})"
export DEBIAN_FRONTEND=noninteractive

# ------------------------------------------------------------------ apt
if ((PKGS)); then
  log "adding the DragonOS Noble PPA and the Kismet repo"
  apt-get install -y -qq curl gnupg ca-certificates >/dev/null
  if curl -fsSL -m 60 https://alphafox02.github.io/noble_ppa/KEY.gpg | gpg --dearmor > /tmp/noble_ppa.gpg && [[ -s /tmp/noble_ppa.gpg ]]; then
    install -m644 /tmp/noble_ppa.gpg /etc/apt/trusted.gpg.d/noble_ppa.gpg
    echo 'deb [signed-by=/etc/apt/trusted.gpg.d/noble_ppa.gpg] https://alphafox02.github.io/noble_ppa ./' > /etc/apt/sources.list.d/noble_ppa.list
  else warn "DragonOS PPA key download failed — PPA not added"; fi
  if curl -fsSL -m 60 https://www.kismetwireless.net/repos/kismet-release.gpg.key | gpg --dearmor > /tmp/kismet.gpg && [[ -s /tmp/kismet.gpg ]]; then
    install -m644 /tmp/kismet.gpg /usr/share/keyrings/kismet-archive-keyring.gpg
    echo 'deb [signed-by=/usr/share/keyrings/kismet-archive-keyring.gpg] https://www.kismetwireless.net/repos/apt/release/noble noble main' > /etc/apt/sources.list.d/kismet.list
  else warn "Kismet repo key download failed — Kismet repo not added"; fi
  rm -f /tmp/noble_ppa.gpg /tmp/kismet.gpg
  apt-get update -qq

  printf '%s\n' 'kismet-capture-common kismet-capture-common/install-setuid boolean true' \
                'kismet kismet/install-setuid boolean true' \
                'wireshark-common wireshark-common/install-setuid boolean true' | debconf-set-selections
  want=() skip=()
  while read -r pkg bin _; do
    pkg=${pkg%%#*}; [[ -z $pkg ]] && continue
    [[ $bin == \#* ]] && bin=
    if [[ -n $bin ]] && command -v "$bin" >/dev/null && ! dpkg -s "$pkg" >/dev/null 2>&1; then skip+=("$pkg"); continue; fi
    pol=$(apt-cache policy "$pkg" 2>/dev/null || true)
    if [[ $pol == *"Candidate: "* && $pol != *"Candidate: (none)"* ]]; then want+=("$pkg"); else warn "not available: $pkg"; fi
  done < "$HERE/packages/sigint.txt"
  ((${#skip[@]})) && log "already provided by the system (not installed from apt): ${skip[*]}"
  log "installing ${#want[@]} packages"
  if ! apt-get install -y "${want[@]}"; then
    warn "batch install failed — trying one by one"
    for p in "${want[@]}"; do apt-get install -y -qq "$p" >/dev/null 2>&1 || warn "could not install $p"; done
  fi
fi

# ------------------------------------------------------------------ tools + config
if ((TOOLS)); then
  log "installing af-wardrive, af-sdr, af-gps, af-wifi, af-pineapple, af-flipper, af-ducky"
  for f in af-wardrive af-sdr af-gps af-wifi af-pineapple af-flipper af-ducky af-tool-intro; do
    [[ $f == af-tool-intro && -e /usr/local/bin/$f ]] && continue
    install -Dm755 "$OV/usr/local/bin/$f" "/usr/local/bin/$f"
  done
  install -Dm644 "$OV/etc/kismet/kismet_site.conf" /etc/kismet/kismet_site.conf
  install -Dm644 "$OV/etc/modprobe.d/attackframe-rtlsdr.conf" /etc/modprobe.d/attackframe-rtlsdr.conf
  install -Dm644 "$OV/etc/modprobe.d/attackframe-wifi.conf" /etc/modprobe.d/attackframe-wifi.conf
  # udev rules: SDR/RF hardware + Flipper Zero
  install -Dm644 "$OV/etc/udev/rules.d/90-attackframe-hardware.rules" /etc/udev/rules.d/90-attackframe-hardware.rules
  install -Dm644 "$OV/etc/udev/rules.d/42-flipperzero.rules" /etc/udev/rules.d/42-flipperzero.rules
  udevadm control --reload-rules 2>/dev/null || true
  udevadm trigger --subsystem-match=usb 2>/dev/null || true
  # RfCat for the YARD Stick One (not packaged for Ubuntu)
  if ((PKGS)) && ! command -v rfcat >/dev/null; then
    log "installing RfCat (YARD Stick One) from PyPI"
    pip3 install --break-system-packages rfcat >/dev/null 2>&1 || warn "rfcat install failed (pip3 install --break-system-packages rfcat)"
  fi
  # Hak5 duckencoder.jar (optional — af-ducky also has a built-in encoder)
  if ((PKGS)) && [[ ! -f /usr/share/attackframe/duckencoder.jar ]]; then
    mkdir -p /usr/share/attackframe
    curl -fsSL -m 60 -o /usr/share/attackframe/duckencoder.jar \
      https://raw.githubusercontent.com/hak5darren/USB-Rubber-Ducky/master/Encoder/duckencoder.jar 2>/dev/null \
      || warn "duckencoder.jar download failed (af-ducky falls back to its built-in encoder)"
  fi
  # ALFA Realtek DKMS drivers: rtl8812au (apt) for the running kernel, plus the morrownr
  # out-of-kernel drivers (RTL8814AU/8821CU/8812BU) that Ubuntu doesn't package.
  if command -v dkms >/dev/null && ! { modinfo 88XXau >/dev/null 2>&1 || modinfo 8812au >/dev/null 2>&1; } \
     && dkms status 2>/dev/null | grep -qi '8812au\|88xxau'; then
    log "building the RTL8812AU driver (ALFA AWUS036AC/ACH/ACS/EAC)"; dkms autoinstall 2>&1 | tail -2 || warn "DKMS build failed — check linux-headers-$(uname -r)"
  fi
  if ((PKGS)); then
    log "building the morrownr Realtek drivers (AWUS1900 / AWUS036EACS / AWUS036ACU)"
    /usr/local/bin/af-wifi install-drivers 2>&1 | sed 's/^/  /' || true
  fi
  if [[ -f /etc/default/gpsd ]] && ! grep -q 'USBAUTO="true"' /etc/default/gpsd; then
    cp -n /etc/default/gpsd /etc/default/gpsd.pre-warmachine
    install -m644 "$OV/etc/default/gpsd" /etc/default/gpsd
  elif [[ ! -f /etc/default/gpsd ]]; then
    install -Dm644 "$OV/etc/default/gpsd" /etc/default/gpsd
  fi
  systemctl enable --now gpsd.socket >/dev/null 2>&1 || true
  if [[ -n $TARGET_USER ]]; then
    for g in plugdev dialout bluetooth wireshark kismet; do getent group "$g" >/dev/null && usermod -aG "$g" "$TARGET_USER"; done
    log "$TARGET_USER added to plugdev/dialout/bluetooth/wireshark/kismet (log out and back in)"
  fi
fi

# ------------------------------------------------------------------ icons
log "installing the AttackFrame icon themes (with the SDR / wardriving icons)"
[[ -f $HERE/assets/icon-themes/AttackFrame-Neon/scalable/apps/af-sig-gqrx.svg ]] || {
  python3 "$HERE/scripts/gen-icon-themes.py" >/dev/null && python3 "$HERE/scripts/gen-sigint-icons.py" >/dev/null; }
for t in AttackFrame-Neon AttackFrame-Ghost; do
  rm -rf "/usr/share/icons/$t"; cp -r "$HERE/assets/icon-themes/$t" /usr/share/icons/
  gtk-update-icon-cache -qf "/usr/share/icons/$t" 2>/dev/null || true
done
install -Dm644 -t /usr/share/icons/hicolor/scalable/apps "$HERE"/assets/icons/*.svg
gtk-update-icon-cache -qf /usr/share/icons/hicolor 2>/dev/null || true

# ------------------------------------------------------------------ wallpapers
log "installing the Warmachine wallpapers"
bg=/usr/share/backgrounds/attackframe
mkdir -p "$bg" /usr/share/gnome-background-properties
xml=/usr/share/gnome-background-properties/attackframe-warmachine.xml
{
  echo '<?xml version="1.0" encoding="UTF-8"?>'
  echo '<!DOCTYPE wallpapers SYSTEM "gnome-wp-list.dtd">'
  echo '<wallpapers>'
  while IFS=$'\t' read -r slug name; do
    [[ $slug == af-sig-* ]] || continue
    if [[ -f $HERE/assets/wallpapers/png/$slug.png ]]; then install -m644 "$HERE/assets/wallpapers/png/$slug.png" "$bg/$slug.png"
    elif command -v rsvg-convert >/dev/null; then rsvg-convert -w 3840 -h 2160 "$HERE/assets/wallpapers/$slug.svg" -o "$bg/$slug.png"
    else warn "no PNG for $slug and rsvg-convert missing"; continue; fi
    printf '  <wallpaper deleted="false"><name>Warmachine %s</name><filename>%s</filename><filename-dark>%s</filename-dark><options>zoom</options><shade_type>solid</shade_type><pcolor>#05070d</pcolor><scolor>#05070d</scolor></wallpaper>\n' \
      "$name" "$bg/$slug.png" "$bg/$slug.png"
  done < "$HERE/assets/wallpapers/names.tsv"
  echo '</wallpapers>'
} > "$xml"
# LXQt (DragonOS's desktop) picks wallpapers from a folder
ln -sfn "$bg" /usr/share/lxqt/wallpapers/attackframe 2>/dev/null || true

# ------------------------------------------------------------------ launchers
log "writing app launchers"
install -Dm644 "$OV/usr/share/attackframe/sigint.tsv" /usr/share/attackframe/sigint.tsv
install -Dm755 "$OV/usr/local/bin/attackframe-sigint-launchers" /usr/local/bin/attackframe-sigint-launchers
/usr/local/bin/attackframe-sigint-launchers

# ------------------------------------------------------------------ per-user look
if [[ -n $TARGET_USER ]]; then
  uid=$(id -u "$TARGET_USER")
  as_user() { sudo -u "$TARGET_USER" DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/$uid/bus" DISPLAY="${DISPLAY:-:0}" "$@"; }
  as_user gsettings set org.gnome.desktop.interface icon-theme AttackFrame-Neon 2>/dev/null || true
  if [[ -d /home/$TARGET_USER/.config/lxqt ]]; then
    cfg=/home/$TARGET_USER/.config/lxqt/lxqt.conf
    if grep -q '^icon_theme=' "$cfg" 2>/dev/null; then sed -i 's/^icon_theme=.*/icon_theme=AttackFrame-Neon/' "$cfg"
    else as_user mkdir -p "${cfg%/*}"; printf '[General]\nicon_theme=AttackFrame-Neon\n' | as_user tee -a "$cfg" >/dev/null; fi
  fi
  if [[ -n $WALL ]]; then
    [[ -f $bg/$WALL.png ]] || die "no wallpaper $WALL (see $bg)"
    as_user gsettings set org.gnome.desktop.background picture-uri "file://$bg/$WALL.png" 2>/dev/null || true
    as_user gsettings set org.gnome.desktop.background picture-uri-dark "file://$bg/$WALL.png" 2>/dev/null || true
    as_user pcmanfm-qt --set-wallpaper "$bg/$WALL.png" --wallpaper-mode=zoom 2>/dev/null || true
  fi
fi

printf '\n%s◢ WARMACHINE SIGINT layer installed%s\n' "$M" "$R"
printf '  af-sdr        check radios + fix the RTL-SDR driver\n'
printf '  af-gps        GPS status\n'
printf '  af-wardrive   Kismet + GPS sessions, WiGLE/KML export\n'
