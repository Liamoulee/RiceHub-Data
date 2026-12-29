import QtQuick
import QtQuick.Controls
import QtQuick.Dialogs
import Quickshell
import Qt.labs.platform as Platform

ShellRoot {
    Window {
        id: window
        width: 600
        height: 400
        visible: true
        title: "Wallpaper Picker"

        Platform.FileDialog {
            id: dialog
            fileMode: FileDialog.OpenFile
            nameFilters: ["JPEG (*.jpg *.jpeg)", "PNG (*.png)", "GIF (*.gif)"]

            onAccepted: {
                var img = file.toString().replace('file://', '')
                execDetached(["sh", "-c", `matugen -m dark image "${img}" && wallust run "${img}" && awww img --resize crop --transition-type center "${img}"`])
                execDetached(["sh", "-c", `echo '${img} = "${img}"' > $HOME/.config/hypr/image.conf`])
                execDetached(["notify-send", "--app-name=Wallpaper selector", "Changed wallpaper and color scheme"])
                window.close()
            }
            Component.onCompleted: open()
        }
    }
}
