import os
import random
from playsound import playsound
from share import resource_path


# Locate resources for sounds
#       waiter, waiter, more hard coded values bitte

library_path = resource_path("res/audio/")
sound_library = os.listdir(library_path)

# bebebese
beb_ref = ["003.wav", "008.wav", "014.wav"]

# animalese
alpha_ref = {
    "0" : "059.wav",
    "1" : "060.wav",
    "2" : "061.wav",
    "3" : "062.wav",
    "4" : "063.wav",
    "5" : "064.wav",
    "6" : "065.wav",
    "7" : "066.wav",
    "8" : "067.wav",
    "9" : "069.wav",

    "a" : "069.wav",
    "b" : "070.wav",
    "c" : "071.wav",
    "d" : "072.wav",
    "e" : "073.wav",
    "f" : "074.wav",
    "g" : "075.wav",
    "h" : "076.wav",
    "i" : "077.wav",
    "j" : "078.wav",
    "k" : "079.wav",
    "l" : "080.wav",
    "m" : "081.wav",
    "n" : "082.wav",
    "o" : "083.wav",
    "p" : "084.wav",
    "q" : "085.wav",
    "r" : "086.wav",
    "s" : "087.wav",
    "t" : "088.wav",
    "u" : "089.wav",
    "v" : "090.wav",
    "w" : "091.wav",
    "x" : "092.wav",
    "y" : "093.wav",
    "z" : "094.wav",
}




def play_alpha(char : str) -> None:
    if char in alpha_ref:                                       # check if valid character
        sound = os.path.join(library_path, alpha_ref[char])
    else:                                                       # default to bebebese
        play_beb()
        return
    playsound(sound)

def play_beb() -> None:
    sound = os.path.join(library_path, random.choice(beb_ref))
    playsound(sound)

def play_rand() -> None:
    sound = os.path.join(library_path, random.choice(sound_library))
    playsound(sound)


def main():
    # play_rand("a")
    # play_beb()
    play_alpha("c")

if __name__ == "__main__":
    main()