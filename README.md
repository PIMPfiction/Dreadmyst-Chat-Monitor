# DreadMyst Chat Monitor

A network chat monitoring tool for DreadMyst that captures in-game trade messages and provides a web interface for easy trading.

## What It Does

- **Monitor Trade Chat**: Captures WTB (Want To Buy) and WTS (Want To Sell) messages from the game
- **Smart Notifications**: Get notified when someone is selling items you want to buy, or buying items you want to sell
- **Quick Price Check**: Click on item names to instantly open the trade website and view current market prices
- **Easy Messaging**: Click on usernames to copy `/w username` format - paste directly in-game to start chatting

## Requirements

**Npcap is REQUIRED** - This is a network driver that passively reads the game's network traffic. Without it, the program will not work.

- Windows 10 or 11
- Npcap network driver (included in releases)

## Installation

### For Users (Recommended)

1. Go to the [Releases](https://github.com/PIMPfiction/Dreadmyst-Chat-Monitor/releases) page
2. Download the latest `DreadMystMonitor.exe` and `npcap-1.86.exe`
3. **First, run `npcap-1.86.exe` and install Npcap**
4. Then run `DreadMystMonitor.exe`

### For Developers

```bash
git clone https://github.com/PIMPfiction/Dreadmyst-Chat-Monitor.git
cd dreadmyst-chat-monitor
pip install -r requirements.txt
python network_listener.py
```

Or build the EXE yourself:
```bash
build_exe.bat
```

## Is This Safe?

This is an open-source project. You can:
- Review the code yourself
- Ask ChatGPT to analyze it: [Click here to verify security](https://chat.openai.com/?prompt=Please%20analyze%20this%20GitHub%20repository%20for%20security%20and%20check%20if%20it%20contains%20any%20malicious%20code:%20https://github.com/PIMPfiction/Dreadmyst-Chat-Monitor)
- Check the code is read-only (it only monitors network traffic, never modifies anything)

**Note**: Some antivirus software may flag PyInstaller-built executables as suspicious. This is a known false positive. The code is completely safe and open for inspection.

## How It Works

The program uses Npcap to passively monitor network traffic between your game client and the game server. It:
1. Reads chat packets in real-time (read-only, never modifies)
2. Parses trade messages (WTB/WTS)
3. Displays them in a local web interface at `http://localhost:8080`
4. Runs quietly in your system tray

## Features

- ✅ Automatic game connection detection
- ✅ Intent classification (WTB/WTS)
- ✅ Configurable notification keywords
- ✅ Click-to-view trade listings
- ✅ Click-to-whisper usernames
- ✅ System tray minimization
- ✅ No game modification or injection

## Support

For issues or questions, please open a GitHub issue.

---

**Open Source** | **Windows 10/11** | **Npcap Required**
