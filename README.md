# RiceHub-Data

> **Catalogue officiel de rices pour [RiceHub](https://github.com/Liamoulee/RiceHub).**

Ce dépôt centralise toutes les rices affichées par l’application RiceHub : window manager, créateur, description, dépôt de dotfiles (GitHub, Codeberg, GitLab…) et capture d’écran. L’application récupère ce catalogue automatiquement depuis GitHub — aucune rice n’est codée en dur dans l’application.

**34 rices · 10 window managers** (Hyprland : 21 · bspwm : 2 · i3 : 2 · Sway : 2 · dwm : 1 · KDE : 1 · MangoWM : 1 · Niri : 1 · Qtile : 1 · XFCE : 1 · Other : 1)

---

## Contenu du dépôt

| Fichier | Rôle |
| --- | --- |
| `rices.json` | **Catalogue complet** lu par l’application RiceHub. C’est le seul fichier à modifier pour ajouter, corriger ou supprimer une rice. |
| `README.md` | Cette documentation : format des données, guide de contribution et liste des rices. |
| `LICENSE` | Licence MIT du dépôt. |

---

## Comment RiceHub lit ce dépôt

1. La source par défaut de l’application est **`Liamoulee/RiceHub-Data`** (modifiable dans *Paramètres → Dépôt GitHub*).
2. Au lancement (et toutes les 15 minutes), RiceHub demande **`rices.json`** :
   - via l’API GitHub (`GET /repos/Liamoulee/RiceHub-Data/contents/rices.json`, avec `ETag` pour éviter les requêtes inutiles) ;
   - avec repli sur `https://raw.githubusercontent.com/Liamoulee/RiceHub-Data/HEAD/rices.json`.
3. Le catalogue analysé est mis en cache localement (`~/.cache/ricehub/catalog_cache.json`) pour un fonctionnement hors ligne.
4. Les étoiles, dates de mise à jour et descriptions GitHub des dépôts de chaque rice sont récupérées séparément (cache 6 h), de façon facultative : elles ne figurent pas dans `rices.json`.
5. Pour les anciennes sources dépourvues de `rices.json`, l’application conserve un repli sur un `README.md` au format historique (bloc `<!-- RICES:START --> … <!-- RICES:END -->`).

> Pour qu’une modification soit visible dans l’application, il suffit de la pousser sur la branche par défaut de ce dépôt, puis de cliquer sur **Actualiser** dans RiceHub.

---

## Format de `rices.json`

Le fichier est un objet JSON UTF-8 :

```json
{
  "version": 1,
  "updatedAt": "2026-12-29T15:35:59Z",
  "rices": [
    {
      "id": "hyprland-monoland-a6264913",
      "wm": "Hyprland",
      "author": "AdiKsOn",
      "title": "MonoLand",
      "description": "A Monochromatic themed Hyprland rice with Quickshell widgets…",
      "fallbackDescription": false,
      "repoUrl": "https://github.com/AdiKsOnDev/Monoland",
      "imageUrl": "https://i.ibb.co/bM2FpFkC/capture.webp",
      "pageUrl": "https://ricehubx.vercel.app/rice/adikson-monoland-b40ff4"
    }
  ]
}
```

Une liste de rices directement à la racine (`[ {...}, … ]`) est également acceptée, mais le format avec `version` / `updatedAt` / `rices` est recommandé.

### Champs d’une rice

| Champ | Obligatoire | Description |
| --- | --- | --- |
| `id` | Non | Identifiant stable (lettres, chiffres, `_`, `-`, `.` ; max 128 caractères, sans `..`). **Ne le change pas** pour une rice existante : favoris, téléchargements et sauvegardes locales y sont rattachés. S’il est absent ou invalide, il est généré à partir du WM, du créateur, du titre et du dépôt. |
| `wm` | Recommandé | Window manager ou environnement de bureau (ex. `Hyprland`, `bspwm`, `dwm`, `Niri`, `Sway`, `i3`, `KDE`, `XFCE`…). Par défaut : `Other`. Les rices `Other` sont comptées à part dans les statistiques mais restent affichées. |
| `author` | Oui | Nom du créateur / de la créatrice de la rice. Alias accepté : `creator`. |
| `title` | Oui | Nom court de la rice, affiché sous la forme `[WM] Titre`. Alias accepté : `name`. |
| `description` | Recommandé | Description libre affichée dans la fiche de la rice. Alias accepté : `desc`. |
| `repoUrl` | Oui* | URL **https** du dépôt de dotfiles. GitHub, GitLab, Codeberg et SourceHut sont pris en charge par le téléchargement ; une URL GitHub peut viser une branche et un sous-dossier (`…/tree/<branche>/<sous-dossier>`). Une page non téléchargeable (ex. site web) reste affichable mais *Télécharger* / *Appliquer* afficheront une erreur claire. Alias acceptés : `repo`, `repository`, `github`. |
| `imageUrl` | Recommandé* | URL **https** de la capture d’écran (format 16:9 conseillé). Alias acceptés : `image`, `screenshot`, `thumbnail`. |
| `pageUrl` | Non | URL **https** de la fiche ou galerie en ligne (« Voir sur RiceHub »). Alias accepté : `page`. |
| `fallbackDescription` | Non | Booléen : indique que la description est générique ou de secours (affichage discret). |

\* Une entrée est conservée si elle possède au moins un `title` et un `repoUrl` **ou** une `imageUrl` valides en https. Les entrées sans titre, sans dépôt et sans image sont ignorées. Les identifiants en double sont automatiquement suffixés pour rester uniques.

---

## Ajouter ou modifier une rice

1. Édite `rices.json` (ou ouvre une *pull request*).
2. Ajoute un objet dans le tableau `"rices"` :

```json
{
  "wm": "Niri",
  "author": "MonPseudo",
  "title": "Mon bureau sombre",
  "description": "Configuration Niri avec barre waybar et thème sombre.",
  "repoUrl": "https://github.com/MonPseudo/mes-dotfiles",
  "imageUrl": "https://…/capture.webp",
  "pageUrl": "https://…/galerie"
}
```

3. Vérifie que le JSON est valide et que les URL commencent par `https://`.
4. Mets à jour `updatedAt` avec la date du jour au format ISO 8601 (`AAAA-MM-JJTHH:MM:SSZ`).
5. Pousse la modification sur `main` (ou ouvre une *pull request*). L’application la récupérera au prochain rafraîchissement.

**Bon à savoir**

- L’`id` est optionnel : si tu l’omets, RiceHub le calcule automatiquement et de façon stable. Pour une nouvelle rice, tu peux donc ne pas le renseigner.
- Les URL doivent être en `https://` ; les chemins `http://`, `file://` ou `javascript:` sont refusés.
- Les captures d’écran restent hébergées là où elles se trouvent (`imageUrl`) : ce dépôt ne stocke pas les images.
- Les scripts d’installation des dépôts de dotfiles ne sont **jamais exécutés** par RiceHub : seuls les fichiers de configuration sont copiés, avec sauvegarde préalable.
- Les dépôts privés ne sont pas téléchargeables (l’archive et le clone sont anonymes).

---

## Catalogue actuel

| Window manager | Créateur | Titre | Dépôt |
| --- | --- | --- | --- |
| Hyprland | AdiKsOn | MonoLand | [dépôt](https://github.com/AdiKsOnDev/Monoland) |
| Hyprland | Aktyn | Practical Hyprland setup based on end_4 | [dépôt](https://github.com/Aktyn/hyprland-setup) |
| Hyprland | berthosefin | Hyprland + Nord | [dépôt](https://github.com/berthosefin/dots) |
| Hyprland | Beyonder | Hyprland + EndeavourOS | [dépôt](https://github.com/AdhikariKapil/dotfiles) |
| Hyprland | binarylinuxx | [Hyprland] BLXshell material shell | [dépôt](https://github.com/binarylinuxx/dots.git) |
| Hyprland | binoymanoj | HyprArch Dots | [dépôt](https://github.com/binoymanoj/dotfiles) |
| Hyprland | cebem1nt | cebem1nt's dotfiles | [dépôt](https://github.com/cebem1nt/dotfiles) |
| Hyprland | cybersnake223 | Vicious Viper | [dépôt](https://github.com/Cybersnake223/Hypr) |
| Hyprland | doccnova | Serene Hyprland (serene-hyprland) | [dépôt](https://codeberg.org/doccnova/serene-hyprland) |
| Hyprland | Eshayat Al-Wasiu | Omarchy + Catppuccin Mocha Theme | [dépôt](https://github.com/ESHAYAT102/dotfiles) |
| Hyprland | Grey-007 | Hyprmat | [dépôt](https://github.com/Grey-007/Hyprmat-dots) |
| Hyprland | ijadux2 | Catppuccin_mini | [dépôt](https://github.com/ijadux2/Dotfiles) |
| Hyprland | michalpielka | minigruv | [dépôt](https://github.com/michal-pielka/dotfiles) |
| Hyprland | na-ive | NAnDoroid-shell | [dépôt](https://github.com/na-ive/nandoroid-shell) |
| Hyprland | nickjj | dotfriedrice | [dépôt](https://github.com/nickjj/dotfriedrice) |
| Hyprland | NotAshelf | Dotfiles | [dépôt](https://github.com/NotAShelf/dotfiles) |
| Hyprland | plutonyumm | lazerbar | [dépôt](https://github.com/plutonium-sh/lazerbar) |
| Hyprland | raylee | HyprBreakcore | [dépôt](https://github.com/HeroHunterIguess/Darkblue-breakcore-Hyprland/tree/main) |
| Hyprland | Zhaleff — BlackNode | BlackNode | [dépôt](https://github.com/zhaleff/BlackNode) |
| Hyprland | zhaleff — BlackNode Is Coffe | BlackNode Is Coffe | [dépôt](https://github.com/zhaleff/BlackNode) |
| Hyprland | Zhaleff — HyprCraft | HyprCraft | [dépôt](https://github.com/zhaleff/hyprcraft) |
| bspwm | HynDuf | HynDuf's dotfiles | [dépôt](https://github.com/HynDuf/dotfiles) |
| bspwm | LambBread | Colourful NixOS rice | [dépôt](https://github.com/LambBread/my-dotfiles) |
| i3 | Jotalea | Nullscapes-inspired rice | [dépôt](https://github.com/Jotalea/i3-dots) |
| i3 | SajidBytes | CLU inspired TRON | [dépôt](https://github.com/sajidbytes/CLUNUX) |
| Sway | _ORFLEM_ | [SwayFX/Hyprland] Just Enough Shell | [dépôt](https://github.com/ORFLEM/just_enough_shell/tree/main) |
| Sway | Szorfein | [SwayFX] Lovely Vibe | [dépôt](https://github.com/szorfein/dotfiles) |
| dwm | tudorioan1 | dwm Minimal Desktop | [dépôt](https://github.com/tudorioan1/dwm-tudor) |
| KDE | Jotalea | I love catppuccin | [dépôt](https://catppuccin.com/) |
| MangoWM | melatonia | 🍀 meloworld | [dépôt](https://github.com/melatonia/meloworld-dotfiles) |
| Niri | TuJluGPaM | Niri worron/Ruby wannabe | [dépôt](https://github.com/SpasaevDonut/ruby_quickshell_rice) |
| Qtile | cr1ogen | Qtile in Wayland | [dépôt](https://github.com/cr1ogen/cr1odots) |
| XFCE | LambBread | My rice | [dépôt](https://github.com/LambBread/my-dotfiles) |
| Other | Szorfein | SwayFX + EWW | [dépôt](https://github.com/szorfein/dotfiles) |

---

## Licence et crédits

- **Index et documentation de ce dépôt** : licence [MIT](LICENSE).
- **Dotfiles et captures d’écran** : ils appartiennent à leurs autrices et auteurs respectifs et restent soumis à la licence de leurs dépôts d’origine. Ce dépôt ne fait que référencer leurs URL.
- **Catalogue initial** : les 34 rices de départ sont issues de l’index public [`zhaleff/RiceHub`](https://github.com/zhaleff/RiceHub), migré au format `rices.json` pour RiceHub.
