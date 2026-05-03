class WorkoutTracker:
    def __init__(self):
        self.workouts = []

    def add_workout(self):
        print("\n--- Добавить тренировку ---")
        name = input("Название (бег, качалка и т.д.): ")
        duration = input("Длительность (мин): ")
        date = input("Дата (дд.мм.гггг): ")
        workout = {
            "name": name,
            "duration": duration,
            "date": date
        }
        self.workouts.append(workout)
        print(f"✅ Тренировка '{name}' добавлена!")

    def remove_workout(self):
        pass

    def view_workouts(self):
        print("\n--- Список тренировок (main) ---")

    def save_load(self):
        pass

def main():
    tracker = WorkoutTracker()

if __name__ == "__main__":
    main()