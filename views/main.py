import tkinter as tk
from tkinter import messagebox

from calculation.counterTime import (
    format_elapsed_time,
    get_elapsed_time,
    start_counter,
)
from calculation.reports import add_shift
from calculation.salary import calculate_salary
from constants import (
    BG_COLOR,
    HOURLY_RATE,
    MAIN_WINDOW_HEIGHT,
    MAIN_WINDOW_WIDTH,
    TEXT_COLOR,
)


def create_main_window(user):
    window = tk.Tk()
    window.title("Расчёт зарплаты")
    window.geometry(f"{MAIN_WINDOW_WIDTH}x{MAIN_WINDOW_HEIGHT}")
    window.resizable(False, False)
    window.configure(bg=BG_COLOR)
    timer_state = {"start_time": None, "last_seconds": 0, "last_salary": 0}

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

    work_title = tk.Label(
        window,
        text="Учёт рабочего времени",
        font=("Arial", 13, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    work_title.pack(pady=(34, 12))

    timer_label = tk.Label(
        window,
        text="Смена не начата",
        font=("Arial", 12),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    timer_label.pack(pady=(0, 12))

    result_label = tk.Label(
        window,
        text="Отработанное время: 00:00:00",
        font=("Arial", 11),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    result_label.pack(pady=(0, 14))

    salary_label = tk.Label(
        window,
        text="Зарплата за смену: 0.00 руб.",
        font=("Arial", 11),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    salary_label.pack(pady=(0, 14))

    buttons_frame = tk.Frame(window, bg=BG_COLOR)
    buttons_frame.pack()

    def handle_start_work():
        timer_state["start_time"] = start_counter()
        timer_label.config(text="Смена идёт")
        result_label.config(text="Отработанное время: 00:00:00")
        salary_label.config(text="Зарплата за смену: 0.00 руб.")
        start_button.config(state=tk.DISABLED)
        finish_button.config(state=tk.NORMAL)

    def handle_finish_work():
        if timer_state["start_time"] is None:
            messagebox.showwarning("Внимание", "Сначала начните смену.")
            return

        elapsed_seconds = get_elapsed_time(timer_state["start_time"])
        salary = calculate_salary(elapsed_seconds, HOURLY_RATE)
        add_shift(user["login"], elapsed_seconds, salary)
        timer_state["start_time"] = None
        timer_state["last_seconds"] = elapsed_seconds
        timer_state["last_salary"] = salary
        timer_label.config(text="Смена завершена")
        result_label.config(
            text=f"Отработанное время: {format_elapsed_time(elapsed_seconds)}"
        )
        salary_label.config(text=f"Зарплата за смену: {salary:.2f} руб.")
        start_button.config(state=tk.NORMAL)
        finish_button.config(state=tk.DISABLED)

    start_button = tk.Button(
        buttons_frame,
        text="Начать работу",
        width=18,
        command=handle_start_work,
    )
    start_button.pack(side=tk.LEFT, padx=(0, 12), ipady=6)

    finish_button = tk.Button(
        buttons_frame,
        text="Завершить работу",
        width=18,
        state=tk.DISABLED,
        command=handle_finish_work,
    )
    finish_button.pack(side=tk.LEFT, ipady=6)

    return window
