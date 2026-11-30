from threading import Thread, current_thread
from time import sleep

class ATM(Thread):
    def run(self):
        print(current_thread().name, "has entered the atm")
        sleep(1)
        print(current_thread().name, "has inserted the card")
        sleep(1)
        print(current_thread().name, "has entered the pin")
        sleep(1)
        print(current_thread().name, "has withdrawn the cash")
        sleep(1)
        print(current_thread().name, "has left the atm")
p1 = ATM(name="person1")
p2 = ATM(name="person2")
p3 = ATM(name="person3")
p1.start()
p2.start()
p3.start()

