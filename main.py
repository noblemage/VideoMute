import ctypes
import subprocess
import sys

import comtypes
import keyboard
import pystray
from comtypes import CLSCTX_ALL
from PIL import Image
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


# To ask for admn. privileges
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False


if not is_admin():
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, " ".join(sys.argv), None, 1
    )
    sys.exit()

mic_live = True
cam_live = True

# Images for the tray icon
img_both_live = Image.open("icons/both_live.png")
img_mic_only = Image.open("icons/mic_only.png")
img_cam_only = Image.open("icons/cam_only.png")
img_safe = Image.open("icons/safe.png")


def update_tray_icon(icon):
    if mic_live and cam_live:
        icon.icon = img_both_live
        icon.title = "MIC & CAM - ON"
    elif mic_live and not cam_live:
        icon.icon = img_mic_only
        icon.title = "MIC - ON"
    elif not mic_live and cam_live:
        icon.icon = img_cam_only
        icon.title = "CAM - ON"
    else:
        icon.icon = img_safe
        icon.title = "MIC & CAM - OFF"


def toggle_mic(icon):
    global mic_live
    comtypes.CoInitialize()
    try:
        devices = AudioUtilities.GetMicrophone()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = interface.QueryInterface(IAudioEndpointVolume)

        # Invert the state
        mic_live = not mic_live
        volume.SetMute(0 if mic_live else 1, None)
        update_tray_icon(icon)
    finally:
        comtypes.CoUninitialize()
    print(f"Microphone status: {mic_live}")


def toggle_cam(icon):
    global cam_live
    cam_live = not cam_live
    verb = "Enable" if cam_live else "Disable"

    command = (
        f"Get-PnpDevice -PresentOnly | "
        f'Where-Object {{ $_.FriendlyName -match "Camera" -or $_.FriendlyName -match "Webcam" }} | '
        f"{verb}-PnpDevice -Confirm:$false"
    )
    subprocess.run(["powershell", "-Command", command], creationflags=0x08000000)
    print(f"Camera {verb}d")
    update_tray_icon(icon)


menu = pystray.Menu(pystray.MenuItem("Exit", lambda icon: icon.stop()))

icon = pystray.Icon("MediaControl", img_both_live, "Media Control", menu)

# Hotkey setup here,
keyboard.add_hotkey("alt+b", lambda: toggle_mic(icon))
keyboard.add_hotkey("alt+v", lambda: toggle_cam(icon))

print("Script Running. Use Alt+B (Mic) and Alt+V (Cam)")
icon.run()
