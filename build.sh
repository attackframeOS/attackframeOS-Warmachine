#!/usr/bin/env bash
# AttackFrame OS — ISO build entry point (Docker + Docker Compose).
#
# Builds a live/install ISO inside a privileged builder container
# (docker-compose.yml). Kali and BlackArch are NOT installed on the host OS: each
# runs as its own Docker (distrobox) container. Their images are built here on
# your Docker daemon and shipped inside the ISO, so `kali <tool>` /
# `blackarch <tool>` work offline on the live system.
#
# Warmachine: the base is DragonOS Noble (Ubuntu 24.04 + a full SDR stack, from
# https://sourceforge.net/projects/dragonos-focal/) with GNOME on top and the
# SDR / SIGINT / wardriving layer (packages/sigint.txt, af-wardrive, af-sdr, af-gps).
#
#   ./build.sh                          # BASE=dragonos SIGINT=1 TOOLSET=core
#   DRAGONOS_ISO=.cache/dragonos/DragonOS_Noble_R9.iso ./build.sh   # use an ISO you already have
#   BASE=ubuntu ./build.sh              # the plain Ubuntu AttackFrame build (debootstrap)
#   SIGINT=0 ./build.sh                 # leave the radio layer out
#   ./build.sh                          # TOOLSET=core   (curated Kali + BlackArch images)
#   TOOLSET=minimal ./build.sh          # no images; containers are pulled on first use
#   TOOLSET=large ./build.sh            # kali-linux-default + BlackArch groups in BA_GROUPS
#   UBUNTU_SUITE=resolute ./build.sh    # build on a different Ubuntu release
#
# Needs: docker + the compose plugin (`docker compose`) or docker-compose v1.
# Output: ./out/attackframe-warmachine-<date>-amd64.iso (attackframe-<date>-amd64.iso with BASE=ubuntu)
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE"

export TOOLSET="${TOOLSET:-core}"
export UBUNTU_SUITE="${UBUNTU_SUITE:-noble}"
export BASE="${BASE:-dragonos}" SIGINT="${SIGINT:-1}"
case "$BASE" in dragonos|ubuntu) ;; *) echo "BASE must be dragonos|ubuntu" >&2; exit 1;; esac
if [[ -n ${DRAGONOS_ISO:-} ]]; then
  # the builder only sees this repo (mounted at /af): the ISO has to live inside it
  iso_abs=$(realpath -m "$DRAGONOS_ISO")
  [[ -f $iso_abs ]] || { echo "DRAGONOS_ISO not found: $DRAGONOS_ISO" >&2; exit 1; }
  [[ $iso_abs == "$HERE"/* ]] || { echo "DRAGONOS_ISO must be inside $HERE (e.g. .cache/dragonos/)" >&2; exit 1; }
  export DRAGONOS_ISO="${iso_abs#"$HERE"/}"
fi
case "$TOOLSET" in minimal|core|large) ;; *) echo "TOOLSET must be minimal|core|large" >&2; exit 1;; esac

command -v docker >/dev/null || { echo "docker is required: sudo apt install docker.io docker-buildx docker-compose-v2" >&2; exit 1; }

# talk to the daemon directly when we can (docker group), otherwise via sudo
if ! docker info >/dev/null 2>&1; then
  if (( EUID != 0 )); then
    echo ">> can't reach the Docker daemon as $(id -un) — re-running with sudo"
    echo "   (or: sudo usermod -aG docker $(id -un) and log in again)"
    exec sudo --preserve-env=TOOLSET,UBUNTU_SUITE,BASE,SIGINT,DRAGONOS_ISO,DRAGONOS_URL,DRAGONOS_SHA256,UBUNTU_MIRROR,KERNEL_PKG,KALI_IMAGE,BLACKARCH_BASE,KALI_META,BA_GROUPS,STRAP_SHA1,SQUASHFS_LEVEL \
      "$0" "$@"
  fi
  echo "the Docker daemon isn't running: sudo systemctl enable --now docker" >&2; exit 1
fi

if docker compose version >/dev/null 2>&1; then COMPOSE=(docker compose)
elif command -v docker-compose >/dev/null; then COMPOSE=(docker-compose)
else echo "Docker Compose is required: sudo apt install docker-compose-v2" >&2; exit 1; fi

export HOST_UID="${SUDO_UID:-$(id -u)}" HOST_GID="${SUDO_GID:-$(id -g)}"
mkdir -p out .cache/apt .cache/debootstrap .cache/fonts .cache/dragonos .work
echo ">> AttackFrame build  base=$BASE ($UBUNTU_SUITE)  sigint=$SIGINT  toolset=$TOOLSET  (${COMPOSE[*]})"

exec "${COMPOSE[@]}" -f "$HERE/docker-compose.yml" run --rm builder
