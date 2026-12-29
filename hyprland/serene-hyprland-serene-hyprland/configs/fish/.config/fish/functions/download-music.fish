function download-music --wraps='yt-dlp -x --audio-format m4a --embed-thumbnail --embed-metadata' --description 'alias download-music=yt-dlp -x --audio-format m4a --embed-thumbnail --embed-metadata'
    yt-dlp -x --audio-format m4a --embed-thumbnail --embed-metadata $argv
end
