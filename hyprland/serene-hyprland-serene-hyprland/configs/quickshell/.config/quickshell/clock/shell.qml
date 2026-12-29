import QtQuick
import Quickshell
import Quickshell.Wayland

PanelWindow {
    id: clockWindow

    implicitWidth: 240
    implicitHeight: 70
    color: "transparent"
    WlrLayershell.layer: WlrLayer.Bottom
    anchors {
      right: true
      bottom: true
    }

    Text {
        id: clockText
        anchors.centerIn: parent

        text: Qt.formatDateTime(
            SystemClock.date,
            "HH:mm"
          )

        // Size and font
        font.pixelSize: 60
        font.family: "Digital Dreamers"

        // Color and outline
        color: "#ad82b7"              // ← main text color
        style: Text.Outline
        styleColor: "black"
        antialiasing: true
    }

    SystemClock {
        id: clock
        precision: SystemClock.Seconds
        enabled: true
        onDateChanged: {
            clockText.text = Qt.formatDateTime(date, "HH:mm")
        }
    }
}
