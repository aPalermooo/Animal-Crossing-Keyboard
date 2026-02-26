# Listens to key presses and calls noise.py (depending on mode set)
import threading
from pynput import keyboard
from noises import play_alpha, play_beb

# Prevents capturing inputs for too long (creating delay)
def play_async(func, *args):
    threading.Thread(target=func, args=args, daemon=True).start()

# Bebenese
class Listener:
    def __init__(self):
        pass

    def _on_press(self, key):
        play_async(play_beb)

    def listen(self, func = _on_press):
        with keyboard.Listener(on_press=func) as self.listener:
            self.listener.join()

    def terminate(self):
        self.listener.stop()

# Animalese
class AlphaListener(Listener):
    def __init__(self):
        super().__init__()

    def _on_press(self, key):
        try:
            play_async(play_alpha, key.char.lower())
        except AttributeError:
            super()._on_press(key)

    def listen(self):
        super().listen(func=self._on_press)

# debugger
if __name__ == "__main__":
    alpha_listener = Listener()
    alpha_listener.listen()