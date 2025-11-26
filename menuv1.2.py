import os
import socket
import psutil
import time
import platform
import sys
import importlib
import subprocess
from datetime import datetime

# --- KHỞI TẠO MÀU SẮC ---
red = "\033[31m"
xanhla = "\033[32m"
vang = "\033[33m"
xanhduong = "\033[34m"
rs = "\033[0m"

# --- CÀI ĐẶT THƯ VIỆN NẾU CHƯA CÓ (CẢI TIẾN) ---
def check_and_install(pkg):
    """
    Kiểm tra và cài đặt thư viện cần thiết.
    Sử dụng subprocess.DEVNULL để quá trình cài đặt ngầm hơn.
    """
    try:
        importlib.import_module(pkg)
    except ImportError:
        print(f"[{vang}INFO{rs}] Đang cài thư viện {pkg} (ngầm)...")
        try:
            # Chạy pip install và chuyển hướng output/error sang DEVNULL để làm sạch màn hình
            subprocess.check_call([sys.executable, "-m", "pip", "install", pkg], 
                                  stdout=subprocess.DEVNULL, 
                                  stderr=subprocess.DEVNULL)
            print(f"[{xanhla}SUCCESS{rs}] Cài xong {pkg}!\n")
        except Exception as e:
            print(f"[{red}ERROR{rs}] Không thể cài {pkg}. Vui lòng cài thủ công: {e}\n")

# --- ĐẢM BẢO THƯ VIỆN CẦN THIẾT LUÔN CÓ ---
# Đảm bảo psutil luôn có
check_and_install("psutil")

# --- HÀM CƠ BẢN ---
def clear():
    """Xóa màn hình console."""
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def open_url(link):
    """Mở URL trên trình duyệt mặc định."""
    try:
        if os.name == 'nt':
            os.system(f'start "" "{link}" >nul 2>&1')
        elif sys.platform == 'darwin':
            os.system(f'open "{link}" >/dev/null 2>&1 &')
        else:
            os.system(f"xdg-open '{link}' >/dev/null 2>&1 &")
        print(f"[{xanhla}SUCCESS{rs}] Đã mở URL trên trình duyệt!")
    except Exception as e:
        print(f"[{red}ERROR{rs}] Không mở được URL! Lỗi: {e}")

def chaychu(text, speed=0.05):
    """Hiệu ứng chữ chạy."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def login():
    """Hàm đăng nhập cơ bản."""
    clear()
    key = "tkhoi"
    while True:
        nhapkey = input("Nhập key: ")
        if nhapkey == key:
            print(f"[{xanhla}SUCCESS{rs}] Login thành công...")
            time.sleep(1)
            clear()
            menu()
            break
        else:
            print(f"[{red}ERROR{rs}] Sai key rồi bro...")
            time.sleep(1)
            clear()

# --- CHỨC NĂNG MẠNG ---

def check_ip_of_url():
    """Kiểm tra IP (Phân giải tên miền)."""
    host = input("Nhập URL (vd: google.com): ")
    try:
        ip = socket.gethostbyname(host)
        print(f"\n👉 {xanhla}IP của {host} là: {ip}{rs}")
    except:
        print(f"{red}❌ Không tìm thấy IP!{rs}")
    input("\nNhấn Enter để quay lại menu...")

def check_latency():
    """Ping và đo độ trễ (latency) của host."""
    host = input("Nhập URL hoặc IP muốn kiểm tra độ trễ: ")
    count = 4 
    
    if os.name == "nt":
        command = f"ping -n {count} {host}"
    else:
        command = f"ping -c {count} {host}"

    print(f"\nĐang kiểm tra độ trễ của {host} ({count} lần)...")
    
    try:
        process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
        stdout, stderr = process.communicate()
        
        if process.returncode == 0:
            print(f"\n[{xanhla}SUCCESS{rs}] Kết nối thành công.")
            print("--- CHI TIẾT PING ---")
            print(stdout)
        else:
            print(f"\n[{red}ERROR{rs}] Không thể kết nối hoặc lỗi.")
            print("--- CHI TIẾT PING ---")
            print(stderr if stderr else stdout)

    except Exception as e:
        print(f"[{red}ERROR{rs}] Lỗi thực thi lệnh ping: {e}")
    
    input("\nNhấn Enter để quay lại menu...")

def basic_port_scanner():
    """Quét cổng cơ bản với danh sách cổng thông thường mở rộng."""
    target = input("Nhập IP hoặc URL muốn quét (vd: 127.0.0.1 hoặc example.com): ")
    
    # Danh sách các cổng thông thường mở rộng (20 cổng)
    common_ports = {
        21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS", 
        80: "HTTP", 110: "POP3", 135: "RPC", 139: "NetBIOS", 143: "IMAP",
        443: "HTTPS", 445: "SMB/CIFS", 993: "IMAPS", 995: "POP3S", 
        1723: "PPTP", 3306: "MySQL", 3389: "RDP", 5900: "VNC", 
        8080: "HTTP-Alt", 8443: "HTTPS-Alt"
    }
    open_ports = []
    
    try:
        # Phân giải tên miền thành IP
        ip = socket.gethostbyname(target)
        print(f"\n[{vang}INFO{rs}] Đang quét {len(common_ports)} cổng thông thường trên IP: {ip}...")
        
        for port, service in common_ports.items():
            # Tạo một socket mới
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.3) # Thiết lập timeout ngắn hơn để quét nhanh hơn
            
            # Thử kết nối
            result = sock.connect_ex((ip, port))
            
            if result == 0:
                print(f"[{xanhla}OPEN{rs}] Cổng {port:<5} ({service:<10}) đang {xanhla}MỞ{rs}")
                open_ports.append(f"{port} ({service})")
            
            sock.close()
            
        print(f"\n--- KẾT QUẢ TÓM TẮT ({target}) ---")
        if open_ports:
            print(f"Các cổng {xanhla}Đang Mở{rs}: {', '.join(open_ports)}")
        else:
            print(f"[{vang}WARNING{rs}] Không tìm thấy cổng mở nào trong danh sách quét ({len(common_ports)} cổng).")
            
    except socket.gaierror:
        print(f"[{red}ERROR{rs}] Không thể phân giải tên miền/IP.")
    except socket.error as e:
        print(f"[{red}ERROR{rs}] Lỗi kết nối socket: {e}")
    except Exception as e:
        print(f"[{red}ERROR{rs}] Lỗi không xác định: {e}")

    input("\nNhấn Enter để quay lại menu...")

def network_summary():
    """Hiển thị tóm tắt thông tin mạng."""
    clear()
    print(f"===== {xanhla}TÓM TẮT THÔNG TIN MẠNG{rs} =====")
    
    # Kiểm tra và cài đặt thư viện nếu thiếu
    check_and_install("psutil")
    
    stats = psutil.net_if_stats()
    addrs = psutil.net_if_addrs()
    
    for interface_name, interface_stats in stats.items():
        print(f"\n--- {xanhduong}Interface: {interface_name}{rs} ---")
        print(f"Trạng thái: {'UP' if interface_stats.isup else 'DOWN'}")
        print(f"Tốc độ (Mbps): {interface_stats.speed}")
        
        if interface_name in addrs:
            for addr in addrs[interface_name]:
                if addr.family == socket.AF_INET:
                    print(f"  {vang}IPv4{rs}: {addr.address}")
                    print(f"  Netmask: {addr.netmask}")
                elif addr.family == socket.AF_INET6:
                    print(f"  IPv6: {addr.address}")
                elif addr.family == psutil.AF_LINK:
                    print(f"  MAC: {addr.address}")
                    
    print("====================================")
    input("\nNhấn Enter để quay lại menu...")


# --- CHỨC NĂNG HỆ THỐNG ---

def realtime_cpu_ram():
    """Hiển thị thông tin CPU và RAM theo thời gian thực."""
    print(f"\n===== {xanhla}REALTIME CPU & RAM{rs} =====")
    print("Nhấn Ctrl+C để thoát\n")
    
    check_and_install("psutil")

    try:
        while True:
            cpu_percent = psutil.cpu_percent(interval=0.5)
            ram = psutil.virtual_memory()
            total = round(ram.total / (1024**3), 2)
            used = round(ram.used / (1024**3), 2)
            free = round(ram.available / (1024**3), 2)
            
            clear()
            print(f"===== {xanhla}REALTIME CPU & RAM{rs} ({datetime.now().strftime('%H:%M:%S')}) =====")
            print(f"Sử dụng CPU     : {cpu_percent}%")
            print(f"Tổng RAM        : {total} GB")
            print(f"Đang dùng       : {used} GB")
            print(f"Còn trống       : {free} GB")
            print("=============================================")
            time.sleep(0.5)
    except KeyboardInterrupt:
        print(f"\n[{vang}INFO{rs}] Dừng realtime CPU & RAM...")
        input("Nhấn Enter để quay lại menu...")

def device_info():
    """Hiển thị thông tin chi tiết thiết bị."""
    clear()
    print(f"===== {xanhla}THÔNG TIN THIẾT BỊ{rs} =====")
    
    check_and_install("psutil")

    try:
        os_info = f"{platform.system()} {platform.release()} ({platform.version()})"
    except:
        os_info = "Không xác định"
    
    print(f"Hệ điều hành    : {os_info}")
    print(f"Tên máy         : {platform.node()}")
    print(f"Kiến trúc CPU   : {platform.machine()}")
    print(f"Số core CPU     : {psutil.cpu_count(logical=True)} (Lô-gic)")
    try:
        print(f"Tần số CPU (Max): {round(psutil.cpu_freq().max / 1000, 2)} GHz")
    except:
        print("Tần số CPU (Max): Không xác định")
        
    ram = psutil.virtual_memory()
    print(f"Tổng RAM        : {round(ram.total/(1024**3),2)} GB")
    print(f"Thời gian hoạt động (Boot): {datetime.fromtimestamp(psutil.boot_time()).strftime('%Y-%m-%d %H:%M:%S')}")
    print("===============================")

    input("Nhấn Enter để quay lại menu...")


def run_htop():
    """Chạy htop (Yêu cầu Linux/Termux)."""
    if os.name == 'nt':
        print(f"[{red}ERROR{rs}] Không hỗ trợ Windows! Vui lòng dùng Task Manager hoặc Resource Monitor.")
        input("Nhấn Enter để quay lại...")
        return

    print(f"[{vang}INFO{rs}] Kiểm tra htop...")

    is_termux = os.path.exists("/data/data/com.termux")

    if os.system("htop --version > /dev/null 2>&1") != 0:
        print(f"[{vang}INFO{rs}] Chưa có htop. Đang cài...")

        if is_termux:
            if os.system("pkg install -y htop > /dev/null 2>&1") != 0:
                print(f"[{red}ERROR{rs}] Không thể cài htop bằng pkg.")
                input("Nhấn Enter để quay lại...")
                return
        else:
            # Chú ý: Cần quyền sudo
            print(f"[{vang}INFO{rs}] Cần quyền sudo để cài đặt. Vui lòng nhập mật khẩu nếu được hỏi.")
            if os.system("sudo apt update > /dev/null 2>&1 && sudo apt install -y htop > /dev/null 2>&1") != 0:
                print(f"[{red}ERROR{rs}] Không thể cài htop bằng apt.")
                input("Nhấn Enter để quay lại...")
                return

    print("\nĐang mở htop... Nhấn q để thoát")
    os.system("htop")
    input("Nhấn Enter để quay lại menu...")
    
def check_internet_speed_mock():
    """Thông báo về tính năng Kiểm tra tốc độ Internet."""
    print(f"\n[{vang}INFO{rs}] Để kiểm tra tốc độ internet chính xác cần một thư viện hoặc API bên ngoài (ví dụ: speedtest-cli).")
    print("Bạn có thể cài đặt speedtest-cli (pip install speedtest-cli) và tích hợp vào code.")
    print("Tính năng hiện tại chỉ là thông báo.")
    input("\nNhấn Enter để quay lại menu...")

# --- MENU & BANNER ---

def banner():
    """Hiển thị banner Admin."""
    while True:
        clear()
        print(f"===== {xanhla}HEXTEKO ADMIN INFO{rs} =====")
        chaychu(f"|{red}ADMIN: TRANKHOI{rs}", 0.03)
        chaychu(f"|I AM CYBER SECURITY (Education Focus){rs}", 0.03)
        chaychu(f"|DEV: PYTHON , C# , JS , HTML , CSS{rs}", 0.03)
        chaychu(f"|MAKE: TOOL , APP , WEBSITE{rs}", 0.03)
        chaychu(f"|ZALO: 0963009425{rs}", 0.03)
        print("==================================")
        
        print(f"[{red}1{rs}] {xanhla}Truy cập HEXTEKO Profile{rs}")
        print(f"[{red}2{rs}] {xanhla}Menu chính{rs}")
        print(f"[{red}3{rs}] {xanhla}Back (Tên nhóm){rs}")

        choice3 = input("Nhập lựa chọn: ")

        if choice3 == "1":
            open_url("https://hextekovn.github.io/Profile/")
            input("Nhấn Enter để quay lại...")
        elif choice3 == "2":
            return
        elif choice3 == "3":
            return
        else:
            print(f"[{red}ERROR{rs}] Sai lựa chọn!")
            input("Nhấn Enter để thử lại...")


def next_1():
    """Menu cấp 2 (Tên nhóm/Admin)."""
    while True:
        clear()
        print(f"[{xanhla}HEXTEKO-VN{rs}]")
        print(f"[{red}1{rs}] {xanhla}ADMIN{rs}")
        print(f"[{red}2{rs}] {xanhla}Back{rs}")
        choice2 = input("Nhập lựa chọn: ")

        if choice2 == "1":
            banner()
        elif choice2 == "2":
            return
        else:
            print(f"[{red}ERROR{rs}] Sai!")
            input("Enter để nhập lại...")


def menu():
    """Menu chính của công cụ."""
    while True:
        clear()
        # Chữ nghệ thuật/banner
        # code ═══ ║
        print("       ╦ ╦╔═╗═╗ ╦╔╦╗╔═╗╦╔═╔═╗")
        print("       ╠═╣║╣ ╔╩╦╝ ║ ║╣ ╠╩╗║ ║")
        print("       ╩ ╩╚═╝╩ ╚═ ╩ ╚═╝╩ ╩╚═╝")

        
        
        chaychu(f"[{red}1{rs}] {xanhla}Realtime CPU & RAM máy{rs}", 0.01)
        chaychu(f"[{red}2{rs}] {xanhla}Thông tin chi tiết thiết bị{rs}", 0.01)
        chaychu(f"[{red}3{rs}] {xanhla}Htop check process (Linux/Termux){rs}", 0.01)
        chaychu(f"[{red}4{rs}] {xanhla}Kiểm tra tốc độ Internet (Mock){rs}", 0.01)
        
        chaychu(f"[{red}5{rs}] {xanhla}Kiểm tra Độ trễ (Latency Check){rs}", 0.01)
        chaychu(f"[{red}6{rs}] {xanhla}Check IP của 1 URL{rs}", 0.01)
        chaychu(f"[{red}7{rs}] {xanhla}Quét Cổng Cơ bản (20 cổng thông thường){rs}", 0.01) # Cập nhật tên menu
        chaychu(f"[{red}8{rs}] {xanhla}Tóm tắt Thông tin Mạng (Interfaces){rs}", 0.01)
        chaychu(f"[{red}9{rs}] {xanhla}Next (Admin Info & Profile){rs}", 0.01)
        chaychu(f"[{red}0{rs}] {xanhla}Thoát{rs}", 0.01)
        

        choice = input("Nhập lựa chọn: ")
        clear()

        if choice == "1":
            realtime_cpu_ram()
        elif choice == "2":
            device_info()
        elif choice == "3":
            run_htop()
        elif choice == "4":
            check_internet_speed_mock()
        elif choice == "5":
            check_latency()
        elif choice == "6":
            check_ip_of_url()
        elif choice == "7":
            basic_port_scanner()
        elif choice == "8":
            network_summary()
        elif choice == "9":
            next_1()
        elif choice == "0":
            print(f"[{xanhla}INFO{rs}] Bye bro!")
            break
        else:
            print(f"[{red}ERROR{rs}] Sai lựa chọn!")
            input("Nhấn Enter để thử lại...")

# ===== RUN APP =====
if __name__ == "__main__":
    login()
