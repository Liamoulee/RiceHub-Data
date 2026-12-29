function mount-music --wraps='sshfs emirhan@192.168.0.108:/home/emirhan/Музыка Музыка' --description 'alias mount-music=sshfs emirhan@192.168.0.108:/home/emirhan/Музыка Музыка'
    sshfs emirhan@192.168.0.108:/home/emirhan/Музыка Музыка $argv
end
