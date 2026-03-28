import uuid

class Task:
    def __init__(self, command):
        self.id = str(uuid.uuid4())
        self.command = command
        self.status = "PENDING"

    def __repr__(self):
        return f"Task(id={self.id}, command={self.command}, status={self.status})"