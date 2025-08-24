class bird:
    def __init__(self):
        print("bird is ready")
    def whoisthis(self):
        print("I am a bird")
    def swim(self):
        print("Can swim faster")

class penguin(bird):
    def __init__(self):
        super().__init__()
        print("penguin is ready")
    def whoisthis(self):
        print("Penguin")
    def run(self):
        print("Can run faster")
    
peggy = penguin()
peggy.whoisthis()
peggy.swim()
peggy.run()
