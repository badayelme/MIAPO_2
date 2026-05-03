import json

class WorkoutTracker:
    def __init__(self):
        self.workouts = []
        self.filename = "workouts.json"

    def add_workout(self):
        pass

    def remove_workout(self):
        print("\n--- Удаление записи (save-load branch) ---")

    def view_workouts(self):
        pass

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
    pass

if __name__ == "__main__":
    main()