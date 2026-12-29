# Serene Hyprland
An Artix-centered Hyprland rice focused on simplicity, user-friendliness and easy install/management thanks to GNU Stow.

## Features
- Pre-configured "scratchpad-like" special workspace (Super+Z)
- Dynamic coloring with [AWWW](https://codeberg.org/LGFae/awww) (An Answer to your Wayland Wallpaper Woes), [Matugen](https://github.com/InioX/matugen) and [Wallust](https://codeberg.org/explosion-mental/wallust)
- Scripts for installing and removing packages (based on fzf) and changing wallpapers (based on [YAD](https://github.com/v1cont/yad))
- Clock widget based on [Quickshell](https://quickshell.org) on the desktop
- Easy management thanks to GNU Stow

## Manual installation
### WARNING!
For the nearest future, manual installation will be the only choice since I got no time to make an explicit installer script for it

1. Install YAY (that's mandatory):

```bash
git clone https://aur.archlinux.org/yay.git
cd yay
makepkg -si
```

2. Install dependencies (if you're on pure Arch, don't install `artix-pipewire-loader`:

```bash
yay -Syu hyprland hyprshot hyprlock hypridle pipewire pipewire-pulse pipewire-jack wireplumber artix-pipewire-loader clapboard fastfetch fzf yad yazi pcmanfm-qt jq walker elephant-all matugen wallust-bin qview mpc-qt qtcalc-git zed quickshell wlogout syshud swaync starship ironbar shed-sh ghostty kwybars-bin ark snappy-switcher kdeconnect hyprwave xorg-xhost xorg-xwayland gnome-keyring hyprpolkitagent xdg-desktop-portal-hyprland hyprpicker libnotify nerd-fonts ttf-apple-emoji stow ghostty advcpmv eza zoxide sysmenu
```

3. Clone the repository:

```bash
mkdir ~/.dotfiles && git clone https://codeberg.org/doccnova/serene-hyprland.git ~/.dotfiles
```

4. Enter the directory and manually install every config:

```bash
stow binaries
stow clapboard
stow fastfetch
stow shed
stow ghostty
stow hyprland
stow ironbar
stow matugen
stow quickshell
stow rofi
stow starship
stow swaync
stow syshud
stow walker
stow wallpapers
stow wallust
stow wlogout
stow yazi
stow zed
```

5. Change your user's shell:

```bash
sudo chsh -s /usr/bin/shed $USER
```

6. Start Hyprland your preferred way (I personally do like below):

```bash
dbus-run-session -- start-hyprland
```

7. Update HyprPM database and add HyprExpo (essential):

```bash
hyprpm update
hyprpm add https://github.com/hyprwm/hyprland-plugins
hyprpm enable hyprexpo
hyprpm reload
```

## FAQ, maybe?
1. Any other distro support except for Artix (and Arch)?

- Only openSUSE Tumbleweed, but in future since it's architecturally different from Arch-like distros.

2. How can I contribute?

- Open a new issue, select a preset or custom, and write what you wish to have or found a bug for me to fix.

3. How do I update to a newer version of the dotfiles?

- It's very simple. You just need to pull the update with git:

```bash
cd ~/.dotfiles && git pull
```

Then reboot:

```bash
loginctl reboot
```

4. Where can I follow the updates?

- I'll be uploading them on my [Mastodon](https://mastodon.social/@casanovaltd) and periodically on [r/UsabilityPorn](https://reddit.com/r/UsabilityPorn) on Reddit.

5. How can I open X?

- To open certain functions or apps, you need to use either menu (Walker) or keybinds. List of keybinds can be seen with the press of Super+Shift+/.
