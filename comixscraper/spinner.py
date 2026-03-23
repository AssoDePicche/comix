import sys
import time
import threading

class SpinnerThread(threading.Thread):
    def __init__(self):
        super().__init__(target=self._spin)
        self._stopevent = threading.Event()

    def stop(self):
        self._stopevent.set()

    def _spin(self):
        spinner_chars = "|/-\\"
        while not self._stopevent.isSet():
            for char in spinner_chars:
                sys.stdout.write(char)
                sys.stdout.flush()
                time.sleep(0.1)
                sys.stdout.write('\b') 
        sys.stdout.write('\b') 
