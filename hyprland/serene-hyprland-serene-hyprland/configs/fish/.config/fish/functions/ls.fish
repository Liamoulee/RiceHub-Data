function ls --wraps='eza -al --color=always --group-directories-first --icons' --wraps='eza --icons=always -a' --description 'alias ls=eza --icons=always -a'
    eza --icons=always -a $argv
end
