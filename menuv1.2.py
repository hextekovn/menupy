import os
import socket
import psutil
import time
import platform
import sys

# ===== HÀM MỞ URL CHUẨN TERMUX =====
def open_url(link):
    try:
        os.system(f"xdg-open '{link}' >/dev/null 2>&1 &")
        print("Đã mở URL trên trình duyệt!")
    except:
        print("Không mở được URL!")

# ===== HIỆU ỨNG CHẠY CHỮ =====
def chaychu(text, speed=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

# ===== MÀU =====
red = "\033[31m"
xanhla = "\033[32m"
rs = "\033[0m"

# ===== CLEAR =====
def clear():
    os.system("clear")

# ===== ĐĂNG NHẬP =====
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
            print(f"{red}Nhập sai key rồi fen...{rs}")
            time.sleep(1)
            clear()

# ===== PING REALTIME =====
def ping_host():
    host = input("Nhập URL hoặc IP muốn ping: ")
    print(f"\nĐang ping realtime {host}... Nhấn Ctrl+C để dừng.\n")
    try:
        while True:
            response = os.system(
                f"ping -c 1 {host} > /dev/null 2>&1" if os.name != "nt"
                else f"ping -n 1 {host} >nul 2>&1"
            )
            if response == 0:
                print(f"{xanhla}{host} ✅ Online{rs}")
            else:
                print(f"{red}{host} ❌ Offline{rs}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n⏳ Đã dừng ping realtime...")
        input("Nhấn Enter để quay lại menu...")

# ===== CHECK IP =====
def check_ip_of_url():
    host = input("Nhập URL (vd: google.com): ")
    try:
        ip = socket.gethostbyname(host)
        print(f"\n👉 IP của {host} là: {ip}")
    except:
        print(f"{red}❌ Không tìm thấy IP!{rs}")
    input("\nNhấn Enter để quay lại menu...")

# ===== CPU + RAM REALTIME =====
def realtime_cpu_ram():
    print("\n===== REALTIME CPU & RAM =====")
    print("Nhấn Ctrl+C để thoát\n")
    try:
        while True:
            try:
                cpu_load = os.popen("uptime").read()
                load_avg = cpu_load.strip().split("load average:")[-1].split(",")[0].strip()
            except:
                load_avg = "Không xác định"

            ram = psutil.virtual_memory()
            total = round(ram.total / (1024**3), 2)
            used = round(ram.used / (1024**3), 2)
            free = round(ram.available / (1024**3), 2)

            clear()
            print(f"===== {xanhla}REALTIME CPU & RAM{rs} =====")
            print(f"CPU Load (1 min avg) : {load_avg}")
            print(f"Tổng RAM             : {total} GB")
            print(f"Đang dùng            : {used} GB")
            print(f"Còn trống            : {free} GB")
            print("===============================")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n⏳ Đã dừng realtime CPU & RAM...")
        input("Nhấn Enter để quay lại menu...")

# ===== THÔNG TIN MÁY =====
def device_info():
    clear()
    print(f"===== {xanhla}THÔNG TIN THIẾT BỊ{rs} =====")
    print(f"Hệ điều hành  : {platform.system()} {platform.release()}")
    print(f"Phiên bản OS  : {platform.version()}")
    print(f"Kiến trúc CPU : {platform.machine()}")
    print(f"Tên máy       : {platform.node()}")
    print(f"Số core CPU   : {psutil.cpu_count(logical=True)}")
    ram = psutil.virtual_memory()
    total = round(ram.total / (1024**3), 2)
    print(f"Tổng RAM      : {total} GB")
    print("===============================")
    input("Nhấn Enter để quay lại menu...")

# ===== HTOP =====
def run_htop():
    print("Kiểm tra htop...")
    ret = os.system("htop --version > /dev/null 2>&1")
    if ret != 0:
        print("Chưa cài htop. Đang cài đặt...")
        os.system("pkg update -y && pkg install -y htop")
    print("\nĐang mở htop... Nhấn q để thoát htop")
    os.system("htop")

# ===== BANNER ADMIN =====
def banner():
    while True:
        clear()
        chaychu(f"{xanhla}|{rs}{red}ADMIN: TRANKHOI{rs}", 0.03)
        chaychu(f"{xanhla}|I AM CYBER SECURITY {rs}", 0.03)
        chaychu(f"{xanhla}|DEV: PYTHON , C# , JAVASCRIPT , JSON , HTML , CSS{rs}", 0.03)
        chaychu(f"{xanhla}|MAKE: TOOL , MALWARE , APP , WEBSITE {rs}", 0.03)
        chaychu(f"{xanhla}|ZALO: 0963009425{rs}", 0.03)
        chaychu(f"[{red}1{rs}] {xanhla}Truy cập HEXTEKO{rs}", 0.03)
        chaychu(f"[{red}2{rs}] {xanhla}Về menu chính{rs}", 0.03)
        chaychu(f"[{red}3{rs}] {xanhla}Back{rs}", 0.03)

        choice3 = input("Nhập lựa chọn: ")

        if choice3 == "1":
            open_url("https://hextekovn.github.io/Profile/")
            input("Đã mở URL. Nhấn Enter để quay lại...")
        elif choice3 == "2":
            menu()
            break
        elif choice3 == "3":
            next_1()
            break
        else:
            print("Nhập sai lựa chọn...")
            input("Nhấn Enter để thử lại...")

# ===== NEXT MENU =====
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
            menu()
            break
        else:
            print("Nhập sai lựa chọn!")
            input("Enter để nhập lại...")

# ===== MENU CHÍNH =====
def menu():
    while True:
        clear()
        chaychu(f"{xanhla}╔{rs}{red}HEXTEKO-TOOL{rs}{xanhla}════════════════════════{rs}", 0.01)
        chaychu(f"{xanhla}║{rs}[{red}1{rs}] {xanhla}Realtime Ping URL/IP{rs}   [{red}6{rs}] {xanhla}Next{rs}", 0.01)
        chaychu(f"{xanhla}║{rs}[{red}2{rs}]{xanhla} Check IP của 1 URL {rs}", 0.01)
        chaychu(f"{xanhla}║{rs}[{red}3{rs}] {xanhla}Realtime CPU & RAM máy{rs}", 0.01)
        chaychu(f"{xanhla}║{rs}[{red}4{rs}]{xanhla} Thông tin thiết bị{rs}", 0.01)
        chaychu(f"{xanhla}║{rs}[{red}5{rs}] {xanhla}Htop check process{rs}", 0.01)
        chaychu(f"{xanhla}║{rs}[{red}0{rs}]{xanhla} Thoát{rs}", 0.01)
        chaychu(f"{xanhla}╚════════════════════════════════════{rs}", 0.01)

        choice = input("Nhập lựa chọn: ")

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
            print("Bye fen!")
            break
        else:
            print("Sai lựa chọn!")
            input("Nhấn Enter để thử lại...")

# ===== START TOOL =====
if __name__ == "__main__":
    login()