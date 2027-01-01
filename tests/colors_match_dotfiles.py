#!/usr/bin/env python3
"""このリポジトリのテーマ指定が、dotfilesの現物と一致するかを確かめる。

Rexはパレットを名前で選ぶため、比べるのは色の値ではなく`[themes]`と`[appearance]`の値。
dotfilesの置き場は環境変数`NOCTURNALZONE_DOTFILES`（既定は`~/nocturnalzone/dotfiles`）。
終了コード: 0=一致、1=不一致、2=dotfilesが見つからない。
"""

from __future__ import annotations

import os
import sys
import tomllib
from pathlib import Path

REPOSITORY_THEME = Path(__file__).resolve().parent.parent / "rex-theme.toml"
SOURCE_THEME = Path(
    ".agents/skills/nocturnalzone-managing-rex-settings/config/rex-settings.toml"
)
DEFAULT_DOTFILES = Path("nocturnalzone") / "dotfiles"

SECTIONS = {"themes": ("light", "dark"), "appearance": ("mode",)}


def selection(path: Path) -> dict[str, object]:
    settings = tomllib.loads(path.read_text(encoding="utf-8"))
    found: dict[str, object] = {}
    for section, keys in SECTIONS.items():
        for key in keys:
            found[f"{section}.{key}"] = (settings.get(section) or {}).get(key)
    return found


def source_theme() -> Path:
    configured = os.environ.get("NOCTURNALZONE_DOTFILES")
    root = Path(configured) if configured else Path.home() / DEFAULT_DOTFILES
    return root / SOURCE_THEME


def main() -> int:
    source = source_theme()
    if not source.is_file():
        print(f"dotfilesに見つかりません: {source}", file=sys.stderr)
        return 2
    repository_selection = selection(REPOSITORY_THEME)
    source_selection = selection(source)
    if repository_selection == source_selection:
        print(f"{len(repository_selection)}項目が一致しました: {source}")
        return 0
    for key in sorted(set(repository_selection) | set(source_selection)):
        if repository_selection.get(key) == source_selection.get(key):
            continue
        print(
            f"違う値: {key}: "
            f"リポジトリ={repository_selection.get(key)} "
            f"現物={source_selection.get(key)}",
            file=sys.stderr,
        )
    return 1


if __name__ == "__main__":
    sys.exit(main())
