import tkinter as tk
from tkinter import messagebox

from calculation.authServer import check_credentials
from constants import BG_COLOR, TEXT_COLOR, WINDOW_HEIGHT, WINDOW_WIDTH
from views.main import create_main_window


def show_status(status_label, message, color):
    status_label.config(text=message, fg=color)


def validate_fields(login, password, status_label):
    if not login:
        show_status(status_label, "Введите логин.", "#b00020")
        return False

    if not password:
        show_status(status_label, "Введите пароль.", "#b00020")
        return False

    return True


def handle_auth(login_entry, password_entry, status_label, window):
    login = login_entry.get().strip()
    password = password_entry.get()

    if not validate_fields(login, password, status_label):
        return

    user = check_credentials(login, password)
    if user:
        show_status(status_label, "Авторизация выполнена успешно.", "#18794e")
        messagebox.showinfo("Успех", "Добро пожаловать в систему.")
        window.destroy()
        create_main_window(user).mainloop()
        return

    show_status(status_label, "Неверный логин или пароль.", "#b00020")


def create_auth_window():
    window = tk.Tk()
    window.title("Авторизация")
    window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    window.resizable(False, False)
    window.configure(bg=BG_COLOR)

    title_label = tk.Label(
        window,
        text="Вход в систему",
        font=("Arial", 16, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    title_label.pack(pady=(24, 18))

    login_label = tk.Label(
        window,
        text="Логин",
        anchor="w",
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    login_label.pack(fill="x")

    login_entry = tk.Entry(window, font=("Arial", 11))
    login_entry.pack(fill="x", pady=(6, 14), ipady=4)
    login_entry.focus()

    password_label = tk.Label(
        window,
        text="Пароль",
        anchor="w",
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    password_label.pack(fill="x")

    password_entry = tk.Entry(window, show="*")
    password_entry.pack(fill="x", pady=(6, 8), ipady=4)

    status_label = tk.Label(
        window,
        text="",
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    status_label.pack(fill="x", pady=(12, 12))

    login_button = tk.Button(
        window,
        text="Войти",
        activebackground="#161616",
        activeforeground="white",
        command=lambda: handle_auth(login_entry, password_entry, status_label, window),
    )
    login_button.pack(fill="x", ipady=8)

    window.bind(
        "<Return>",
        lambda event: handle_auth(login_entry, password_entry, status_label, window),
    )

    return window
