
import sys

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QThread, Signal

# AVEN modules
from voice.speech import listen
from core.ai_brain import ask_aven
from core.commands import execute_command
from voice.voice import speak
from ui.main_window import AvenWindow


# ==========================================
# AVEN WORKER
# ==========================================

class AvenWorker(QThread):

    status_changed = Signal(str)

    def __init__(self):
        super().__init__()
        self.running = True

    def run(self):

        self.status_changed.emit("SYSTEM ONLINE")

        speak(
            "Hello Boss. Main AVEN hoon. "
            "Aap batao, kya karna hai?"
        )

        while self.running:

            self.status_changed.emit("LISTENING")

            command = listen()

            if not self.running:
                break

            if not command:
                continue

            print("\nYou:", command)

            command_lower = command.lower().strip()

            # EXIT
            if command_lower in [
                "exit",
                "quit",
                "stop",
                "shutdown aven",
                "bye aven",
                "band ho jao"
            ]:

                self.status_changed.emit("SPEAKING")

                speak(
                    "Okay Boss. Main ab band ho raha hoon."
                )

                self.running = False
                break

            # PROCESSING
            self.status_changed.emit("PROCESSING")

            print("Processing...")

            # COMMANDS
            try:
                result = execute_command(command)

            except Exception as error:
                print("Command Error:", error)
                result = None

            if result:

                print("AVEN:", result)

                self.status_changed.emit("SPEAKING")
                speak(str(result))

            else:

                # AI BRAIN
                print("Asking AI Brain...")

                try:
                    answer = ask_aven(command)

                    if not answer:
                        answer = "Sorry Boss, mujhe iska answer nahi mila."

                except Exception as error:
                    print("AI Error:", error)
                    answer = "Sorry Boss, AI system mein problem aa gayi hai."

                print("AVEN:", answer)

                self.status_changed.emit("SPEAKING")
                speak(str(answer))

        self.status_changed.emit("OFFLINE")

    def stop(self):
        self.running = False


# ==========================================
# MAIN APPLICATION
# ==========================================

def main():

    app = QApplication(sys.argv)

    window = AvenWindow()
    worker = AvenWorker()

    worker.status_changed.connect(window.set_status)

    app.aboutToQuit.connect(worker.stop)

    window.show()
    worker.start()

    exit_code = app.exec()

    worker.stop()
    worker.wait(3000)

    sys.exit(exit_code)


if __name__ == "__main__":
    main()
