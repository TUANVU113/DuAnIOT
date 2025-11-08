import tkinter as tk
import serial
import time

# Cấu hình Serial
SERIAL_PORT = "COM3"  # Thay bằng cổng COM thực tế của bạn (kiểm tra bằng 'pio device list')
BAUD_RATE = 9600

# Khởi tạo giao diện Tkinter với bối cảnh đẹp
root = tk.Tk()
root.title("IoT Light Control")
root.geometry("400x300")  # Tăng kích thước để giao diện rộng rãi hơn
root.configure(bg="#f0f4f8")  # Bối cảnh nền màu xám nhạt hiện đại

# Biến lưu trạng thái
ldr_value = tk.StringVar(value="LDR: Waiting...")
led_state = tk.StringVar(value="LED: Waiting...")
mode = tk.StringVar(value="Auto")

# Kết nối Serial
try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)  # Chờ Arduino khởi động
except serial.SerialException:
    print("Error: Cannot connect to Arduino. Check COM port.")
    exit()

# Hàm cập nhật dữ liệu từ Arduino
def update_data():
    if ser.in_waiting > 0:
        line = ser.readline().decode('utf-8').strip()
        if line.startswith("LDR:"):
            ldr_value.set(f"LDR: {line.split(',')[0].split(':')[1]}")
            led_state.set(f"LED: {line.split(',')[1].split(':')[1]}")
    root.after(200, update_data)  # Lặp lại sau 200ms

# Hàm gửi lệnh bật/tắt LED
def toggle_led(state):
    if mode.get() == "Manual":
        print(f"Sending command: {state}")  # Debug: In lệnh gửi
        ser.write(str(state).encode())  # Gửi '1' hoặc '0'

# Hàm chuyển chế độ
def set_mode(new_mode):
    mode.set(new_mode)
    print(f"Sending mode: {new_mode[0]}")  # Debug: In lệnh gửi
    ser.write(new_mode[0].encode())  # Gửi 'A' hoặc 'M'

# Tạo frame để bố trí giao diện
frame = tk.Frame(root, bg="#f0f4f8", padx=20, pady=20)
frame.pack(expand=True)

# Tiêu đề
title_label = tk.Label(frame, text="Light Sensor Control", font=("Arial", 18, "bold"), bg="#f0f4f8", fg="#2c3e50")
title_label.pack(pady=10)

# Hiển thị giá trị LDR và LED
status_frame = tk.Frame(frame, bg="#f0f4f8")
status_frame.pack(pady=10)

ldr_label = tk.Label(status_frame, textvariable=ldr_value, font=("Arial", 12), bg="#f0f4f8", fg="#27ae60")
ldr_label.pack(side=tk.LEFT, padx=5)

led_label = tk.Label(status_frame, textvariable=led_state, font=("Arial", 12), bg="#f0f4f8", fg="#e74c3c")
led_label.pack(side=tk.LEFT, padx=5)

# Nút điều khiển
button_frame = tk.Frame(frame, bg="#f0f4f8")
button_frame.pack(pady=20)

turn_on_button = tk.Button(button_frame, text="Turn ON", command=lambda: toggle_led(1), 
                          font=("Arial", 12, "bold"), bg="#27ae60", fg="white", 
                          activebackground="#219653", width=12, height=2, relief="flat", bd=0)
turn_on_button.pack(side=tk.LEFT, padx=10)

turn_off_button = tk.Button(button_frame, text="Turn OFF", command=lambda: toggle_led(0), 
                           font=("Arial", 12, "bold"), bg="#e74c3c", fg="white", 
                           activebackground="#c0392b", width=12, height=2, relief="flat", bd=0)
turn_off_button.pack(side=tk.LEFT, padx=10)

# Nút chế độ
mode_frame = tk.Frame(frame, bg="#f0f4f8")
mode_frame.pack(pady=20)

auto_button = tk.Button(mode_frame, text="Auto Mode", command=lambda: set_mode("Auto"), 
                       font=("Arial", 12, "bold"), bg="#3498db", fg="white", 
                       activebackground="#2980b9", width=12, height=2, relief="flat", bd=0)
auto_button.pack(side=tk.LEFT, padx=10)

manual_button = tk.Button(mode_frame, text="Manual Mode", command=lambda: set_mode("Manual"), 
                         font=("Arial", 12, "bold"), bg="#9b59b6", fg="white", 
                         activebackground="#8e44ad", width=12, height=2, relief="flat", bd=0)
manual_button.pack(side=tk.LEFT, padx=10)

# Hiển thị chế độ hiện tại
mode_label = tk.Label(frame, textvariable=mode, font=("Arial", 12), bg="#f0f4f8", fg="#2c3e50")
mode_label.pack(pady=10)

# Bắt đầu cập nhật dữ liệu
root.after(200, update_data)

# Chạy giao diện
root.mainloop()

# Đóng Serial khi thoát
ser.close()