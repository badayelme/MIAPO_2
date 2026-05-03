import json

class WorkoutTracker:
    def __init__(self):
        self.workouts = []
        self.filename = "workouts.json"

    def add_workout(self):
        print("\n--- Добавить тренировку ---")

    def remove_workout(self):
        print("\n--- Удалить тренировку ---")

    def view_workouts(self):
        print("\n--- Список тренировок ---")
        if not self.workouts:
            print("Тренировок пока нет.")
            return
        total = 0
        for i, w in enumerate(self.workouts, 1):
            print(f"{i}. 🏋️ {w['name']} | ⏱ {w['duration']} мин | 📅 {w['date']}")
            total += int(w['duration'])
        print(f"\n📊 Всего тренировок: {len(self.workouts)}")
        print(f"⏳ Суммарное время: {total} мин")

    def save_load(self):
        print("\n--- Сохранение/Загрузка ---")
        print("1. Сохранить в файл")
        print("2. Загрузить из файла")
        choice = input("Выбор: ")
        if choice == "1":
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump(self.workouts, f, ensure_ascii=False, indent=2)
            print("💾 Сохранено!")
        elif choice == "2":
            try:
                with open(self.filename, "r", encoding="utf-8") as f:
                    self.workouts = json.load(f)
                print(f"📂 Загружено {len(self.workouts)} тренировок.")
            except FileNotFoundError:
                print("❌ Файл не найден.")

def main():
    tracker = WorkoutTracker()

if __name__ == "__main__":
    main()