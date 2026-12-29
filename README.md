# RiceHub-Data

> **Catalogue officiel de rices pour [RiceHub](https://github.com/Liamoulee/RiceHub).**

Ce dépôt contient **tout** ce qui compose le catalogue de RiceHub : chaque rice possède son propre dossier avec ses informations (`rice.json`), sa capture d’écran et une copie de ses fichiers de configuration (dotfiles). Un **index léger `rices.json`**, généré à la racine, permet à l’application de charger le catalogue en **une seule requête** (nom, description, URL des captures) ; les fichiers de configuration ne sont téléchargés que lorsque l’utilisateur clique sur *Télécharger* ou *Appliquer*. Aucune rice n’est codée en dur dans l’application.

**34 rices · 10 window managers · 32 rices avec configs hébergées** (Hyprland : 21 · bspwm : 2 · i3 : 2 · Sway : 2 · dwm : 1 · KDE : 1 · MangoWM : 1 · Niri : 1 · Qtile : 1 · XFCE : 1 · Other : 1)

---

## Structure du dépôt

Les rices sont rangées par window manager puis par nom de rice :

```text
RiceHub-Data/
├── LICENSE
├── README.md
├── rices.json                 ← index léger généré (chargé au démarrage)
├── scripts/
│   └── build_index.py         ← régénère rices.json depuis les dossiers
├── bspwm/
│   ├── colourful-nixos-rice/
│   │   ├── rice.json
│   │   ├── screenshot.webp
│   │   └── configs/          ← dotfiles copiés depuis le dépôt source
│   └── hynduf-s-dotfiles/
│       ├── rice.json
│       ├── screenshot.webp
│       └── configs/
├── hyprland/
│   ├── monoland/
│   │   ├── rice.json
│   │   ├── screenshot.webp
│   │   └── configs/
│   └── blacknode/
│       ├── rice.json
│       ├── screenshot.webp
│       └── configs/
├── niri/
│   └── niri-worron-ruby-wannabe/
│       ├── rice.json
│       ├── screenshot.webp
│       └── configs/
├── sway/
├── kde/
└── other/
```

Chaque dossier de rice contient :

| Élément | Rôle |
| --- | --- |
| `rices.json` | **Index léger** généré depuis les dossiers : une entrée par rice avec identifiant, window manager, auteur, titre, description, `imageUrl`, `pageUrl` et `configUrl` (pas de fichiers de config). C’est le seul fichier lu par RiceHub au lancement. |
| `scripts/build_index.py` | Script (Python standard) qui régénère `rices.json` à partir des dossiers. À lancer après chaque ajout ou modification de rice. |
| `rice.json` | **Fiche complète de la rice** : identifiant stable, window manager, auteur, titre, description, dépôt source (`repoUrl`), capture et dossier de configs. |
| `screenshot.webp` (ou `.png`) | Capture d’écran de la rice, affichée dans l’application. Référencée par le champ `image` de `rice.json`. |
| `configs/` | Copie des fichiers de configuration (dotfiles) de la rice. Optionnel : absent pour les rices dont le dépôt source n’est plus disponible. Référencé par `configs` dans `rice.json`. |

`rices.json` est **généré automatiquement** : ne le modifie pas à la main. Il est **indispensable** pour RiceHub-Data : l’arborescence complète du dépôt (27 000+ fichiers) dépasse la limite de 4 Mo de l’API GitHub, donc l’application ne peut pas découvrir les dossiers sans cet index. Les noms de dossiers (`bspwm`, `hyprland`, `monoland`…) servent uniquement au classement lisible ; l’identité d’une rice est son champ `id`.

> **Taille du dépôt** : comme les dotfiles complets sont hébergés ici (y compris les wallpapers, polices ou assets de certaines rices), le dépôt pèse environ 1,6 Go. Ce n’est pas un problème pour RiceHub : au lancement l’application ne lit que `rices.json` (≈ 21 Ko), puis au clic sur *Télécharger* ou *Appliquer* elle ne récupère que le dossier `configs/` de la rice choisie (clone Git partiel avec filtre de blobs + sparse-checkout). Le reste du dépôt n’est jamais téléchargé.

---

## Comment RiceHub lit ce dépôt

1. La source par défaut de l’application est **`Liamoulee/RiceHub-Data`** (modifiable dans *Paramètres → Dépôt GitHub*).
2. Au lancement (et toutes les 15 minutes), RiceHub récupère **uniquement `rices.json`** (API GitHub avec `ETag`, repli `raw.githubusercontent.com`) : un seul fichier, sans lister l’arborescence ni lire les `rice.json` des dossiers.
3. Chaque entrée de `rices.json` fournit le nom, la description et l’URL de la capture (`imageUrl`) : l’application charge les captures directement depuis ces URL. L’URL du dossier de configs (`configUrl`) est conservée pour le téléchargement.
4. Le catalogue analysé est mis en cache localement (`~/.cache/ricehub/catalog_cache.json`) pour fonctionner hors ligne.
5. L’index léger ne contient pas `repoUrl` : l’application n’interroge pas GitHub pour les étoiles ou les dates de mise à jour des dépôts sources au démarrage (pas de limite d’API consommée).
6. Au clic sur **Télécharger** ou **Appliquer**, RiceHub récupère le dossier `configs/` de la rice depuis ce dépôt (clone Git partiel limité à ce dossier), puis applique les configurations avec sauvegarde préalable.
7. Par compatibilité, si `rices.json` est absent, l’application retombe sur la découverte des dossiers (`*/rice.json` via l’arborescence GitHub), puis sur un `README.md` avec un bloc `<!-- RICES:START --> … <!-- RICES:END -->`.

---

## Index léger `rices.json`

Généré par `python3 scripts/build_index.py`, il ne contient que le strict nécessaire à l’affichage et au téléchargement ultérieur. Exemple d’entrée :

```json
{
  "id": "hyprland-monoland-a6264913",
  "wm": "Hyprland",
  "author": "AdiKsOn",
  "title": "MonoLand",
  "description": "A Monochromatic themed Hyprland rice with Quickshell widgets…",
  "imageUrl": "https://raw.githubusercontent.com/Liamoulee/RiceHub-Data/HEAD/hyprland/monoland/screenshot.webp",
  "pageUrl": "https://ricehubx.vercel.app/rice/adikson-monoland-b40ff4",
  "configUrl": "https://github.com/Liamoulee/RiceHub-Data/tree/HEAD/hyprland/monoland/configs"
}
```

- `title`, `description`, `imageUrl` : nom, description et URL de la capture à charger.
- `id`, `wm`, `author`, `fallbackDescription` : affichage et classement dans l’application.
- `configUrl` (absent pour les rices sans configs) : dossier `configs/` à récupérer uniquement lors d’un téléchargement ou d’une application.
- `pageUrl` : lien vers la galerie en ligne (optionnel).
- **Pas de `repoUrl`** dans l’index : les étoiles, dates et liens vers les dépôts sources restent dans les `rice.json` des dossiers.

---

## Format de `rice.json`

Chaque dossier de rice contient un objet JSON UTF-8 (source de vérité, avec notamment `repoUrl`). Exemple :

```json
{
  "id": "hyprland-monoland-a6264913",
  "wm": "Hyprland",
  "author": "AdiKsOn",
  "title": "MonoLand",
  "description": "A Monochromatic themed Hyprland rice with Quickshell widgets. Sleek animations, MaterialUI-style components, dynamic color-detection based on the selected Wallpaper.",
  "fallbackDescription": false,
  "repoUrl": "https://github.com/AdiKsOnDev/Monoland",
  "image": "screenshot.webp",
  "pageUrl": "https://ricehubx.vercel.app/rice/adikson-monoland-b40ff4",
  "configs": "configs"
}
```

### Champs

| Champ | Obligatoire | Description |
| --- | --- | --- |
| `id` | Non | Identifiant stable de la rice (lettres, chiffres, `_`, `-`, `.` ; max 128 caractères, sans `..`). **Ne le change jamais** pour une rice existante : favoris, téléchargements et sauvegardes locales y sont rattachés. S’il est absent ou invalide, il est généré à partir du WM, du créateur, du titre et du dépôt source. Les doublons sont suffixés automatiquement. |
| `wm` | Recommandé | Window manager ou environnement de bureau (`Hyprland`, `bspwm`, `dwm`, `Niri`, `Sway`, `i3`, `KDE`, `XFCE`…). Par défaut : `Other`. Les rices `Other` sont comptées à part dans les statistiques mais restent affichées. |
| `author` | Oui | Nom du créateur ou de la créatrice de la rice. Alias accepté : `creator`. |
| `title` | Oui | Nom court de la rice, affiché sous la forme `[WM] Titre`. Alias accepté : `name`. |
| `description` | Recommandé | Description libre affichée dans la fiche de la rice. Alias accepté : `desc`. |
| `fallbackDescription` | Non | Booléen : indique que la description est générique ou de secours (affichage discret). |
| `repoUrl` | Recommandé | URL **https** du dépôt d’origine (GitHub, Codeberg, GitLab…) ou de la page du thème. Sert de crédit, de lien « Dépôt source » et de source pour les étoiles/dates. Alias acceptés : `repo`, `repository`, `github`, `sourceRepoUrl`. |
| `image` | Recommandé | Capture d’écran **dans le dossier de la rice** (chemin relatif, ex. `screenshot.webp`), ou URL **https** absolue. Alias acceptés : `imageUrl`, `screenshot`, `thumbnail`. |
| `configs` | Non | Dossier des configurations **dans le dossier de la rice** (chemin relatif, ex. `configs`), ou URL **https** d’un dossier GitHub `…/tree/<branche>/<dossier>`. Absent si aucune config n’est hébergée. Alias : `configUrl` (URL absolue). |
| `pageUrl` | Non | URL **https** de la fiche ou galerie en ligne (« Voir sur RiceHub »). Alias accepté : `page`. |

Notes :

- Toutes les URL absolues doivent être en `https://` ; les chemins `http://`, `file://` ou `javascript:` sont refusés.
- Les chemins relatifs (`image`, `configs`) ne peuvent pas contenir `..` ni commencer par `/`.
- Une entrée est conservée si elle possède au moins un `title` et un `repoUrl` **ou** une `image` valide.

---

## Ajouter ou modifier une rice

1. Crée un dossier `<window-manager>/<nom-de-la-rice>/` à la racine (par exemple `niri/mon-bureau-sombre/`), en minuscules, avec des tirets.
2. Ajoute sa capture d’écran, de préférence en 16:9 : `screenshot.webp` (ou `.png`).
3. Ajoute ses configurations dans `configs/` (copie les fichiers/dossiers de dotfiles tels quels : `.config/…`, `.zshrc`, `dotfiles/…`, etc.). Cette étape est optionnelle mais recommandée.
4. Crée `rice.json` dans le dossier :

```json
{
  "wm": "Niri",
  "author": "MonPseudo",
  "title": "Mon bureau sombre",
  "description": "Configuration Niri avec barre waybar et thème sombre.",
  "repoUrl": "https://github.com/MonPseudo/mes-dotfiles",
  "image": "screenshot.webp",
  "pageUrl": "https://…/galerie",
  "configs": "configs"
}
```

5. Vérifie que le JSON est valide et que les chemins `image` / `configs` pointent bien vers des fichiers présents dans le dossier.
6. Régénère l’index léger puis vérifie qu’il contient bien la rice :
   ```bash
   python3 scripts/build_index.py
   git diff rices.json
   ```
7. Pousse la modification sur `main` (ou ouvre une *pull request*). L’application la récupérera au prochain rafraîchissement (**Actualiser**).

**Bon à savoir**

- Pour une rice existante, conserve son `id` et son dossier : cela garde les favoris, téléchargements et sauvegardes des utilisateurs.
- Pense à relancer `python3 scripts/build_index.py` après chaque modification d’une rice (métadonnées, capture, ajout ou suppression) : c’est `rices.json` qui est lu en priorité par l’application.
- Les captures sont désormais hébergées dans ce dépôt (plus de dépendance à un hébergeur d’images externe).
- Les fichiers de `configs/` sont copiés tels quels depuis le dépôt source. Les scripts d’installation des dépôts ne sont **jamais exécutés** par RiceHub : seuls les fichiers de configuration détectés sont copiés dans `$HOME`, avec sauvegarde préalable.
- Les liens symboliques et les scripts présents dans `configs/` sont conservés dans le dépôt mais ignorés lors de l’application.
- Certains dossiers `configs/` contiennent leur propre `.gitignore` (repris du dépôt source) : vérifie avec `git status --ignored` que les fichiers de config ne sont pas masqués avant de commiter, et utilise `git add -f` si nécessaire.
- Une rice sans dossier `configs/` reste visible et consultable ; *Télécharger* / *Appliquer* affichent alors l’erreur adaptée.

---

## Catalogue actuel

| Window manager | Créateur | Titre | Dossier | Configs |
| --- | --- | --- | --- | --- |
| bspwm | LambBread | Colourful NixOS rice | [`bspwm/colourful-nixos-rice`](bspwm/colourful-nixos-rice) | oui |
| bspwm | HynDuf | HynDuf's dotfiles | [`bspwm/hynduf-s-dotfiles`](bspwm/hynduf-s-dotfiles) | oui |
| dwm | tudorioan1 | dwm Minimal Desktop | [`dwm/dwm-minimal-desktop`](dwm/dwm-minimal-desktop) | oui |
| Hyprland | Zhaleff — BlackNode | BlackNode | [`hyprland/blacknode`](hyprland/blacknode) | oui |
| Hyprland | zhaleff — BlackNode Is Coffe | BlackNode Is Coffe | [`hyprland/blacknode-is-coffe`](hyprland/blacknode-is-coffe) | oui |
| Hyprland | ijadux2 | Catppuccin_mini | [`hyprland/catppuccin-mini`](hyprland/catppuccin-mini) | non |
| Hyprland | cebem1nt | cebem1nt's dotfiles | [`hyprland/cebem1nt-s-dotfiles`](hyprland/cebem1nt-s-dotfiles) | oui |
| Hyprland | NotAshelf | Dotfiles | [`hyprland/dotfiles`](hyprland/dotfiles) | oui |
| Hyprland | nickjj | dotfriedrice | [`hyprland/dotfriedrice`](hyprland/dotfriedrice) | oui |
| Hyprland | binoymanoj | HyprArch Dots | [`hyprland/hyprarch-dots`](hyprland/hyprarch-dots) | oui |
| Hyprland | raylee | HyprBreakcore | [`hyprland/hyprbreakcore`](hyprland/hyprbreakcore) | oui |
| Hyprland | Zhaleff — HyprCraft | HyprCraft | [`hyprland/hyprcraft`](hyprland/hyprcraft) | oui |
| Hyprland | binarylinuxx | [Hyprland] BLXshell material shell | [`hyprland/hyprland-blxshell-material-shell`](hyprland/hyprland-blxshell-material-shell) | oui |
| Hyprland | Beyonder | Hyprland + EndeavourOS | [`hyprland/hyprland-endeavouros`](hyprland/hyprland-endeavouros) | oui |
| Hyprland | berthosefin | Hyprland + Nord | [`hyprland/hyprland-nord`](hyprland/hyprland-nord) | oui |
| Hyprland | Grey-007 | Hyprmat | [`hyprland/hyprmat`](hyprland/hyprmat) | oui |
| Hyprland | plutonyumm | lazerbar | [`hyprland/lazerbar`](hyprland/lazerbar) | oui |
| Hyprland | michalpielka | minigruv | [`hyprland/minigruv`](hyprland/minigruv) | oui |
| Hyprland | AdiKsOn | MonoLand | [`hyprland/monoland`](hyprland/monoland) | oui |
| Hyprland | na-ive | NAnDoroid-shell | [`hyprland/nandoroid-shell`](hyprland/nandoroid-shell) | oui |
| Hyprland | Eshayat Al-Wasiu | Omarchy + Catppuccin Mocha Theme | [`hyprland/omarchy-catppuccin-mocha-theme`](hyprland/omarchy-catppuccin-mocha-theme) | oui |
| Hyprland | Aktyn | Practical Hyprland setup based on end_4 | [`hyprland/practical-hyprland-setup-based-on-end-4`](hyprland/practical-hyprland-setup-based-on-end-4) | oui |
| Hyprland | doccnova | Serene Hyprland (serene-hyprland) | [`hyprland/serene-hyprland-serene-hyprland`](hyprland/serene-hyprland-serene-hyprland) | oui |
| Hyprland | cybersnake223 | Vicious Viper | [`hyprland/vicious-viper`](hyprland/vicious-viper) | oui |
| i3 | SajidBytes | CLU inspired TRON | [`i3/clu-inspired-tron`](i3/clu-inspired-tron) | oui |
| i3 | Jotalea | Nullscapes-inspired rice | [`i3/nullscapes-inspired-rice`](i3/nullscapes-inspired-rice) | oui |
| KDE | Jotalea | I love catppuccin | [`kde/i-love-catppuccin`](kde/i-love-catppuccin) | non |
| MangoWM | melatonia | 🍀 meloworld | [`mangowm/meloworld`](mangowm/meloworld) | oui |
| Niri | TuJluGPaM | Niri worron/Ruby wannabe | [`niri/niri-worron-ruby-wannabe`](niri/niri-worron-ruby-wannabe) | oui |
| Qtile | cr1ogen | Qtile in Wayland | [`qtile/qtile-in-wayland`](qtile/qtile-in-wayland) | oui |
| Sway | _ORFLEM_ | [SwayFX/Hyprland] Just Enough Shell | [`sway/swayfx-hyprland-just-enough-shell`](sway/swayfx-hyprland-just-enough-shell) | oui |
| Sway | Szorfein | [SwayFX] Lovely Vibe | [`sway/swayfx-lovely-vibe`](sway/swayfx-lovely-vibe) | oui |
| XFCE | LambBread | My rice | [`xfce/my-rice`](xfce/my-rice) | oui |
| Other | Szorfein | SwayFX + EWW | [`other/swayfx-eww`](other/swayfx-eww) | oui |

**Rices sans configs hébergées** (dépôt source indisponible ou page non téléchargeable) :

- `hyprland/catppuccin-mini` — le dépôt source `ijadux2/Dotfiles` n’existe plus (404).
- `kde/i-love-catppuccin` — la source est un site web (`catppuccin.com`), sans dépôt de dotfiles ; la description d’origine précise d’ailleurs « dotfiles not available ».

---

## Licence et crédits

- **Structure, index `rices.json`, fiches `rice.json`, captures et miroirs de dotfiles de ce dépôt** : licence [MIT](LICENSE), dans la mesure permise par les licences d’origine.
- **Dotfiles et captures d’écran** : ils appartiennent à leurs autrices et auteurs respectifs et restent soumis à la licence de leurs dépôts d’origine. Chaque `rice.json` conserve le lien vers le dépôt source (`repoUrl`). Si tu es autrice/auteur d’une rice et souhaites son retrait, ouvre une *issue*.
- **Catalogue initial** : les 34 rices de départ sont issues de l’index public [`zhaleff/RiceHub`](https://github.com/zhaleff/RiceHub), migrées vers ce dépôt en dossiers autonomes.
