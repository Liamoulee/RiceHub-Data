hl.window_rule({
  name = "airctl-float",
  match = {
    class = "io.github.airctl",
  },
  float = true,
})

hl.window_rule({
  name = "waydroid-fs",
  match = {
    class = "Waydroid",
  },
  fullscreen = true,
})

hl.window_rule({
  name = "waydroid-instant",
  match = {
    class = "io.github.airctl",
  },
  immediate = true,
})

hl.window_rule({
  name = "overskride-float",
  match = {
    class = "io.github.kaii_lb.Overskride",
  },
  float = true,
})

hl.window_rule({
  name = "yad-float",
  match = {
    class = "yad",
  },
  float = true,
})

hl.config({
    misc = {
        force_default_wallpaper = -1,    -- Set to 0 or 1 to disable the anime mascot wallpapers
        disable_hyprland_logo   = false, -- If true disables the random hyprland logo / anime girl background. :(
    },
})
