import time
from threading import thead, Lock
import sys

lock = Lock()

def animete_text(text, delay=0.1):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)

def sing_song():
    lyrics = [
        ("Do you think I have forgotten?", 0.1),
        ("Do you think I have forgotten?", 0.1),
        ("Do you think I have forgotten", 0.1),
        ("about you?", 0.2),
        ("There was something bout you that now I cant remember, 0.08"),
        ("Its the same damn thing that made my heart surrender", 0.1),
        ("And I mis you on a train, I mis you in the morning", 0.1),
        ("I never know what to think about", 0.1),
        ("I think about youuuuuuuuuuuuuuuuuuuuuuuuuuuuu", 0.1)
    ]
    delay = [0.3, 5.0, 10.0, 15.0, 20.3, 25.0, 27.0, 30.2, 33.3]

    threads = []
    for i in range (len(lyric)):
        lyric, speed = lyrics[i]
        t = thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()

    for thread in thread:
        thread.join()

   if _name_ == "_main_":
    sing_song()