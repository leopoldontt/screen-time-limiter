# Screen Time Limiter

A simple Python script to help manage computer usage time, perfect for parents who want to set screen time limits for their children.

## Features

- **Countdown Timer**: Set a specific number of minutes for computer usage
- **Auto-Lock**: Automatically locks the Windows screen when time expires
- **Volume Mute**: Silences the system volume before locking
- **Cancel Option**: Press `Ctrl+C` to cancel the countdown at any time

## Requirements

- Windows operating system
- Python 3.x

## Usage

1. Run the script:
   ```bash
   python screen_time_limiter.py
   ```

2. Enter the number of minutes allowed for screen time

3. The countdown will display in the terminal

4. When time expires, the computer will:
   - Mute the system volume
   - Lock the screen (password required to unlock)

## How It Works

The script uses Windows system commands to:
- Send a mute key press via PowerShell
- Lock the workstation using `rundll32.exe`

## License

MIT License - Feel free to use and modify as needed.

---

*Made with love to help manage screen time for kids.*
