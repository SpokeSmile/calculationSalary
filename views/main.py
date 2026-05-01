import tkinter as tk

from constants import BG_COLOR, TEXT_COLOR, WINDOW_HEIGHT, WINDOW_WIDTH


def create_main_window(user):
    window = tk.Tk()
    window.title("Расчёт зарплаты")
    window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    window.resizable(False, False)
    window.configure(bg=BG_COLOR)

    title_label = tk.Label(
        window,
        text="Рабочее окно",
        font=("Arial", 16, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    title_label.pack(pady=(24, 18))

    login_label = tk.Label(
        window,
        text=f"Пользователь: {user['login']}",
        font=("Arial", 11),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    login_label.pack(pady=(0, 8))

    role_label = tk.Label(
        window,
        text=f"Роль: {user['role']}",
        font=("Arial", 11),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    role_label.pack()

    return window
