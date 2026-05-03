import json

class WorkoutTracker:
    def __init__(self):
        self.workouts = []
        self.filename = "workouts.json"

    def add_workout(self):
        print("\n--- Добавить тренировку ---")
        name = input("Название: ")
        duration = input("Длительность (мин): ")
        date = input("Дата (дд.мм.гггг): ")
        self.workouts.append({"name": name, "duration": duration, "date": date})
        print(f"✅ Тренировка '{name}' добавлена!")

    def remove_workout(self):
        print("\n--- Удалить тренировку ---")
        if not self.workouts:
            print("❌ Список пуст.")
            return
        for i, w in enumerate(self.workouts, 1):
            print(f"{i}. {w['name']} | {w['date']}")
        try:
            num = int(input("Номер для удаления: ")) - 1
            removed = self.workouts.pop(num)
            print(f"🗑️ '{removed['name']}' удалена.")
        except (ValueError, IndexError):
            print("❌ Неверный номер.")

    def view_workouts(self):
        print("\n--- Список тренировок ---")
        if not self.workouts:
            print("Тренировок нет.")
            return
        total = 0
        for i, w in enumerate(self.workouts, 1):
            print(f"{i}. 🏋️ {w['name']} | ⏱ {w['duration']} мин | 📅 {w['date']}")
            total += int(w['duration'])
        print(f"\n📊 Всего: {len(self.workouts)} | ⏳ Итого: {total} мин")

    def save_load(self):
        print("\n--- Сохранение/Загрузка ---")
        print("1. Сохранить  2. Загрузить")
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
    while True:
        print("\n" + "="*40)
        print("   🏋️  ТРЕКЕР ТРЕНИРОВОК")
        print("="*40)
        print("1. ➕ Добавить тренировку")
        print("2. 🗑️  Удалить тренировку")
        print("3. 📋 Просмотр тренировок")
        print("4. 💾 Сохранить/Загрузить")
        print("5. 🚪 Выход")
        choice = input("\nВаш выбор (1-5): ")
        if choice == "1":
            tracker.add_workout()
        elif choice == "2":
            tracker.remove_workout()
        elif choice == "3":
            tracker.view_workouts()
        elif choice == "4":
            tracker.save_load()
        elif choice == "5":
            print("👋 До встречи!")
            break
        else:
            print("❌ Неверный выбор.")

if __name__ == "__main__":
    main()