from threading import Thread

import pystray
from PIL import Image

from key import AlphaListener, Listener
from share import resource_path


class TrayApplication:

    # TRAY RIGHT CLICK MENU
    def __option_select(self, icon, query):
        match str(query):
            case "Switch Mode":
                if self.__mode == "a":
                    print("switch a->b")
                    self.__terminate_a()

                    self.__start_b()
                    self.__mode = "b"

                else:
                    print("switch b->a")
                    self.__terminate_b()

                    self.__start_a()
                    self.__mode = "a"

            case "Resume":
                if self.__mode == "a":
                    self.__start_a()
                else:
                    self.__start_b()
                self.__icon.menu = self.__running_menu

            case "Pause":
                if self.__mode == "a":
                    self.__terminate_a()
                else:
                    self.__terminate_b()
                self.__icon.menu = self.__paused_menu


            case "Exit":
                self.__icon.stop()


    # OPEN THREAD
    def __start_a(self):
        self.__thread = Thread(target=self.__a_listener.listen, daemon=True)
        self.__thread.start()

    def __start_b(self):
        self.__thread = Thread(target=self.__b_listener.listen, daemon=True)
        self.__thread.start()

    # KILL THREAD
    def __terminate_a(self):
        self.__a_listener.terminate()
        self.__thread.join()

    def __terminate_b(self):
        self.__b_listener.terminate()
        self.__thread.join()


    def __init__(self):
        # generate assets
        icon = Image.open(resource_path("res/img/icon.png"))
        self.__running_menu = pystray.Menu(
            pystray.MenuItem("Switch Mode", self.__option_select),
            pystray.MenuItem("Pause", self.__option_select),
            pystray.MenuItem("Exit", self.__option_select)
        )

        self.__paused_menu = pystray.Menu(
            pystray.MenuItem("Switch Mode", self.__option_select),
            pystray.MenuItem("Resume", self.__option_select),
            pystray.MenuItem("Exit", self.__option_select)
        )

        self.__icon = pystray.Icon("Animalese", icon, "Animalese",menu=self.__running_menu)

        # Start listening thread
        self.__mode = "a"
        self.__a_listener = AlphaListener()
        self.__b_listener = Listener()
        self.__start_a()

    def start(self):
        self.__icon.run()

    def stop(self):
        #find open thread and close
        if self.__mode == "a":
            self.__a_listener.terminate()
        else:
            self.__b_listener.terminate()
        self.__thread.join()

        self.__icon.stop()



if __name__ == '__main__':
    TrayApplication().start()