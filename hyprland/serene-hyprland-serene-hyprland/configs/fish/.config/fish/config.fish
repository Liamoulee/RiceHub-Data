fish_add_path $HOME/.local/bin

set -U fish_greeting
set CARGO_TARGET_DIR ~/.local/

set fish_cursor_dedfault line

fish_add_path ~/.cargo/bin
fish_add_path ~/tizen-studio/tools/ide/bin
fish_add_path ~/tizen-studio/tools

fastfetch
starship init fish | source
zoxide init fish | source

# overwrite greeting
# potentially disabling fastfetch
#function fish_greeting
#    # smth smth
#end
