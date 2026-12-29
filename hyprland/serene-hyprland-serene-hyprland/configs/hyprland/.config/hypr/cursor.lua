hl.env("XCURSOR_SIZE", "30")
hl.env("HYPRCURSOR_SIZE", "30")
hl.env("XCURSOR_THEME", "Bibata-Modern-Classic")

hl.on("hyprland.start", function ()
  hl.exec_cmd("hyprctl setcursor Bibata-Modern-Classic 30")
end)

hl.config({
  cursor = {
    no_hardware_cursors = 2,
  }
})
