import time as t
from critical_section import CriticalSection as CS

class Process:
    def __init__(self, name, processid, time, status):
        self.name = name
        self.processid = processid
        self.time = time
        self.status = status
    
    def semaphore_wait(self):
        return CS.wait(self.status)
    
    def semaphore_signal(self):
        return CS.signal(self.status)
    
    def run(self):
        while self.time > 0:
            print(f"Process {self.name} is running. Time left: {self.time}")
            t.sleep(1)  # Simulate the process running for a second
            self.time -= 1
        print(f"Process {self.name} has finished execution.")
    
if __name__ == "__main__":
    process1 = Process("Process1", 1, 5, 1)
    process2 = Process("Process2", 2, 3, 1)
    
    process1.run()
    process2.run()