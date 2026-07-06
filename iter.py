
class CountdownTimer:

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current < 0:
            raise StopIteration
        
        value = self.current
        self.current -= 1
        return value
    
print("===Rocket Launch Countdown===")

for count in CountdownTimer(10):
    if count == 0:
        print("Rocket launched Successfully")
    else:
        print(f"T-{count} secounds... ")