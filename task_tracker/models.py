
class Task:
    def __init__(self, task_id: int, title: str) -> None:
        self.task_id = task_id
        self.title = title
        self.is_done = False

    def mark_done(self) -> None:
        self.is_done = True

    def display(self) -> str:
        if self.is_done:
            return f"[x] {self.task_id}  {self.title}"
        else:
            return f"[ ] {self.task_id}  {self.title}"


