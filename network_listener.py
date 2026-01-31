from scapy.all import sniff, TCP, IP, Raw
import logging
import sys
import os
import json
import threading
import time
import re
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler
from socketserver import ThreadingMixIn

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

DEFAULT_IP = "148.113.218.141"
DEFAULT_PORT = 16383

TARGET_IP = DEFAULT_IP
TARGET_PORT = DEFAULT_PORT
WEB_PORT = 8080

def find_available_port(start_port=8080, max_port=8100):
    import socket
    for port in range(start_port, max_port + 1):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.bind(('0.0.0.0', port))
            sock.close()
            return port
        except OSError:
            continue
    return None

def save_chat_message(username, message, timestamp):
    pass

def check_npcap():
    import ctypes
    try:
        ctypes.windll.LoadLibrary("wpcap.dll")
        return True
    except OSError:
        return False

def check_npcap_with_details():
    import ctypes
    import subprocess
    
    npcap_status = {
        "dll_available": False,
        "service_running": False,
        "error": None
    }
    
    try:
        ctypes.windll.LoadLibrary("wpcap.dll")
        npcap_status["dll_available"] = True
    except OSError as e:
        npcap_status["error"] = f"DLL not found: {e}"
    
    try:
        result = subprocess.run(
            ["sc", "query", "npcap"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if "RUNNING" in result.stdout:
            npcap_status["service_running"] = True
    except Exception as e:
        npcap_status["error"] = f"Service check failed: {e}"
    
    return npcap_status

def detect_game_connection():
    global TARGET_IP, TARGET_PORT
    import subprocess
    import re
    
    try:
        startupinfo = subprocess.STARTUPINFO()
        startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        
        process = subprocess.Popen(
            "netstat -bno", 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            shell=True,
            startupinfo=startupinfo
        )
        output, error = process.communicate()
        output = output.decode('cp1252', errors='ignore')

        lines = output.split('\r\n')
        
        for i, line in enumerate(lines):
            if "Dreadmyst.exe" in line:
                if i > 0:
                    conn_line = lines[i-1].strip()
                    if conn_line.startswith("TCP") and "ESTABLISHED" in conn_line:
                        parts = re.split(r'\s+', conn_line)
                        if len(parts) >= 3:
                            foreign_addr = parts[2]
                            if ':' in foreign_addr:
                                ip, port = foreign_addr.rsplit(':', 1)
                                TARGET_IP = ip
                                TARGET_PORT = int(port)
                                return True
    except Exception as e:
        pass
    return False

class ThreadingHTTPServer(ThreadingMixIn, HTTPServer):
    pass

class ChatHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass
    
    def do_GET(self):
        if self.path == '/':
            try:
                html_path = resource_path('templates/index.html')
                
                if not os.path.exists(html_path):
                    alt_paths = [
                        os.path.join(os.path.dirname(sys.executable), 'templates', 'index.html'),
                        os.path.join(os.getcwd(), 'templates', 'index.html'),
                    ]
                    for alt in alt_paths:
                        if os.path.exists(alt):
                            html_path = alt
                            break
                
                if os.path.exists(html_path):
                    with open(html_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    self.send_response(200)
                    self.send_header('Content-type', 'text/html; charset=utf-8')
                    self.end_headers()
                    self.wfile.write(content.encode('utf-8'))
                else:
                    error_html = f"""<html><head><title>Error</title></head>
                    <body style="background:#1e1e1e;color:#fff;font-family:monospace;padding:20px;">
                    <h1>Template Not Found</h1>
                    <p><b>Path:</b> {html_path}</p>
                    <p><b>sys._MEIPASS:</b> {getattr(sys, '_MEIPASS', 'N/A')}</p>
                    <p><b>os.getcwd():</b> {os.getcwd()}</p>
                    <p><b>sys.executable:</b> {sys.executable}</p>
                    </body></html>"""
                    self.send_response(500)
                    self.send_header('Content-type', 'text/html; charset=utf-8')
                    self.end_headers()
                    self.wfile.write(error_html.encode('utf-8'))
                    
            except Exception as e:
                import traceback
                tb = traceback.format_exc()
                error_html = f"""<html><head><title>Error</title></head>
                <body style="background:#1e1e1e;color:#fff;font-family:monospace;padding:20px;">
                <h1>500 Internal Server Error</h1>
                <p><b>Error:</b> {e}</p>
                <pre>{tb}</pre>
                </body></html>"""
                self.send_response(500)
                self.send_header('Content-type', 'text/html; charset=utf-8')
                self.end_headers()
                self.wfile.write(error_html.encode('utf-8'))

        elif self.path == '/bell.mp3':
            try:
                path = resource_path('bell.mp3')
                if os.path.exists(path):
                    with open(path, 'rb') as f:
                        content = f.read()
                    
                    self.send_response(200)
                    self.send_header('Content-type', 'audio/mpeg')
                    self.end_headers()
                    self.wfile.write(content)
                else:
                    self.send_error(404, "Sound file not found")
            except Exception as e:
                self.send_error(500, f"Audio Error: {e}")
            
        elif self.path == '/stream':
            self.send_response(200)
            self.send_header('Content-type', 'text/event-stream')
            self.send_header('Cache-Control', 'no-cache')
            self.send_header('Connection', 'keep-alive')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            client_queue = []
            clients.append(client_queue)
            
            try:
                while True:
                    if client_queue:
                        msg = client_queue.pop(0)
                        data = f"data: {json.dumps(msg)}\n\n"
                        self.wfile.write(data.encode('utf-8'))
                        self.wfile.flush()
                    else:
                        time.sleep(0.1)
            except Exception:
                pass
            finally:
                if client_queue in clients:
                    clients.remove(client_queue)
        else:
            self.send_error(404)

clients = []

logging.basicConfig(level=logging.ERROR)

def is_valid_username(username):
    if not username or len(username) < 2:
        return False
    ascii_count = sum(1 for c in username if c.isalnum())
    return ascii_count >= len(username) * 0.8

def is_valid_message(message):
    if not message or len(message) < 3:
        return False
    has_letter = any(c.isalpha() for c in message)
    return has_letter

def detect_intent(message):
    msg_lower = message.lower()
    
    buy_keywords = ['wtb', 'buy', 'lf ', 'need ', 'looking for']
    if any(keyword in msg_lower for keyword in buy_keywords):
        return 'WTB'
        
    sell_keywords = ['wts', 'sell', 'selling']
    if any(keyword in msg_lower for keyword in sell_keywords):
        return 'WTS'
        
    if '[' in message and ']' in message:
        return 'WTS'
        
    return 'UNKNOWN'

def parse_chat_message(payload_bytes):
    try:
        decoded = payload_bytes.decode('utf-8', errors='ignore')
        if '\x06' in decoded:
            after_marker = decoded.split('\x06', 1)[1]
            parts = after_marker.split('\x00')
            
            if len(parts) >= 2:
                message = parts[0].strip()
                username = parts[1].strip()
                
                if is_valid_username(username) and is_valid_message(message):
                    return username, message
        return None, None
    except Exception as e:
        return None, None

def packet_callback(packet):
    try:
        if not packet.haslayer(Raw):
            return
        
        payload = packet[Raw].load
        username, message = parse_chat_message(payload)
        
        if username and message:
            timestamp = datetime.now().strftime('%H:%M:%S')
            intent = detect_intent(message)
            
            msg_data = {
                "timestamp": timestamp,
                "username": username,
                "message": message,
                "intent": intent
            }
            
            for q in clients:
                q.append(msg_data)
                
    except Exception as e:
        pass

def check_admin():
    try:
        import ctypes
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except:
        return True

def start_web_server(port):
    server = ThreadingHTTPServer(('0.0.0.0', port), ChatHandler)
    print(f"WEB INTERFACE OPEN: http://localhost:{port}")
    server.serve_forever()

import tkinter as tk
from tkinter import messagebox
import webbrowser
import pystray
from PIL import Image
from pystray import MenuItem as item

def run_services():
    global TARGET_IP, TARGET_PORT, WEB_PORT
    
    if not check_admin():
        update_status("Admin rights recommended!")
        time.sleep(1)
    
    update_status("Searching for game connection...")
    time.sleep(0.5)
    
    if detect_game_connection():
        update_status(f"Game: {TARGET_IP}:{TARGET_PORT}")
    else:
        update_status(f"Default: {TARGET_IP}:{TARGET_PORT}")
    
    time.sleep(1)
    
    update_status("Finding available port...")
    available_port = find_available_port(WEB_PORT)
    if available_port is None:
        update_status("No available ports found!")
        return
    
    WEB_PORT = available_port
    
    update_status(f"Starting web server on port {WEB_PORT}...")
    try:
        web_thread = threading.Thread(target=start_web_server, args=(WEB_PORT,), daemon=True)
        web_thread.start()
        time.sleep(0.5)
        update_status(f"Web: localhost:{WEB_PORT}")
    except Exception as e:
        update_status(f"Web Error: {e}")
        return
    
    time.sleep(1)
    
    update_status("Listening to network...")
    try:
        bpf_filter = f"host {TARGET_IP} and tcp port {TARGET_PORT}"
        sniff(
            filter=bpf_filter,
            prn=packet_callback,
            store=False
        )
    except PermissionError:
        update_status("Permission error! Run as Admin.")
    except Exception as e:
        error_msg = str(e)
        if "Npcap" in error_msg or "winpcap" in error_msg.lower():
            update_status("Npcap not installed!")
        else:
            update_status(f"Error: {error_msg[:30]}")

def update_status(msg):
    if 'root' in globals() and root:
        try:
            lbl_status.config(text=msg)
        except:
            pass

def open_browser():
    webbrowser.open(f"http://localhost:{WEB_PORT}")

def quit_window(icon, item):
    icon.stop()
    root.destroy()
    sys.exit(0)

def show_window(icon, item):
    icon.stop()
    root.after(0, root.deiconify)

def withdraw_window():  
    root.withdraw()
    try:
        icon_path = resource_path("donkey.png")
        if not os.path.exists(icon_path):
             icon_path = resource_path("donkey.ico")
             
        image = Image.open(icon_path)
        menu = (item('Show', show_window), item('Exit', quit_window))
        icon = pystray.Icon("dreadmyst_monitor", image, "DreadMyst Monitor", menu)
        icon.run()
    except Exception as e:
        messagebox.showerror("Tray Error", str(e))
        root.deiconify()

def on_closing():
    if messagebox.askokcancel("Exit", "Exit or minimize to tray?\n\nOK: Exit\nCancel: Minimize to tray"):
        root.destroy()
        sys.exit(0)
    else:
        withdraw_window()

def on_minimize(event):
    if root.state() == 'iconic':
        withdraw_window()
        return "break"

if __name__ == "__main__":
    npcap_status = check_npcap_with_details()
    
    if not npcap_status["dll_available"]:
        import tkinter as tk
        from tkinter import messagebox
        
        root_err = tk.Tk()
        root_err.withdraw()
        
        error_details = npcap_status.get("error", "Unknown error")
        messagebox.showerror(
            "Npcap Required",
            "This program requires Npcap to monitor network traffic.\n\n"
            f"Error details: {error_details}\n\n"
            "Please install Npcap:\n"
            "https://npcap.com/#download\n\n"
            "After installation, run this program again."
        )
        
        import webbrowser
        webbrowser.open("https://npcap.com/#download")
        
        root_err.destroy()
        sys.exit(1)
    
    if not npcap_status["service_running"]:
        import tkinter as tk
        from tkinter import messagebox
        
        root_warn = tk.Tk()
        root_warn.withdraw()
        
        result = messagebox.askyesno(
            "Npcap Service Warning",
            "Npcap is installed but the service may not be running.\n\n"
            "Do you want to continue anyway?\n"
            "(You may need to start the Npcap service manually)"
        )
        
        root_warn.destroy()
        
        if not result:
            sys.exit(1)
    
    root = tk.Tk()
    root.title("DreadMyst Chat Monitor")
    root.geometry("350x220")
    root.resizable(False, False)
    root.configure(bg="#2d2d2d")
    
    try:
        ico_path = resource_path("donkey.ico")
        if os.path.exists(ico_path):
            root.iconbitmap(ico_path)
    except:
        pass
        
    lbl_title = tk.Label(root, text="Chat Monitor Active", font=("Segoe UI", 12, "bold"), fg="#ffffff", bg="#2d2d2d")
    lbl_title.pack(pady=10)
    
    lbl_status = tk.Label(root, text="Starting...", font=("Segoe UI", 9), fg="#cccccc", bg="#2d2d2d")
    lbl_status.pack(pady=5)
    
    instruction_text = "Click 'Open Web Interface' to view chat\nPort will be displayed in status below"
    lbl_instruction = tk.Label(root, text=instruction_text, font=("Segoe UI", 9), fg="#4caf50", bg="#2d2d2d", wraplength=300)
    lbl_instruction.pack(pady=5)
    
    btn_open = tk.Button(root, text="Open Web Interface", command=open_browser, bg="#007acc", fg="white", padx=10, pady=5, borderwidth=0)
    btn_open.pack(pady=10)
    
    lbl_hint = tk.Label(root, text="Click 'Cancel' on exit to minimize to tray", font=("Segoe UI", 8), fg="#666666", bg="#2d2d2d")
    lbl_hint.pack(side="bottom", pady=5)

    t = threading.Thread(target=run_services, daemon=True)
    t.start()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.bind("<Unmap>", lambda event: withdraw_window() if root.state() == 'iconic' else None)

    root.mainloop()
