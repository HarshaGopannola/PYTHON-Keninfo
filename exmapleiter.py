class StudentBatch:
  
  

    def __init__(self, students, batch_size=3):
        self.students = students
        self.batch_size = batch_size
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.students):
            raise StopIteration

        batch = self.students[self.index:self.index + self.batch_size]
        self.index += self.batch_size
        return batch


students = [
    "Anjali",
    "Bavita",
    "Animesh",
    "Sindhuja",
    "Venkatesh",
    "Sanjana",
    "Vishnu"
]

print("\n=== Interview Panel Batches ===")

batch_num = 1

for batch in StudentBatch(students, batch_size=3):
    print(f"Panel {batch_num}: {batch}")
    batch_num += 1