import subprocess
import tkinter as tk
from tkinter import messagebox
import threading
import time
import keyboard

def send_root_command(keycode):
    def run_command():
        start_time = time.time()
        try:
            result = subprocess.run(
                ["adb", "shell", "su", "-c", f"input keyevent {keycode}"],
                capture_output=True,
                text=True,
                timeout=1  # Уменьшен таймаут для скорости
            )
            elapsed = (time.time() - start_time) * 1000
            if result.returncode == 0:
                print(f"Команда keyevent {keycode} выполнена за {elapsed:.2f} мс")
            else:
                messagebox.showerror("Ошибка", f"Ошибка ADB: {result.stderr}")
        except subprocess.TimeoutExpired:
            messagebox.showerror("Ошибка", "Команда зависла. Проверь USB.")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Исключение: {e}")

    threading.Thread(target=run_command, daemon=True).start()

def next_track():
    send_root_command("87")  # KEYCODE_MEDIA_NEXT

def prev_track():
    send_root_command("88")  # KEYCODE_MEDIA_PREVIOUS

def play_pause():
    send_root_command("85")  # KEYCODE_MEDIA_PLAY_PAUSE

# Горячие клавиши
def bind_hotkeys():
    keyboard.add_hotkey("right", next_track)  # Стрелка вправо -> следующий трек
    keyboard.add_hotkey("left", prev_track)  # Стрелка влево -> предыдущий трек
    keyboard.add_hotkey("space", play_pause)  # Пробел -> play/pause

# GUI
root = tk.Tk()
root.title("Music Control (Root + Keys)")
root.geometry("300x120")

btn_prev = tk.Button(root, text="Previous", command=prev_track)
btn_prev.pack(side=tk.LEFT, padx=10, pady=10)

btn_playpause = tk.Button(root, text="Play/Pause", command=play_pause)
btn_playpause.pack(side=tk.LEFT, padx=10, pady=10)

btn_next = tk.Button(root, text="Next", command=next_track)
btn_next.pack(side=tk.LEFT, padx=10, pady=10)

# Лейбл с подсказкой по горячим клавишам
label = tk.Label(root, text="Горячие клавиши: ← (Prev), → (Next), Пробел (Play/Pause)")
label.pack(pady=5)

# Запуск горячих клавиш
bind_hotkeys()

root.mainloop()