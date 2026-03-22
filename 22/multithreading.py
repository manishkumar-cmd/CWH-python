import threading
import time
def worker(num):
    print(f"Thread {num}: Starting")
    time.sleep(2)
    print(f"Thread {num}: Finishing")

Threads=[]
for i in range(3):
    t=threading.Thread(target=worker,args=(i,))
    t.start()
    Threads.append(t)
for t in Threads:
    t.join()
print("All threads finished")