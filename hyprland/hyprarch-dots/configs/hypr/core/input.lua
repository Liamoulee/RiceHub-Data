hl.config({
  input = {
    kb_layout = "us",
    follow_mouse = 1,
    sensitivity = 0,
    kb_options = "caps:escape",

    touchpad = {
      natural_scroll = true,
      tap_to_click = true,
      drag_lock = false,
      tap_and_drag = true,
    },

    touchdevice = {
      transform = 0,
      output = "eDP-1", -- Map touchscreen coordinates to laptop display
      enabled = true,
    },
  },

  gestures = {
    -- workspace_swipe = true,
    -- workspace_swipe_fingers = 3,
    workspace_swipe_distance = 300,
    workspace_swipe_touch = true, -- Enable 1-to-1 touch workspace swiping directly on touchscreen
    workspace_swipe_invert = false,
    workspace_swipe_min_speed_to_force = 30,
    workspace_swipe_cancel_ratio = 0.5,
    workspace_swipe_create_new = true,
    workspace_swipe_direction_lock = true,
  },
})

-- Explicit touch device mapping for internal ThinkPad touchscreen
hl.device({
  name = "elan901c:00-04f3:2d19",
  output = "eDP-1",
  enabled = true,
})

hl.gesture({ fingers = 3, direction = "horizontal", action = "workspace" })
hl.gesture({ fingers = 3, direction = "vertical", action = "special" })
hl.gesture({ fingers = 4, direction = "vertical", action = "close" })

