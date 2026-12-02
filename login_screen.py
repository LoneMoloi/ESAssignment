import shutil

# ---Colours (ANSI codes) ---
BABY_BLUE_BG = "\033[48;5;153m"  #baby blue background
BLACK = "\033[38;5;16m"           # black text
BLUE = "\033[38;5;33m"            # blue for borders and title
BURGUNDY = "\033[38;5;88m"        # burgundy for errors
RESET = "\033[0m"

class LoginScreen:
    "Handles user authentication"

    VALID_USERNAME = "user123"
    VALID_PASSWORD = "Givemetheykey123"
    MAX_ATTEMPTS = 3
    BOX_WIDTH = 36

    def check_credentials (self, username, password):
        "Returns true if the given username and password are valid"
        return username == self.VALID_USERNAME and password == self.VALID_PASSWORD

    def _indent(self):
        "Space needed to center the box in the terminal"
        terminal_width = shutil.get_terminal_size().columns
        return " " * max((terminal_width - self.BOX_WIDTH - 2) // 2, 0)

    def _box_line(self, text=""):
        "Returns a line of the given text"
        padded = text.center(self.BOX_WIDTH)
        return (f"{self._indent()}{BLUE}|{RESET}"
                f"{BABY_BLUE_BG}{BLACK}{padded}{RESET}"
                f"{BLUE}|{RESET}")

    def show_header(self):
        indent = self._indent()
        print()
        print(f"{indent}{BLUE}{self.BOX_WIDTH}{RESET}")
        print(self._box_line())
        print(self._box_line("Music Playlist SORTER"))
        print(self._box_line("Please log in"))
        print(self._box_line())
        print(f"{indent}{BLUE}{self.BOX_WIDTH}{RESET}")

    def prompt(self, label):
        "Show a baby blue label and read the user's inputs"
        return input(f"{self._indent()} {BABY_BLUE_BG}{BLACK} {label:<10}")

    def run(self):
        "Run the login screen. Return True if login is successful, Fals if login in unsuccessful"
        self.show_header()

        attempts = 0
        while attempts < self.MAX_ATTEMPTS:
            username = self.prompt("Enter username: ")
            password = self.prompt("Enter password: ")

            if self.check_credentials(username, password):
                print(f"\n{self._indent()} {BLUE}Login successful. Welcome!{RESET}\n")
                return True

            attempts += 1
            remaining = self.MAX_ATTEMPTS - attempts
            if remaining > 0:
                print(f"{self._indent()} {BURGUNDY} Invalid username or password. "
                      f"Try again in {remaining} attempts. {RESET}\n")

        print(f"{self._indent()} {BURGUNDY} Too many failed login attempts. "
              f"You have been locked out for 5 minutes. {RESET}")
        return False