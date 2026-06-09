import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import datetime

# ========== ТІЛДЕР ==========
LANG = {
    "kz": {
        "title": "ХҚО Операторлар Есебі",
        "tab_main": "Өтініш қосу",
        "tab_stats": "Статистика",
        "tab_history": "Тарих",
        "operator_label": "Оператор аты:",
        "service_label": "Қызмет түрі:",
        "add_btn": "Өтініш қосу",
        "clear_btn": "Тазалау",
        "save_btn": "Файлға сақтау",
        "export_btn": "Экспорт (TXT)",
        "today_stats": "Бүгінгі статистика",
        "top_operator": "Ең белсенді оператор",
        "top_service": "Ең көп сұралған қызмет",
        "total": "Барлығы",
        "applications": "өтініш",
        "no_data": "Деректер жоқ",
        "success_add": "Өтініш сәтті қосылды!",
        "success_save": "Файлға сақталды!",
        "error_empty": "Оператор аты мен қызмет түрін енгізіңіз!",
        "date_label": "Күні:",
        "history_title": "Күндер бойынша тарих",
        "lang_btn": "RU",
        "services": [
            "Жеке куәлік ресімдеу",
            "Төлқұжат ресімдеу",
            "Тұрғылықты жерді тіркеу",
            "Жер учаскесін ресімдеу",
            "Әлеуметтік жәрдемақы",
            "Салықтық анықтама",
            "Кәсіпкерлікті тіркеу",
            "Мүлікке құқықты тіркеу",
            "Зейнетақы мәселесі",
            "Басқа қызмет",
        ],
        "col_operator": "Оператор",
        "col_service": "Қызмет түрі",
        "col_count": "Саны",
        "col_date": "Күні",
        "col_time": "Уақыты",
        "reset_btn": "Күнді тазалау",
        "confirm_reset": "Бүгінгі деректерді тазалайсыз ба?",
    },
    "ru": {
        "title": "ЦОН Учёт Операторов",
        "tab_main": "Добавить заявку",
        "tab_stats": "Статистика",
        "tab_history": "История",
        "operator_label": "Имя оператора:",
        "service_label": "Тип услуги:",
        "add_btn": "Добавить заявку",
        "clear_btn": "Очистить",
        "save_btn": "Сохранить в файл",
        "export_btn": "Экспорт (TXT)",
        "today_stats": "Статистика за сегодня",
        "top_operator": "Самый активный оператор",
        "top_service": "Самая популярная услуга",
        "total": "Всего",
        "applications": "заявок",
        "no_data": "Нет данных",
        "success_add": "Заявка успешно добавлена!",
        "success_save": "Сохранено в файл!",
        "error_empty": "Введите имя оператора и тип услуги!",
        "date_label": "Дата:",
        "history_title": "История по дням",
        "lang_btn": "ҚЗ",
        "services": [
            "Оформление удостоверения",
            "Оформление паспорта",
            "Регистрация по месту жительства",
            "Оформление земельного участка",
            "Социальное пособие",
            "Налоговая справка",
            "Регистрация предпринимательства",
            "Регистрация права на имущество",
            "Пенсионный вопрос",
            "Другая услуга",
        ],
        "col_operator": "Оператор",
        "col_service": "Тип услуги",
        "col_count": "Количество",
        "col_date": "Дата",
        "col_time": "Время",
        "reset_btn": "Очистить день",
        "confirm_reset": "Вы хотите очистить данные за сегодня?",
    }
}

DATA_FILE = os.path.join(os.path.expanduser("~"), "hko_data.json")

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

class HKOApp:
    def __init__(self, root):
        self.root = root
        self.current_lang = "kz"
        self.data = load_data()
        self.today = str(datetime.date.today())

        self.root.geometry("750x580")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f4f8")

        self.build_ui()

    def t(self, key):
        return LANG[self.current_lang][key]

    def toggle_lang(self):
        self.current_lang = "ru" if self.current_lang == "kz" else "kz"
        self.rebuild_ui()

    def rebuild_ui(self):
        for w in self.root.winfo_children():
            w.destroy()
        self.build_ui()

    def build_ui(self):
        # Header
        header = tk.Frame(self.root, bg="#1a73e8", height=60)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(header, text=self.t("title"), font=("Arial", 16, "bold"),
                 bg="#1a73e8", fg="white").pack(side="left", padx=20, pady=15)

        lang_btn = tk.Button(header, text=self.t("lang_btn"), font=("Arial", 11, "bold"),
                             bg="white", fg="#1a73e8", relief="flat", cursor="hand2",
                             command=self.toggle_lang, padx=12, pady=4)
        lang_btn.pack(side="right", padx=15, pady=12)

        # Date label
        date_frame = tk.Frame(self.root, bg="#e8f0fe", pady=6)
        date_frame.pack(fill="x")
        tk.Label(date_frame, text=f"{self.t('date_label')} {self.today}",
                 font=("Arial", 10), bg="#e8f0fe", fg="#1a73e8").pack()

        # Notebook
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background="#f0f4f8", borderwidth=0)
        style.configure("TNotebook.Tab", font=("Arial", 10, "bold"), padding=[16, 8])
        style.map("TNotebook.Tab", background=[("selected", "#1a73e8")],
                  foreground=[("selected", "white")])

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=15, pady=10)

        self.tab_main = tk.Frame(self.notebook, bg="#f0f4f8")
        self.tab_stats = tk.Frame(self.notebook, bg="#f0f4f8")
        self.tab_history = tk.Frame(self.notebook, bg="#f0f4f8")

        self.notebook.add(self.tab_main, text=f"  {self.t('tab_main')}  ")
        self.notebook.add(self.tab_stats, text=f"  {self.t('tab_stats')}  ")
        self.notebook.add(self.tab_history, text=f"  {self.t('tab_history')}  ")

        self.build_main_tab()
        self.build_stats_tab()
        self.build_history_tab()

    def card(self, parent, title="", pady=8):
        frame = tk.Frame(parent, bg="white", relief="flat",
                         highlightbackground="#dde3ed", highlightthickness=1)
        frame.pack(fill="x", padx=10, pady=pady)
        if title:
            tk.Label(frame, text=title, font=("Arial", 11, "bold"),
                     bg="white", fg="#1a73e8").pack(anchor="w", padx=15, pady=(10, 4))
        return frame

    def build_main_tab(self):
        card = self.card(self.tab_main, pady=12)

        # Operator
        tk.Label(card, text=self.t("operator_label"), font=("Arial", 10),
                 bg="white", fg="#444").pack(anchor="w", padx=15, pady=(10, 2))
        self.operator_var = tk.StringVar()
        op_entry = tk.Entry(card, textvariable=self.operator_var, font=("Arial", 11),
                            relief="solid", bd=1, highlightthickness=0)
        op_entry.pack(fill="x", padx=15, pady=(0, 10), ipady=6)

        # Service
        tk.Label(card, text=self.t("service_label"), font=("Arial", 10),
                 bg="white", fg="#444").pack(anchor="w", padx=15, pady=(0, 2))
        self.service_var = tk.StringVar()
        service_combo = ttk.Combobox(card, textvariable=self.service_var,
                                     values=self.t("services"), font=("Arial", 11),
                                     state="readonly")
        service_combo.pack(fill="x", padx=15, pady=(0, 15), ipady=4)

        # Buttons
        btn_frame = tk.Frame(card, bg="white")
        btn_frame.pack(fill="x", padx=15, pady=(0, 15))

        tk.Button(btn_frame, text=self.t("add_btn"), font=("Arial", 11, "bold"),
                  bg="#1a73e8", fg="white", relief="flat", cursor="hand2",
                  command=self.add_application, padx=20, pady=8).pack(side="left", padx=(0, 8))

        tk.Button(btn_frame, text=self.t("clear_btn"), font=("Arial", 11),
                  bg="#f1f3f4", fg="#444", relief="flat", cursor="hand2",
                  command=self.clear_fields, padx=20, pady=8).pack(side="left", padx=(0, 8))

        tk.Button(btn_frame, text=self.t("export_btn"), font=("Arial", 11),
                  bg="#34a853", fg="white", relief="flat", cursor="hand2",
                  command=self.export_txt, padx=20, pady=8).pack(side="left")

        # Today log
        log_card = self.card(self.tab_main, pady=4)
        tk.Label(log_card, text=self.t("today_stats"), font=("Arial", 11, "bold"),
                 bg="white", fg="#1a73e8").pack(anchor="w", padx=15, pady=(10, 4))

        cols = (self.t("col_time"), self.t("col_operator"), self.t("col_service"))
        self.log_tree = ttk.Treeview(log_card, columns=cols, show="headings", height=7)
        for col in cols:
            self.log_tree.heading(col, text=col)
        self.log_tree.column(cols[0], width=80, anchor="center")
        self.log_tree.column(cols[1], width=160)
        self.log_tree.column(cols[2], width=260)
        self.log_tree.pack(fill="x", padx=15, pady=(0, 12))

        self.refresh_log()

    def build_stats_tab(self):
        # Summary cards
        top_frame = tk.Frame(self.tab_stats, bg="#f0f4f8")
        top_frame.pack(fill="x", padx=10, pady=10)

        today_data = self.data.get(self.today, [])
        total = len(today_data)

        op_counts = {}
        svc_counts = {}
        for entry in today_data:
            op_counts[entry["operator"]] = op_counts.get(entry["operator"], 0) + 1
            svc_counts[entry["service"]] = svc_counts.get(entry["service"], 0) + 1

        top_op = max(op_counts, key=op_counts.get) if op_counts else self.t("no_data")
        top_svc = max(svc_counts, key=svc_counts.get) if svc_counts else self.t("no_data")

        for title, value, color in [
            (self.t("total"), f"{total} {self.t('applications')}", "#1a73e8"),
            (self.t("top_operator"), top_op, "#34a853"),
            (self.t("top_service"), top_svc, "#ea4335"),
        ]:
            f = tk.Frame(top_frame, bg=color, width=200, height=80)
            f.pack(side="left", padx=6, pady=4, fill="both", expand=True)
            f.pack_propagate(False)
            tk.Label(f, text=title, font=("Arial", 9), bg=color, fg="white").pack(pady=(10, 2))
            tk.Label(f, text=value, font=("Arial", 11, "bold"), bg=color, fg="white",
                     wraplength=160).pack()

        # Operator table
        card = self.card(self.tab_stats, pady=6)
        tk.Label(card, text=self.t("col_operator") + " — " + self.t("col_count"),
                 font=("Arial", 11, "bold"), bg="white", fg="#1a73e8").pack(anchor="w", padx=15, pady=(10, 4))

        cols = (self.t("col_operator"), self.t("col_count"))
        tree = ttk.Treeview(card, columns=cols, show="headings", height=5)
        for col in cols:
            tree.heading(col, text=col)
        tree.column(cols[0], width=320)
        tree.column(cols[1], width=100, anchor="center")
        for op, cnt in sorted(op_counts.items(), key=lambda x: -x[1]):
            tree.insert("", "end", values=(op, cnt))
        tree.pack(fill="x", padx=15, pady=(0, 10))

        # Reset button
        tk.Button(card, text=self.t("reset_btn"), font=("Arial", 10),
                  bg="#ea4335", fg="white", relief="flat", cursor="hand2",
                  command=self.reset_today, padx=16, pady=6).pack(anchor="e", padx=15, pady=(0, 12))

    def build_history_tab(self):
        card = self.card(self.tab_history, pady=12)
        tk.Label(card, text=self.t("history_title"), font=("Arial", 11, "bold"),
                 bg="white", fg="#1a73e8").pack(anchor="w", padx=15, pady=(10, 4))

        cols = (self.t("col_date"), self.t("col_count"))
        tree = ttk.Treeview(card, columns=cols, show="headings", height=12)
        for col in cols:
            tree.heading(col, text=col)
        tree.column(cols[0], width=200, anchor="center")
        tree.column(cols[1], width=150, anchor="center")

        for date in sorted(self.data.keys(), reverse=True):
            count = len(self.data[date])
            tree.insert("", "end", values=(date, f"{count} {self.t('applications')}"))

        tree.pack(fill="x", padx=15, pady=(0, 15))

    def add_application(self):
        operator = self.operator_var.get().strip()
        service = self.service_var.get().strip()

        if not operator or not service:
            messagebox.showwarning("!", self.t("error_empty"))
            return

        now = datetime.datetime.now().strftime("%H:%M")
        entry = {"operator": operator, "service": service, "time": now}

        if self.today not in self.data:
            self.data[self.today] = []
        self.data[self.today].append(entry)
        save_data(self.data)

        self.clear_fields()
        self.refresh_log()
        messagebox.showinfo("✓", self.t("success_add"))

    def clear_fields(self):
        self.operator_var.set("")
        self.service_var.set("")

    def refresh_log(self):
        for row in self.log_tree.get_children():
            self.log_tree.delete(row)
        today_data = self.data.get(self.today, [])
        for entry in reversed(today_data[-20:]):
            self.log_tree.insert("", "end", values=(
                entry.get("time", ""), entry["operator"], entry["service"]
            ))

    def reset_today(self):
        if messagebox.askyesno("?", self.t("confirm_reset")):
            self.data[self.today] = []
            save_data(self.data)
            self.rebuild_ui()

    def export_txt(self):
        today_data = self.data.get(self.today, [])
        if not today_data:
            messagebox.showwarning("!", self.t("no_data"))
            return

        filename = os.path.join(os.path.expanduser("~"), f"hko_esep_{self.today}.txt")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"{'='*40}\n")
            f.write(f"  {self.t('title')}\n")
            f.write(f"  {self.t('date_label')} {self.today}\n")
            f.write(f"{'='*40}\n\n")

            op_counts = {}
            svc_counts = {}
            for entry in today_data:
                op_counts[entry["operator"]] = op_counts.get(entry["operator"], 0) + 1
                svc_counts[entry["service"]] = svc_counts.get(entry["service"], 0) + 1

            f.write(f"{self.t('col_operator')}:\n")
            for op, cnt in sorted(op_counts.items(), key=lambda x: -x[1]):
                f.write(f"  {op}: {cnt} {self.t('applications')}\n")

            f.write(f"\n{self.t('col_service')}:\n")
            for svc, cnt in sorted(svc_counts.items(), key=lambda x: -x[1]):
                f.write(f"  {svc}: {cnt} {self.t('applications')}\n")

            f.write(f"\n{self.t('total')}: {len(today_data)} {self.t('applications')}\n")

        messagebox.showinfo("✓", f"{self.t('success_save')}\n{filename}")

if __name__ == "__main__":
    root = tk.Tk()
    app = HKOApp(root)
    root.mainloop()
