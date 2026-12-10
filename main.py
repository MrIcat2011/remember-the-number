import tkinter as tk
import random

class RememberNumberApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Запомни число")
        self.root.geometry("600x450")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")

        # Параметры игры
        self.score = 0
        self.length = 3
        self.correct_number = ""
        self.entry_widgets = []
        self.after_id = None

        # Контейнер для смены экранов
        self.container = tk.Frame(root, bg="#f0f0f0")
        self.container.pack(fill="both", expand=True)

        self.show_rules_screen()

    # ---------- Экран с правилами ----------
    def show_rules_screen(self):
        self.clear_container()

        title = tk.Label(
            self.container,
            text="Добро пожаловать в игру «Запомни число»!",
            font=("Arial", 18, "bold"),
            bg="#f0f0f0",
            fg="#333333"
        )
        title.pack(pady=(40, 20))

        rules_text = (
            "Правила игры:\n\n"
            "1. Вам будет показано число из трёх цифр.\n"
            "2. У вас есть 3 секунды, чтобы его запомнить.\n"
            "3. После того как число исчезнет, введите каждую цифру\n"
            "    в отдельное поле.\n"
            "4. Если цифра угадана — поле станет зелёным,\n"
            "    если нет — красным.\n"
            "5. За каждое полностью угаданное число начисляется балл.\n"
            "6. С каждым правильным ответом длина числа увеличивается.\n"
        )

        rules_label = tk.Label(
            self.container,
            text=rules_text,
            font=("Arial", 12),
            bg="#f0f0f0",
            fg="#444444",
            justify="left"
        )
        rules_label.pack(pady=10)

        start_btn = tk.Button(
            self.container,
            text="Начать игру",
            font=("Arial", 14, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=30,
            pady=10,
            relief="flat",
            cursor="hand2",
            command=self.start_game
        )
        start_btn.pack(pady=30)

    # ---------- Игровой экран ----------
    def start_game(self):
        self.score = 0
        self.length = 3
        self.show_game_screen()

    def show_game_screen(self):
        self.clear_container()

        # Верхняя панель со счётом
        top_frame = tk.Frame(self.container, bg="#f0f0f0")
        top_frame.pack(fill="x", pady=10)

        self.score_label = tk.Label(
            top_frame,
            text=f"Счёт: {self.score}",
            font=("Arial", 14, "bold"),
            bg="#f0f0f0",
            fg="#333333"
        )
        self.score_label.pack(side="left", padx=20)

        self.length_label = tk.Label(
            top_frame,
            text=f"Длина числа: {self.length}",
            font=("Arial", 14),
            bg="#f0f0f0",
            fg="#333333"
        )
        self.length_label.pack(side="right", padx=20)

        # Инструкция
        self.instruction = tk.Label(
            self.container,
            text="Запомните число!",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0",
            fg="#333333"
        )
        self.instruction.pack(pady=(20, 10))

        # Контейнер для цифр
        self.digits_frame = tk.Frame(self.container, bg="#f0f0f0")
        self.digits_frame.pack(pady=20)

        self.show_number()

    def show_number(self):
        """Генерирует число и показывает его на 3 секунды."""
        # Удаляем старые поля ввода
        for widget in self.digits_frame.winfo_children():
            widget.destroy()
        self.entry_widgets = []

        # Генерируем число
        if self.length == 1:
            self.correct_number = str(random.randint(1, 9))
        else:
            start = 10 ** (self.length - 1)
            end = 10 ** self.length - 1
            self.correct_number = str(random.randint(start, end))

        # Отображаем цифры как метки (для запоминания)
        self.number_labels = []
        for digit in self.correct_number:
            lbl = tk.Label(
                self.digits_frame,
                text=digit,
                font=("Arial", 32, "bold"),
                width=2,
                bg="white",
                fg="#333333",
                relief="solid",
                bd=2
            )
            lbl.pack(side="left", padx=8)
            self.number_labels.append(lbl)

        self.instruction.config(text="Запомните число!")

        # Через 3 секунды скрываем число и показываем поля ввода
        self.after_id = self.root.after(3000, self.hide_number)

    def hide_number(self):
        """Скрывает число и создаёт поля для ввода."""
        for lbl in self.number_labels:
            lbl.destroy()
        self.number_labels = []

        self.instruction.config(text="Введите число по памяти:")

        # Создаём поля ввода по количеству цифр
        for i in range(self.length):
            entry = tk.Entry(
                self.digits_frame,
                font=("Arial", 32, "bold"),
                width=2,
                justify="center",
                relief="solid",
                bd=2
            )
            entry.pack(side="left", padx=8)
            self.entry_widgets.append(entry)

        # Фокус на первое поле
        if self.entry_widgets:
            self.entry_widgets[0].focus_set()

        # Кнопка проверки
        check_btn = tk.Button(
            self.container,
            text="Проверить",
            font=("Arial", 14, "bold"),
            bg="#2196F3",
            fg="white",
            padx=30,
            pady=10,
            relief="flat",
            cursor="hand2",
            command=self.check_answer
        )
        check_btn.pack(pady=20)
        self.check_btn = check_btn

    def check_answer(self):
        """Проверяет введённые цифры и подсвечивает поля."""
        user_answer = ""
        for entry in self.entry_widgets:
            user_answer += entry.get().strip()

        # Проверяем каждую цифру и подсвечиваем
        all_correct = True
        for i, entry in enumerate(self.entry_widgets):
            user_digit = entry.get().strip()
            correct_digit = self.correct_number[i]

            if user_digit == correct_digit:
                entry.config(bg="#90EE90")  # зелёный
            else:
                entry.config(bg="#FF7F7F")  # красный
                all_correct = False

        self.check_btn.config(state="disabled")

        if all_correct and len(user_answer) == len(self.correct_number):
            self.score += 1
            self.length += 1
            self.score_label.config(text=f"Счёт: {self.score}")
            self.instruction.config(text="Верно! Следующее число будет длиннее...")
            self.root.after(1500, self.next_round)
        else:
            self.instruction.config(
                text=f"Ошибка! Правильное число: {self.correct_number}"
            )
            self.root.after(2000, self.game_over)

    def next_round(self):
        self.length_label.config(text=f"Длина числа: {self.length}")
        # Удаляем кнопку проверки
        if hasattr(self, "check_btn"):
            self.check_btn.destroy()
        self.show_number()

    def game_over(self):
        self.clear_container()

        game_over_label = tk.Label(
            self.container,
            text="Игра окончена!",
            font=("Arial", 24, "bold"),
            bg="#f0f0f0",
            fg="#333333"
        )
        game_over_label.pack(pady=(60, 20))

        score_label = tk.Label(
            self.container,
            text=f"Ваш итоговый счёт: {self.score}",
            font=("Arial", 18),
            bg="#f0f0f0",
            fg="#444444"
        )
        score_label.pack(pady=10)

        again_btn = tk.Button(
            self.container,
            text="Сыграть ещё раз",
            font=("Arial", 14, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=30,
            pady=10,
            relief="flat",
            cursor="hand2",
            command=self.start_game
        )
        again_btn.pack(pady=30)

    def clear_container(self):
        """Очищает контейнер от всех виджетов."""
        if self.after_id:
            try:
                self.root.after_cancel(self.after_id)
            except Exception:
                pass
            self.after_id = None
        for widget in self.container.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = RememberNumberApp(root)
    root.mainloop()
