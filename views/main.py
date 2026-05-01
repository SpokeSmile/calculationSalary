import tkinter as tk
from tkinter import messagebox

from calculation.analytics import get_chart_data
from calculation.authServer import add_user
from calculation.counterTime import (
    format_elapsed_time,
    get_elapsed_time,
    start_counter,
)
from calculation.reports import add_shift, get_salary_report_lines, save_daily_report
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

    logout_button = tk.Button(
        window,
        text="Выйти",
        width=16,
        command=lambda: handle_logout(window),
    )
    logout_button.pack(pady=(14, 0), ipady=4)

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

    if user["role"] == "admin":
        admin_title = tk.Label(
            window,
            text="Функции администратора",
            font=("Arial", 13, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR,
        )
        admin_title.pack(pady=(34, 12))

        report_button = tk.Button(
            window,
            text="Посмотреть отчётность",
            width=28,
            command=lambda: show_report_window(window),
        )
        report_button.pack(ipady=6)

        register_button = tk.Button(
            window,
            text="Добавить пользователя",
            width=28,
            command=lambda: show_registration_window(window),
        )
        register_button.pack(pady=(10, 0), ipady=6)

        chart_button = tk.Button(
            window,
            text="Показать график зарплат",
            width=28,
            command=lambda: show_chart_window(window),
        )
        chart_button.pack(pady=(10, 0), ipady=6)

        save_button = tk.Button(
            window,
            text="Сохранить отчёт за день",
            width=28,
            command=handle_save_report,
        )
        save_button.pack(pady=(10, 0), ipady=6)

    return window


def show_report_window(parent):
    report_window = tk.Toplevel(parent)
    report_window.title("Отчётность по зарплате")
    report_window.geometry("420x320")
    report_window.resizable(False, False)
    report_window.configure(bg=BG_COLOR)

    title_label = tk.Label(
        report_window,
        text="Логин пользователя - зарплата",
        font=("Arial", 13, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    title_label.pack(pady=(18, 12))

    report_text = tk.Text(report_window, height=12, width=44, font=("Arial", 11))
    report_text.pack(padx=18, pady=(0, 18), fill=tk.BOTH, expand=True)
    report_text.insert("1.0", "\n".join(get_salary_report_lines()))
    report_text.config(state=tk.DISABLED)


def handle_save_report():
    report_path = save_daily_report()
    messagebox.showinfo("Отчёт сохранён", f"Файл сохранён: {report_path}")


def handle_logout(window):
    window.destroy()

    from views.auth import create_auth_window

    create_auth_window().mainloop()


def show_registration_window(parent):
    registration_window = tk.Toplevel(parent)
    registration_window.title("Регистрация пользователя")
    registration_window.geometry("380x300")
    registration_window.resizable(False, False)
    registration_window.configure(bg=BG_COLOR)

    title_label = tk.Label(
        registration_window,
        text="Новый пользователь",
        font=("Arial", 13, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    title_label.pack(pady=(18, 14))

    login_label = tk.Label(
        registration_window,
        text="Логин",
        bg=BG_COLOR,
        fg=TEXT_COLOR,
        anchor="w",
    )
    login_label.pack(fill="x", padx=32)

    login_entry = tk.Entry(registration_window, font=("Arial", 11))
    login_entry.pack(fill="x", padx=32, pady=(6, 12), ipady=4)
    login_entry.focus()

    password_label = tk.Label(
        registration_window,
        text="Пароль",
        bg=BG_COLOR,
        fg=TEXT_COLOR,
        anchor="w",
    )
    password_label.pack(fill="x", padx=32)

    password_entry = tk.Entry(registration_window, font=("Arial", 11), show="*")
    password_entry.pack(fill="x", padx=32, pady=(6, 12), ipady=4)

    status_label = tk.Label(
        registration_window,
        text="",
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    status_label.pack(fill="x", padx=32, pady=(0, 12))

    def handle_registration():
        success, message = add_user(login_entry.get(), password_entry.get())
        status_label.config(text=message, fg="#18794e" if success else "#b00020")

        if success:
            login_entry.delete(0, tk.END)
            password_entry.delete(0, tk.END)

    register_button = tk.Button(
        registration_window,
        text="Добавить",
        width=22,
        command=handle_registration,
    )
    register_button.pack(ipady=6)

    registration_window.bind("<Return>", lambda event: handle_registration())


def show_chart_window(parent):
    chart_window = tk.Toplevel(parent)
    chart_window.title("График зарплат")
    chart_window.geometry("560x380")
    chart_window.resizable(False, False)
    chart_window.configure(bg=BG_COLOR)

    title_label = tk.Label(
        chart_window,
        text="Аналитика зарплат по пользователям",
        font=("Arial", 13, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
    )
    title_label.pack(pady=(16, 10))

    canvas = tk.Canvas(chart_window, width=520, height=300, bg="white")
    canvas.pack(padx=20, pady=(0, 20))
    draw_salary_chart(canvas, get_chart_data())


def draw_salary_chart(canvas, chart_data):
    canvas.delete("all")

    if not chart_data:
        canvas.create_text(
            260,
            150,
            text="Нет данных для графика",
            fill="#555555",
            font=("Arial", 12),
        )
        return

    left = 48
    right = 500
    top = 28
    bottom = 250
    max_salary = max(salary for _, salary in chart_data)
    if max_salary <= 0:
        max_salary = 1
    column_area = right - left
    column_width = min(70, column_area / len(chart_data) * 0.55)
    step = column_area / len(chart_data)

    canvas.create_line(left, bottom, right, bottom, fill="#333333", width=2)
    canvas.create_line(left, top, left, bottom, fill="#333333", width=2)

    for index, (login, salary) in enumerate(chart_data):
        center_x = left + step * index + step / 2
        bar_height = (salary / max_salary) * (bottom - top)
        x1 = center_x - column_width / 2
        x2 = center_x + column_width / 2
        y1 = bottom - bar_height

        canvas.create_rectangle(x1, y1, x2, bottom, fill="#18794e", outline="")
        canvas.create_text(
            center_x,
            y1 - 10,
            text=f"{salary:.2f}",
            fill="#222222",
            font=("Arial", 10),
        )
        canvas.create_text(
            center_x,
            bottom + 18,
            text=login[:12],
            fill="#222222",
            font=("Arial", 10),
        )
