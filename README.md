# DreadMyst Chat Monitor

Monitor trade chat from DreadMyst and never miss a good deal.

## Features

- **Get Alerts for Items You Want to Buy** - Set keywords for items you're looking to buy, get notified instantly when someone sells them
- **Get Alerts for Items You Want to Sell** - Know immediately when someone wants to buy items you have in stock  
- **Check Prices Fast** - Click any item name to open the trade website and see current market prices
- **Message Players Easily** - Click any username to copy `/w username` - just paste in-game to start chatting
- **Runs in Background** - Minimizes to system tray, quietly monitors while you play
- **No Game Mods** - Pure network monitoring, never touches or modifies the game

## Requirements

**⚠️ Npcap is REQUIRED** - This network driver reads the game's chat traffic. Without it, nothing works.

- Windows 10 or Windows 11
- Npcap driver (download below)

## Installation

### Download & Run (Easy Way)

1. Download `npcap-1.86.exe` and `DreadMystMonitor.exe` from [Releases](https://github.com/PIMPfiction/Dreadmyst-Chat-Monitor/releases)
2. **Install Npcap first** - Run `npcap-1.86.exe` (just click Next a few times)
3. Run `DreadMystMonitor.exe`
4. Open your browser to `http://localhost:8080` when prompted

### Run From Source (For Developers)

```bash
git clone https://github.com/PIMPfiction/Dreadmyst-Chat-Monitor.git
cd Dreadmyst-Chat-Monitor
pip install -r requirements.txt
python network_listener.py
```

Or build your own EXE:
```bash
build_exe.bat
```

## Is It Safe?

Yes. This is open source and does nothing malicious:
- Only **reads** network traffic (never sends anything)
- Never modifies game files or memory
- No keylogging, no data collection
- Code is fully visible for inspection

**Antivirus Warning:** Some antivirus programs flag PyInstaller EXEs as suspicious. This is a false positive. You can [ask ChatGPT to verify the code](https://chat.openai.com/?prompt=Please%20analyze%20this%20GitHub%20repository%20for%20security%20and%20check%20if%20it%20contains%20any%20malicious%20code:%20https://github.com/PIMPfiction/Dreadmyst-Chat-Monitor) or review it yourself.

## Support

Have issues? Open a ticket on GitHub.

---

**Free & Open Source** | **Windows 10/11** | **Npcap Required**
