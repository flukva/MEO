import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os

class TaskGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("600x500")

        # Загрузка данных
        self.tasks = self.load_tasks()
        self.history = self.load_history()


        # Переменные для фильтрации
        self.filter_var = tk.StringVar(value="все")

        self.setup_ui()
        self.update_history_display()

    def load_tasks(self):
        """Загрузка задач из JSON или создание по умолчанию"""
        if os.path.exists('tasks.json'):
            with open('tasks.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            default_tasks = [
                {"task": "Прочитать статью", "category": "учёба"},
                {"task": "Сделать зарядку", "category": "спорт"},
                {"task": "Проверить почту", "category": "работа"},
                {"task": "Помедитировать 10 минут", "category": "саморазвитие"},
                {"task": "Позвонить другу", "category": "общение"},
                {"task": "Решить математическую задачу", "category": "учёба"},
                {"task": "Пройти 10 000 шагов", "category": "спорт"},
                {"task": "Подготовить отчёт", "category": "работа"}
            ]
            self.save_tasks(default_tasks)
            return default_tasks

    def save_tasks(self, tasks):
        """Сохранение задач в JSON"""
        with open('tasks.json', 'w', encoding='utf-8') as f:
            json.dump(tasks, f, ensure_ascii=False, indent=2)

    def load_history(self):
        """Загрузка истории из JSON"""
        if os.path.exists('history.json'):
            with open('history.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

    def save_history(self):
        """Сохранение истории в JSON"""
        with open('history.json', 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    def setup_ui(self):
        """Настройка интерфейса"""
        # Верхняя панель — генерация и добавление задач
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10, padx=10, fill='x')

        tk.Button(top_frame, text="Сгенерировать задачу",
                 command=self.generate_task, bg='lightblue').pack(side='left')

        # Поле для новой задачи
        tk.Label(top_frame, text="Новая задача:").pack(side='left', padx=(20, 5))
        self.new_task_entry = tk.Entry(top_frame, width=20)
        self.new_task_entry.pack(side='left', padx=5)

        # Выбор категории для новой задачи
        tk.Label(top_frame, text="Категория:").pack(side='left', padx=(10, 5))
        self.category_var = tk.StringVar(value="учёба")
        category_combo = ttk.Combobox(top_frame, textvariable=self.category_var,
                                    values=["все", "учёба", "спорт", "работа", "саморазвитие", "общение"],
                            width=12)
        category_combo.pack(side='left', padx=5)

        tk.Button(top_frame, text="Добавить задачу",
                 command=self.add_task, bg='lightgreen').pack(side='left', padx=(10, 0))

        # Панель фильтрации
        filter_frame = tk.Frame(self.root)
        filter_frame.pack(pady=5, padx=10, fill='x')
        tk.Label(filter_frame, text="Фильтр по категории:").pack(side='left')
        filter_combo = ttk.Combobox(filter_frame, textvariable=self.filter_var,
                            values=["все", "учёба", "спорт", "работа", "саморазвитие", "общение"],
            width=15)
        filter_combo.pack(side='left', padx=10)
        tk.Button(filter_frame, text="Применить фильтр",
                 command=self.apply_filter).pack(side='left')

        # Отображение текущей задачи
        self.current_task_label = tk.Label(self.root,
            text="Нажмите кнопку для генерации задачи",
            font=('Arial', 12), wraplength=550, justify='center')
        self.current_task_label.pack(pady=20)

        # История задач
        tk.Label(self.root, text="История задач:",
            font=('Arial', 10, 'bold')).pack(anchor='w', padx=10)
        self.history_listbox = tk.Listbox(self.root, height=12, width=70)
        self.history_listbox.pack(padx=10, pady=5, fill='both', expand=True)

    def generate_task(self):
        """Генерация случайной задачи с учётом фильтра"""
        selected_category = self.category_var.get()

        # Фильтруем задачи по выбранной категории
        if selected_category == "все":
            available_tasks = self.tasks
        else:
            available_tasks = [task for task in self.tasks if task["category"] == selected_category]

        if not available_tasks:
            messagebox.showwarning("Предупреждение",
                f"Нет задач для категории '{selected_category}'!")
            return

        selected_task = random.choice(available_tasks)
        task_text = selected_task["task"]
        task_category = selected_task["category"]

        # Добавляем в историю
        self.history.append({"task": task_text, "category": task_category})
        self.save_history()

        # Обновляем отображение
        self.current_task_label.config(
            text=f"Задача: {task_text} (Категория: {task_category})")
        self.update_history_display()

    def add_task(self):
        """Добавление новой задачи с валидацией"""
        task_text = self.new_task_entry.get().strip()
        category = self.category_var.get()

        if not task_text:
            messagebox.showerror("Ошибка", "Задача не может быть пустой!")
            return
        if not category:
            messagebox.showerror("Ошибка", "Выберите категорию!")
            return

        new_task = {"task": task_text, "category": category}
        self.tasks.append(new_task)
        self.save_tasks(self.tasks)

        # Очищаем поля ввода
        self.new_task_entry.delete(0, tk.END)
        messagebox.showinfo("Успех", "Задача успешно добавлена!")

    def apply_filter(self):
        """Применение фильтра к истории задач"""
        self.update_history_display()

    def update_history_display(self):
        """Обновление отображения истории с учётом фильтра"""
        self.history_listbox.delete(0, tk.END)

        selected_category = self.filter_var.get()

        for item in self.history:
            if selected_category == "все" or item["category"] == selected_category:
                self.history_listbox.insert(tk.END,
                    f"{item['task']} ({item['category']})")

# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskGeneratorApp(root)
    root.mainloop()