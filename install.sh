#!/usr/bin/env bash
# 한글 고수 한 줄 설치(맥·리눅스)
#   curl -fsSL https://raw.githubusercontent.com/yoorrard/hangeul-gosu/main/install.sh | bash
#   curl -fsSL https://raw.githubusercontent.com/yoorrard/hangeul-gosu/main/install.sh | bash -s -- --only claude
# 받는 곳: ~/.hangeul-gosu (HANGEUL_GOSU_DIR로 바꿀 수 있다). 다시 실행하면 새 판으로 바꾼다.
set -e
DIR="${HANGEUL_GOSU_DIR:-$HOME/.hangeul-gosu}"
REPO="https://github.com/yoorrard/hangeul-gosu"
if command -v git >/dev/null 2>&1; then
  if [ -d "$DIR/.git" ]; then
    git -C "$DIR" pull --ff-only -q
  else
    rm -rf "$DIR"; git clone -q --depth 1 "$REPO" "$DIR"
  fi
else
  TMP="$(mktemp -d)"
  curl -fsSL -o "$TMP/skill.zip" "$REPO/releases/latest/download/hangeul-gosu.skill"
  (cd "$TMP" && unzip -q skill.zip)
  rm -rf "$DIR"; mkdir -p "$DIR"; cp -R "$TMP/hangeul-gosu/." "$DIR/"; rm -rf "$TMP"
fi
PY="$(command -v python3 || command -v python || true)"
if [ -z "$PY" ]; then
  echo "파이썬 3.10 이상이 필요합니다: https://www.python.org/downloads/"; exit 1
fi
"$PY" "$DIR/install.py" "$@"
