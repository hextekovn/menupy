import os
import socket
import psutil
import time
import platform
import sys
import importlib
import subprocess

def check_and_install(pkg):
    try:
        importlib.import_module(pkg)
    except ImportError:
        print(f"Đang cài {pkg} ...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])
        print(f"Cài xong {pkg}!\n")

# Đảm bảo psutil luôn có
check_and_install("psutil")

red = "\033[31m"
xanhla = "\033[32m"
rs = "\033[0m"
def clear():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def open_url(link):
    try:
        if os.name == 'nt':
            os.system(f'start "" "{link}" >nul 2>&1')
        elif sys.platform == 'darwin':
            os.system(f'open "{link}" >/dev/null 2>&1 &')
        else:
            os.system(f"xdg-open '{link}' >/dev/null 2>&1 &")
        print("Đã mở URL trên trình duyệt!")
    except Exception as e:
        print(f"{red}Không mở được URL! Lỗi: {e}{rs}")


def chaychu(text, speed=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()


def login():
    clear()
    key = "tkhoi"
    while True:
        nhapkey = input("Nhập key: ")
        if nhapkey == key:
            print(f"{xanhla}Login thành công...{rs}")
            time.sleep(1)
            clear()
            menu()
            break
        else:
            print(f"{red}Sai key rồi bro...{rs}")
            time.sleep(1)
            clear()


def ping_host():
    host = input("Nhập URL hoặc IP muốn ping: ")
    print(f"\nĐang ping realtime {host}... Nhấn Ctrl+C để dừng.\n")

    try:
        while True:
            if os.name == "nt":
                response = os.system(f"ping -n 1 {host} >nul 2>&1")
            else:
                response = os.system(f"ping -c 1 {host} > /dev/null 2>&1")
            
            if response == 0:
                print(f"{xanhla}{host} ✅ Online{rs}")
            else:
                print(f"{red}{host} ❌ Offline{rs}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n⏳ Đã dừng ping...")
        input("Nhấn Enter để quay lại menu...")
    except Exception as e:
        print(f"Lỗi: {e}")
        input("Nhấn Enter để quay lại menu...")


def check_ip_of_url():
    host = input("Nhập URL (vd: google.com): ")
    try:
        ip = socket.gethostbyname(host)
        print(f"\n👉 IP của {host} là: {ip}")
    except:
        print(f"{red}❌ Không tìm thấy IP!{rs}")
    input("\nNhấn Enter để quay lại menu...")

def realtime_cpu_ram():
    print("\n===== REALTIME CPU & RAM =====")
    print("Nhấn Ctrl+C để thoát\n")

    try:
        while True:
            cpu_percent = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory()
            total = round(ram.total / (1024**3), 2)
            used = round(ram.used / (1024**3), 2)
            free = round(ram.available / (1024**3), 2)

            clear()
            print(f"===== {xanhla}REALTIME CPU & RAM{rs} =====")
            print(f"Sử dụng CPU     : {cpu_percent}%")
            print(f"Tổng RAM        : {total} GB")
            print(f"Đang dùng       : {used} GB")
            print(f"Còn trống       : {free} GB")
            print("===============================")
    except KeyboardInterrupt:
        print("\n⏳ Dừng realtime CPU & RAM...")
        input("Nhấn Enter để quay lại menu...")

def menu2():
    while True:
        print("HEXTEKO-TOOL")


def device_info():
    clear()
    print(f"===== {xanhla}THÔNG TIN THIẾT BỊ{rs} =====")

    try:
        os_info = f"{platform.system()} {platform.release()} ({platform.version()})"
    except:
        os_info = "Không xác định"
    
    print(f"Hệ điều hành  : {os_info}")
    print(f"Kiến trúc CPU : {platform.machine()}")
    print(f"Tên máy       : {platform.node()}")
    print(f"Số core CPU   : {psutil.cpu_count(logical=True)}")
    ram = psutil.virtual_memory()
    print(f"Tổng RAM      : {round(ram.total/(1024**3),2)} GB")
    print("===============================")

    input("Nhấn Enter để quay lại menu...")


def run_htop():
    if os.name == 'nt':
        print(f"{red}Không hỗ trợ Windows!{rs}")
        input("Nhấn Enter để quay lại...")
        return

    print("Kiểm tra htop...")

    # Nhận diện Termux
    is_termux = os.path.exists("/data/data/com.termux")

    if os.system("htop --version > /dev/null 2>&1") != 0:
        print("Chưa có htop. Đang cài...")

        if is_termux:
            os.system("pkg install -y htop")
        else:
            os.system("sudo apt install -y htop")

    print("\nĐang mở htop... Nhấn q để thoát")
    os.system("htop")
    input("Nhấn Enter để quay lại menu...")


def banner():
    while True:
        clear()
        chaychu(f"{xanhla}|{rs}{red}ADMIN: TRANKHOI{rs}", 0.03)
        chaychu(f"{xanhla}|I AM CYBER SECURITY{rs}", 0.03)
        chaychu(f"{xanhla}|DEV: PYTHON , C# , JS , HTML , CSS{rs}", 0.03)
        chaychu(f"{xanhla}|MAKE: TOOL , MALWARE , APP , WEBSITE{rs}", 0.03)
        chaychu(f"{xanhla}|ZALO: 0963009425{rs}", 0.03)
        chaychu(f"[{red}1{rs}] {xanhla}Truy cập HEXTEKO{rs}", 0.03)
        chaychu(f"[{red}2{rs}] {xanhla}Menu chính{rs}", 0.03)
        chaychu(f"[{red}3{rs}] {xanhla}Back{rs}", 0.03)

        choice3 = input("Nhập lựa chọn: ")

        if choice3 == "1":
            open_url("https://hextekovn.github.io/Profile/")
            input("Nhấn Enter để quay lại...")
        elif choice3 == "2":
            menu()
            break
        elif choice3 == "3":
            next_1()
            break
        else:
            print("Sai lựa chọn!")
            input("Nhấn Enter để thử lại...")


def next_1():
    while True:
        clear()
        print(f"{xanhla}HEXTEKO-VN{rs}")
        print(f"[{red}1{rs}] {xanhla}ADMIN{rs}")
        print(f"[{red}2{rs}] {xanhla}Back{rs}")
        choice2 = input("Nhập lựa chọn: ")

        if choice2 == "1":
            banner()
        elif choice2 == "2":
            return
        else:
            print("Sai!")
            input("Enter để nhập lại...")


def menu():
    while True:
        clear()
        chaychu(f"{xanhla}╔{rs}{red}HEXTEKO-TOOL{rs}{xanhla}════════════════════════{rs}", 0.01) 
        chaychu(f"{xanhla}║{rs}[{red}1{rs}] {xanhla}Realtime Ping URL/IP{rs}   [{red}6{rs}] {xanhla}Next (Admin){rs}", 0.01) 
        chaychu(f"{xanhla}║{rs}[{red}2{rs}]{xanhla} Check IP của 1 URL {rs}", 0.01) 
        chaychu(f"{xanhla}║{rs}[{red}3{rs}] {xanhla}Realtime CPU & RAM máy{rs}", 0.01) 
        chaychu(f"{xanhla}║{rs}[{red}4{rs}]{xanhla} Thông tin thiết bị{rs}", 0.01) 
        chaychu(f"{xanhla}║{rs}[{red}5{rs}] {xanhla}Htop check process (Linux/Termux){rs}", 0.01) 
        chaychu(f"{xanhla}║{rs}[{red}0{rs}]{xanhla} Thoát{rs}", 0.01) 
        chaychu(f"{xanhla}╚════════════════════════════════════{rs}", 0.01)

        choice = input("Nhập lựa chọn: ")
        clear()

        if choice == "1":
            ping_host()
        elif choice == "2":
            check_ip_of_url()
        elif choice == "3":
            realtime_cpu_ram()
        elif choice == "4":
            device_info()
        elif choice == "5":
            run_htop()
        elif choice == "6":
            next_1()
        elif choice == "0":
            print("Bye bro!")
            break
        else:
            print(f"{red}Sai lựa chọn!{rs}")
            input("Nhấn Enter để thử lại...")

# ===== RUN APP =====
if __name__ == "__main__":
    login()
