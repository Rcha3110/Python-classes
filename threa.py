# from threading import Thread, current_thread, Lock
# from time import sleep


# lock = Lock()

# class ATM(Thread):
#     def run(self):
#         lock.acquire()
#         print(current_thread().name, "has entered the atm")
#         sleep(1)
#         print(current_thread().name, "has inserted the card")
#         sleep(1)
#         print(current_thread().name, "has entered the pin")
#         sleep(1)
#         print(current_thread().name, "has withdrawn the cash")
#         sleep(1)
#         print(current_thread().name, "has left the atm")
#         lock.release()
# p1 = ATM(name="person1")
# p2 = ATM(name="person2")
# p3 = ATM(name="person3")
# pm = ATM(name="Prime Minister")
# cm = ATM(name="Chief Minister")
# pm.start()
# pm.join()
# cm.start()
# cm.join()
# p1.start()
# p2.start()
# p3.start()

import threading
import time

def even():
    for i in range(2,20,2):
        print(i)
        time.sleep(0.7)
def odd():
    for i in range(1,21,2):
        print(i)
        time.sleep(0.7)

t1 = threading.Thread(target=even)
t2 = threading.Thread(target=odd)
t1.start()
t2.start()
