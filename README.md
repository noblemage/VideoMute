VideoMute
========

Conference Utility to take full control of your Camera & Microphone. Use hotkeys & glance at the current state by observing the tray icon. **The project is currently Windows Only.**

---

## Features

- Lightweight, runs silently in the background.
- Hotkeys for instant control.
- Toggle the Microphone & Camera, individually or together.
- Tray icon reflects the current status at a glance.

> **Windows Only:** This project is designed specifically for Windows and requires admin privileges to enable or disable camera devices.

---

## Tray Icon Status

- **Both Active:** Recording Icon  
- **Camera Only:** Camera icon 
- **Microphone Active:** Microphone icon  
- **Both Disabled:** Grayed out Recording Icon  

---

## Installation

1. Make sure you have **Python 3.x** installed.  
2. Clone the repository:

```bash
git clone https://github.com/noblemage/VideoMute.git
```

3. Navigate to the project folder:

```bash
cd VideoMute
```

4. Install required dependencies:

```bash
pip install -r requirements.txt
```

5. Run the program silently:

```bash
pythonw vidmute.py
```

> You will be prompted with a UAC dialogue as this script requires admin privileges for controlling camera devices.

---

## Hotkeys

| Hotkey    | Action             |
|-----------|------------------|
| `Alt + B` | Toggle Microphone |
| `Alt + V` | Toggle Camera     |

The tray icon will update to reflect the same.
Hotkeys can be customized by editing the keybinds in the script (See [keyboard docs](https://github.com/boppreh/keyboard/blob/master/README.md#keyboard.add_hotkey) for reference).

---

## Requirements

Install all dependencies using:

```bash
pip install -r requirements.txt
```

### **Dependencies:**
- pystray
- Pillow  
- keyboard  
- comtypes
- pycaw

---

## License

This project is licensed under the **MIT License**. See LICENSE.txt for details.

---

## Acknowledgments

- Built using [pystray](https://github.com/moses-palmer/pystray) for system tray icons  
- [pycaw](https://github.com/AndreMiras/pycaw) for microphone control  
- [keyboard](https://github.com/boppreh/keyboard) for hotkeys

---

## Contribution

Contributions are welcome! If you find bugs or have suggestions, feel free to **open an issue** or submit a **pull request**.

---
