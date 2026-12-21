
import pyautogui
import threading
import time


class ClickEngine:

    def __init__(self, interval, idle_threshold):

        self.interval = interval
        self.idle_threshold = idle_threshold

        self.stop_event = threading.Event()
        self.pause_event = threading.Event()

        self.click_thread = None
        self.state = "STOPPED"

    def start(self):

        if self.click_thread and self.click_thread.is_alive():
            print("Engine is already running!")
            return

        self.stop_event.clear()
        self.pause_event.clear()

        self.state = "RUNNING"

        self.click_thread = threading.Thread(
            target=self._click_loop,
            daemon=True
        )

        self.click_thread.start()
        print("Clicking engine started!")
        self.show_status()

    def _click_loop(self):

        last_position = pyautogui.position()
        last_activity = time.monotonic()
        next_click = None

        while not self.stop_event.is_set():

            if self.pause_event.is_set():
                last_position = pyautogui.position()
                last_activity = time.monotonic()
                next_click = None
                self.stop_event.wait(0.2)
                continue

            current_position = pyautogui.position()
            current_time = time.monotonic()

            # Detect mouse movement
            if current_position != last_position:

                last_position = current_position
                last_activity = current_time
                next_click = None

                print("Mouse movement detected. Resetting idle timer.")

            # Check idle duration
            idle_time = current_time - last_activity

            if idle_time >= self.idle_threshold:

                if next_click is None or current_time >= next_click:

                    pyautogui.click()
                    print("Mouse clicked!")

                    next_click = current_time + self.interval

            self.stop_event.wait(0.2)

        print("Clicking engine stopped.")

    def pause(self):

        if self.state != "RUNNING":
            print("Cannot pause. Engine is not running.")
            return

        self.pause_event.set()
        self.state = "PAUSED"
        print("Clicking paused.")

        self.show_status()

    def resume(self):

        if self.state != "PAUSED":
            print("Cannot resume engine is not paused.")
            return

        self.pause_event.clear()
        self.state = "RUNNIG"

        print("Clicking resumed.")
        self.show_status()

    def stop(self):

        if self.state == "STOPPED":
            print("Clinking Engine is already stopped.")
            return

        self.stop_event.set()
        self.pause_event.clear()

        if self.click_thread:
            self.click_thread.join()

        self.state = "STOPPED"

        print("Clicking engine stopped successfully.")
        self.show_status()

    def show_status(self):
        print(f"Current Application State : {self.state} ")