#!/usr/bin/env bash
# =============================================================================
# start.sh - run a lesson of the course, with one command.
#
#   bash start.sh             the list of all lessons
#   bash start.sh 14b         run lesson 14b from start to end, then open its page
#   bash start.sh read 14b    open the finished page, without running anything
#   bash start.sh edit 14a    open a Python lesson in JupyterLab, to change it
#
# Everything runs inside Docker, so nothing is installed on your computer
# except Docker itself. The first run of a lesson builds its software image and
# downloads its data. Both happen only once.
# =============================================================================
set -euo pipefail
cd "$(dirname "$0")"

say()  { printf '%s\n' "$*"; }
fail() { printf '\n%s\n\n' "$*" >&2; exit 1; }

find_lesson() {     # sets LESSON, PAGE and IMAGE
    LESSON=$(ls modules/*/"$1"_*.ipynb modules/*/"$1"_*.Rmd 2>/dev/null | head -1 || true)
    [ -n "$LESSON" ] || fail "There is no lesson $1. For the list: bash start.sh"
    PAGE="${LESSON%.*}.html"
    IMAGE=$(grep -oE 'tools/render\.sh +[a-z0-9-]+' "$LESSON" | head -1 | awk '{print $2}')
}

open_page() {
    local file="$PWD/$1"
    say "Page: file://$file"
    [ "${NO_BROWSER:-0}" = 1 ] && return
    if command -v xdg-open >/dev/null 2>&1; then xdg-open "$file" >/dev/null 2>&1 || true
    elif command -v open >/dev/null 2>&1; then open "$file" || true; fi
}

check_docker() {
    command -v docker >/dev/null 2>&1 || fail "Docker is not installed.
Install Docker Desktop from https://www.docker.com/products/docker-desktop/
(on Linux you can also install Docker Engine), open it, then run this again."
    local out
    if ! out=$(docker info 2>&1); then
        case "$out" in
            *"permission denied"*) fail "Docker is installed, but your user may not use it yet.
On Linux run:   sudo usermod -aG docker \$USER
then log out and back in, and run this again." ;;
            *) fail "Docker is installed but not running.
Start Docker Desktop (on Linux: sudo systemctl start docker), wait until it
says it is running, then run this again." ;;
        esac
    fi
}

ensure_image() {    # m14-r: folder modules/14_*, Dockerfile.r if there is one, on top of the shared image
    docker image inspect "goldstandard/$IMAGE:1.0" >/dev/null 2>&1 && return
    local number="${IMAGE:1:2}" kind="${IMAGE#*-}" folder file base
    folder=$(ls -d modules/"$number"_*/ | head -1); folder="${folder%/}"
    file="$folder/Dockerfile.$kind"; [ -f "$file" ] || file="$folder/Dockerfile"
    base=$(sed -n 's|^FROM goldstandard/\([a-z0-9]*\):.*|\1|p' "$file" | head -1)
    if [ -n "$base" ] && ! docker image inspect "goldstandard/$base:1.0" >/dev/null 2>&1; then
        say "Building the shared image $base. This can take a long time, and happens only once."
        env/build.sh "$base"
        docker image inspect "goldstandard/$base:1.0" >/dev/null 2>&1 || fail "The image could not be built. See env/logs/$base.log"
    fi
    say "Building the image of this topic: $IMAGE"
    docker build -t "goldstandard/$IMAGE:1.0" -f "$file" "$folder"
}

case "${1:-}" in
    "") python3 tools/build_site.py --list; say ""; say "Run one with:  bash start.sh NUMBER" ;;
    -h|--help|help) sed -n '3,12p' "$0" | sed 's/^# \{0,1\}//' ;;
    read) find_lesson "${2:?which lesson?}"; open_page "$PAGE" ;;
    edit) find_lesson "${2:?which lesson?}"
          case "$LESSON" in *.Rmd) fail "$LESSON is an R lesson. Change it in a text editor, then run: bash start.sh $2" ;; esac
          check_docker; ensure_image
          say "JupyterLab starts. Open the address with 127.0.0.1:8888 that it prints. Stop with Ctrl+C."
          DATA_RW=1 PORT=8888 tools/run.sh "$IMAGE" jupyter lab --ip 0.0.0.0 --no-browser "$LESSON" ;;
    *)    find_lesson "$1"; check_docker; ensure_image
          say "Running $LESSON"
          DATA_RW=1 tools/render.sh "$IMAGE" "$LESSON"; open_page "$PAGE" ;;
esac
