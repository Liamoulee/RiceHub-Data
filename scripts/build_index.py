#!/usr/bin/env python3
"""Génère l'index léger ``rices.json`` à partir des dossiers <wm>/<rice>/.

L'application RiceHub ne télécharge que ce fichier au lancement : chaque entrée
contient le nom, la description, l'URL de la capture et l'URL du dossier de
configurations (téléchargées uniquement quand l'utilisateur le demande).

Usage :
    python3 scripts/build_index.py
    python3 scripts/build_index.py --repo Liamoulee/RiceHub-Data
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import quote

DEFAULT_REPO = "Liamoulee/RiceHub-Data"
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
IGNORED_ROOTS = {"scripts", ".github"}


def _clean_text(value: Any) -> str:
    if not isinstance(value, str):
        return ""
    return " ".join(value.split())


def _first_text(data: dict[str, Any], keys: tuple[str, ...]) -> str:
    for key in keys:
        text = _clean_text(data.get(key))
        if text:
            return text
    return ""


def _https_url(value: Any) -> str | None:
    if not isinstance(value, str):
        return None
    candidate = value.strip()
    if not candidate:
        return None
    if candidate.startswith("http://") or candidate.startswith("//") or "://" in candidate:
        if not candidate.startswith("https://"):
            raise ValueError(f"URL non https refusée : {candidate}")
        return candidate
    return None


def _safe_relative(value: str) -> str | None:
    raw = value.strip().replace("\\", "/")
    if not raw or raw.startswith("/"):
        return None
    parts = [p for p in raw.split("/") if p not in ("", ".")]
    if not parts or any(p == ".." for p in parts):
        return None
    return "/".join(parts)


def _raw_url(repo: str, rel_path: str) -> str:
    return f"https://raw.githubusercontent.com/{repo}/HEAD/{quote(rel_path, safe='/')}"


def _tree_url(repo: str, rel_path: str) -> str:
    return f"https://github.com/{repo}/tree/HEAD/{quote(rel_path, safe='/')}"


def build_entry(rice_path: Path, root: Path, repo: str) -> dict[str, Any]:
    folder = rice_path.parent.relative_to(root).as_posix()
    try:
        data = json.loads(rice_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError(f"{rice_path}: JSON illisible ({exc})") from exc
    if not isinstance(data, dict):
        raise ValueError(f"{rice_path}: un objet JSON est attendu")

    title = _first_text(data, ("title", "name", "nom"))
    if not title:
        raise ValueError(f"{rice_path}: champ « title » manquant")
    author = _first_text(data, ("author", "creator", "auteur", "createdBy")) or "Anonyme"
    wm = _first_text(data, ("wm", "windowManager", "window_manager")) or "Other"

    image_value = None
    for key in ("image", "imageUrl", "image_url", "screenshot", "thumbnail"):
        value = data.get(key)
        if isinstance(value, str) and value.strip():
            image_value = value.strip()
            break
    if image_value is None:
        raise ValueError(f"{rice_path}: champ « image » manquant")
    image_url = _https_url(image_value)
    if image_url is None:
        rel = _safe_relative(image_value)
        if rel is None:
            raise ValueError(f"{rice_path}: chemin d'image invalide : {image_value}")
        if not (rice_path.parent / rel).is_file():
            raise ValueError(f"{rice_path}: image introuvable : {rel}")
        image_url = _raw_url(repo, f"{folder}/{rel}")

    config_url: str | None = None
    config_value = data.get("configs")
    if config_value is True:
        config_value = "configs"
    if not isinstance(config_value, str) or not config_value.strip():
        config_value = data.get("configUrl") or data.get("config_url")
    if isinstance(config_value, str) and config_value.strip():
        raw_config = config_value.strip()
        absolute = _https_url(raw_config)
        if absolute:
            config_url = absolute
        else:
            rel = _safe_relative(raw_config)
            if rel is None:
                raise ValueError(f"{rice_path}: chemin de configs invalide : {raw_config}")
            if not (rice_path.parent / rel).is_dir():
                raise ValueError(f"{rice_path}: dossier de configs introuvable : {rel}")
            config_url = _tree_url(repo, f"{folder}/{rel}")

    entry: dict[str, Any] = {
        "id": "",
        "wm": wm,
        "author": author,
        "title": title,
        "description": _first_text(data, ("description", "desc", "summary")),
    }
    raw_id = data.get("id")
    if isinstance(raw_id, str) and ID_RE.match(raw_id.strip()) and ".." not in raw_id:
        entry["id"] = raw_id.strip()
    else:
        entry.pop("id")
    if data.get("fallbackDescription") is True:
        entry["fallbackDescription"] = True
    entry["imageUrl"] = image_url
    page_value = None
    for key in ("pageUrl", "page_url", "galleryUrl", "page"):
        value = data.get(key)
        if isinstance(value, str) and value.strip():
            page_value = value.strip()
            break
    if page_value:
        page_url = _https_url(page_value)
        if page_url:
            entry["pageUrl"] = page_url
    if config_url:
        entry["configUrl"] = config_url
    return entry


def build_index(root: Path, repo: str) -> dict[str, Any]:
    entries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for rice_path in sorted(root.glob("*/*/rice.json")):
        parts = rice_path.parent.relative_to(root).parts
        if len(parts) != 2 or parts[0].startswith(".") or parts[0] in IGNORED_ROOTS:
            continue
        entry = build_entry(rice_path, root, repo)
        rice_id = entry.get("id")
        if isinstance(rice_id, str) and rice_id:
            if rice_id in seen_ids:
                raise ValueError(f"Identifiant dupliqué : {rice_id} ({rice_path})")
            seen_ids.add(rice_id)
        entries.append(entry)
    entries.sort(key=lambda e: (str(e["wm"]).lower() == "other", str(e["wm"]).lower(), e["title"].lower()))
    if not entries:
        raise ValueError("Aucun fichier <wm>/<rice>/rice.json trouvé.")
    return {"version": 1, "rices": entries}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Génère l'index léger rices.json de RiceHub-Data.")
    parser.add_argument("--repo", default=DEFAULT_REPO, help=f"dépôt GitHub (défaut : {DEFAULT_REPO})")
    parser.add_argument("--output", default=None, help="fichier de sortie (défaut : rices.json à la racine)")
    args = parser.parse_args(argv)

    root = Path(__file__).resolve().parent.parent
    output = Path(args.output).resolve() if args.output else root / "rices.json"
    try:
        index = build_index(root, args.repo)
    except ValueError as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1
    output.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    rices = index["rices"]
    with_configs = sum(1 for r in rices if r.get("configUrl"))
    print(f"{len(rices)} rices écrites dans {output} ({with_configs} avec configs).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
