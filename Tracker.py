class WorkoutTracker:
    def __init__(self):
        self.workouts = []

    def add_workout(self):
        print("\n--- Добавить тренировку ---")

    def remove_workout(self):
        print("\n--- Удалить тренировку ---")
        if not self.workouts:
            print("❌ Список тренировок пуст.")
            return
        for i, w in enumerate(self.workouts, 1):
            print(f"{i}. {w['name']} | {w['date']}")
        try:
            num = int(input("Введите номер для удаления: ")) - 1
            removed = self.workouts.pop(num)
            print(f"🗑️ Тренировка '{removed['name']}' удалена.")
        except (ValueError, IndexError):
            print("❌ Неверный номер.")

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
        pass

def main():
    tracker = WorkoutTracker()

if __name__ == "__main__":
    main()