return {
  {
    "3rd/image.nvim",
    opts = {},
    config = function(_, opts)
      require("image").setup(opts)
    end,
  },
  {
    "3rd/diagram.nvim",
    dependencies = { "3rd/image.nvim" },
    opts = {
      renderer_options = {
        mermaid = { theme = "dark" },
      },
    },
    config = function(_, opts)
      local status_ok, image = pcall(require, "image")
      if status_ok then
        image.setup()
      end
      require("diagram").setup(opts)
    end,
  },
}
