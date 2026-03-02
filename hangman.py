"""
╔══════════════════════════════════════════════════════╗
║        WOMEN IN STEM — Hangman Game                  ║
║   Guess the names of pioneers who changed the world  ║
╚══════════════════════════════════════════════════════╝

A terminal Hangman game celebrating women in STEM.
Each word is a real scientist, mathematician, engineer,
or field they pioneered — with a fun fact after each round.

Author : Sheetal Thapa
"""

import random
import os
from colorama import init, Fore, Back, Style

init(autoreset=True)

# ── ASCII Art ─────────────────────────────────────────────────────────────────

HANGMAN_STAGES = [
    # 0 wrong
    """
       ┌─────┐
       │     │
             │
             │
             │
             │
    ══════════════""",
    # 1 wrong
    """
       ┌─────┐
       │     │
       O     │
             │
             │
             │
    ══════════════""",
    # 2 wrong
    """
       ┌─────┐
       │     │
       O     │
       │     │
             │
             │
    ══════════════""",
    # 3 wrong
    """
       ┌─────┐
       │     │
       O     │
      /│     │
             │
             │
    ══════════════""",
    # 4 wrong
    """
       ┌─────┐
       │     │
       O     │
      /│\\    │
             │
             │
    ══════════════""",
    # 5 wrong
    """
       ┌─────┐
       │     │
       O     │
      /│\\    │
      /      │
             │
    ══════════════""",
    # 6 wrong — game over
    """
       ┌─────┐
       │     │
       O     │
      /│\\    │
      / \\    │
             │
    ══════════════""",
]

# ── Word Bank ─────────────────────────────────────────────────────────────────

class WordBank:
    """
    Holds all words grouped by difficulty.
    Each entry: (word_to_guess, category_hint, fun_fact)
    Words use underscores for spaces — displayed as spaces in game.
    """

    EASY = [
        ("CURIE",       "Scientist",      "Marie Curie was the first woman to win a Nobel Prize and the only person to win it in two different sciences — Physics and Chemistry."),
        ("LOVELACE",    "Mathematician",  "Ada Lovelace wrote the first algorithm intended for a machine, making her the world's first computer programmer — in 1843."),
        ("FRANKLIN",    "Chemist",        "Rosalind Franklin's X-ray photo of DNA (Photo 51) was crucial evidence in discovering the double helix structure."),
        ("JOHNSON",     "Mathematician",  "Katherine Johnson's orbital mechanics calculations were so trusted that astronaut John Glenn refused to fly unless she verified the computer's numbers."),
        ("GOODALL",     "Primatologist",  "Jane Goodall discovered that chimpanzees make and use tools, overturning the belief that only humans do so."),
        ("RIDE",        "Astronaut",      "Sally Ride became the first American woman in space in 1983, at just 32 years old."),
        ("DARWIN",      "Naturalist",     "Charles Darwin's daughter Henrietta Darwin helped edit and improve his landmark work On the Origin of Species."),
        ("LAMARR",      "Inventor",       "Hedy Lamarr, a Hollywood actress, co-invented frequency-hopping spread spectrum — the technology behind modern WiFi and Bluetooth."),
    ]

    MEDIUM = [
        ("NOETHER",     "Mathematician",  "Emmy Noether revolutionized abstract algebra. Einstein called her the most significant creative mathematical genius thus far produced."),
        ("MCCLINTOCK",  "Geneticist",     "Barbara McClintock discovered that genes can move — transposable elements — for which she won the Nobel Prize in Physiology in 1983."),
        ("HOPPER",      "Computer Scientist", "Grace Hopper invented the first compiler and coined the term 'debugging' after literally finding a moth inside a computer."),
        ("MEITNER",     "Physicist",      "Lise Meitner co-discovered nuclear fission but was excluded from the Nobel Prize. Element 109 Meitnerium is named in her honor."),
        ("JEMISON",     "Astronaut",      "Mae Jemison became the first African American woman in space in 1992, and later appeared in Star Trek: The Next Generation."),
        ("HYPATIA",     "Mathematician",  "Hypatia of Alexandria, born around 360 AD, was the first well-documented female mathematician and a renowned philosopher."),
        ("BLACKWELL",   "Physician",      "Elizabeth Blackwell was the first woman to receive a medical degree in the United States, graduating in 1849."),
        ("DRESSELHAUS", "Physicist",      "Mildred Dresselhaus, the 'Queen of Carbon Science', pioneered research on carbon that laid the groundwork for graphene and carbon nanotubes."),
    ]

    HARD = [
        ("KOVALEVSKAYA",  "Mathematician",  "Sofia Kovalevskaya was the first woman to obtain a doctorate in mathematics in Europe and the first female professor of mathematics."),
        ("YALOW",         "Physicist",      "Rosalyn Yalow developed radioimmunoassay, a technique to measure tiny amounts of biological substances — revolutionising endocrinology."),
        ("CANNON",        "Astronomer",     "Annie Jump Cannon classified over 350,000 stars by hand and created the Harvard spectral classification system still used today."),
        ("LEAVITT",       "Astronomer",     "Henrietta Swan Leavitt discovered the period-luminosity relationship in Cepheid variables — the ruler astronomers use to measure the universe."),
        ("WU",            "Physicist",      "Chien-Shiung Wu designed the experiment that disproved the law of conservation of parity — but the Nobel Prize went to the two men who theorised it."),
        ("ANNING",        "Palaeontologist","Mary Anning discovered the first ichthyosaur and plesiosaur fossils. She is thought to have inspired the tongue twister 'She sells seashells'."),
        ("RUBIN",         "Astronomer",     "Vera Rubin provided the first strong observational evidence for dark matter by studying galaxy rotation curves."),
        ("DAUBECHIES",    "Mathematician",  "Ingrid Daubechies invented wavelets used in JPEG 2000 image compression and is the first female full professor of mathematics at Princeton."),
    ]

    @classmethod
    def get_word(cls, difficulty: str) -> tuple:
        pool = {"easy": cls.EASY, "medium": cls.MEDIUM, "hard": cls.HARD}
        return random.choice(pool.get(difficulty, cls.MEDIUM))


# ── Player ────────────────────────────────────────────────────────────────────

class Player:
    def __init__(self, name: str):
        self.name   = name
        self.wins   = 0
        self.losses = 0
        self.score  = 0

    @property
    def total_games(self):
        return self.wins + self.losses

    def record_win(self, points: int):
        self.wins  += 1
        self.score += points

    def record_loss(self):
        self.losses += 1

    def stats_line(self) -> str:
        wr = f"{(self.wins/self.total_games*100):.0f}%" if self.total_games else "—"
        return (
            f"{Fore.CYAN}{self.name}{Style.RESET_ALL}  •  "
            f"Score: {Fore.YELLOW}{self.score}{Style.RESET_ALL}  •  "
            f"W/L: {Fore.GREEN}{self.wins}{Style.RESET_ALL}/{Fore.RED}{self.losses}{Style.RESET_ALL}  •  "
            f"Win rate: {Fore.MAGENTA}{wr}{Style.RESET_ALL}"
        )


# ── Game ──────────────────────────────────────────────────────────────────────

class HangmanGame:
    MAX_WRONG = 6

    def __init__(self, player: Player, difficulty: str):
        self.player     = player
        self.difficulty = difficulty
        word, hint, fact = WordBank.get_word(difficulty)
        self.word       = word.upper()          # e.g. "CURIE"
        self.hint       = hint
        self.fact       = fact
        self.guessed    = set()
        self.wrong      = 0

    # ── display helpers ───────────────────────────────────────────────────────

    @staticmethod
    def clear():
        os.system("cls" if os.name == "nt" else "clear")

    def display_word(self) -> str:
        return " ".join(
            Fore.GREEN + ch + Style.RESET_ALL if ch in self.guessed
            else Fore.WHITE + "_" + Style.RESET_ALL
            for ch in self.word
        )

    def display_hangman(self):
        stage = HANGMAN_STAGES[self.wrong]
        color = Fore.GREEN if self.wrong == 0 else Fore.YELLOW if self.wrong < 4 else Fore.RED
        print(color + stage + Style.RESET_ALL)

    def display_guessed_letters(self):
        letters = sorted(self.guessed)
        colored = []
        for l in letters:
            if l in self.word:
                colored.append(Fore.GREEN + l + Style.RESET_ALL)
            else:
                colored.append(Fore.RED + l + Style.RESET_ALL)
        print(f"\n  Guessed: {' '.join(colored) if colored else '—'}")

    def display_header(self):
        print(Fore.MAGENTA + Style.BRIGHT + """
  ╔══════════════════════════════════════════╗
  ║       ♀  WOMEN IN STEM  HANGMAN  ♀       ║
  ╚══════════════════════════════════════════╝""" + Style.RESET_ALL)
        print(f"  {self.player.stats_line()}")
        diff_color = {"easy": Fore.GREEN, "medium": Fore.YELLOW, "hard": Fore.RED}
        print(f"\n  Difficulty: {diff_color[self.difficulty]}{self.difficulty.upper()}{Style.RESET_ALL}"
              f"   Category: {Fore.CYAN}{self.hint}{Style.RESET_ALL}"
              f"   Lives left: {Fore.RED}{self.MAX_WRONG - self.wrong}{Style.RESET_ALL}\n")

    # ── core logic ────────────────────────────────────────────────────────────

    @property
    def is_won(self) -> bool:
        return all(ch in self.guessed for ch in self.word)

    @property
    def is_lost(self) -> bool:
        return self.wrong >= self.MAX_WRONG

    def calculate_points(self) -> int:
        base = {"easy": 10, "medium": 20, "hard": 35}[self.difficulty]
        bonus = (self.MAX_WRONG - self.wrong) * 5   # lives remaining bonus
        return base + bonus

    def get_guess(self) -> str:
        while True:
            raw = input(f"\n  {Fore.CYAN}Guess a letter: {Style.RESET_ALL}").strip().upper()
            if len(raw) == 1 and raw.isalpha():
                if raw in self.guessed:
                    print(f"  {Fore.YELLOW}You already guessed '{raw}'. Try another.{Style.RESET_ALL}")
                else:
                    return raw
            else:
                print(f"  {Fore.YELLOW}Please enter a single letter.{Style.RESET_ALL}")

    def play(self):
        while not self.is_won and not self.is_lost:
            self.clear()
            self.display_header()
            self.display_hangman()
            print(f"\n  {self.display_word()}\n")
            self.display_guessed_letters()

            guess = self.get_guess()
            self.guessed.add(guess)

            if guess in self.word:
                print(f"  {Fore.GREEN}✓ '{guess}' is in the name!{Style.RESET_ALL}")
            else:
                self.wrong += 1
                print(f"  {Fore.RED}✗ '{guess}' is not in the name. -{1} life{Style.RESET_ALL}")

        self.clear()
        self.display_header()
        self.display_hangman()
        self._show_result()

    def _show_result(self):
        word_display = " ".join(Fore.GREEN + ch + Style.RESET_ALL for ch in self.word)
        print(f"\n  The answer was: {word_display}\n")

        if self.is_won:
            pts = self.calculate_points()
            self.player.record_win(pts)
            print(Fore.GREEN + Style.BRIGHT + f"""
  ╔═══════════════════════════════════════╗
  ║   🎉  YOU GOT IT!  +{pts} points       
  ╚═══════════════════════════════════════╝""" + Style.RESET_ALL)
        else:
            self.player.record_loss()
            print(Fore.RED + Style.BRIGHT + f"""
  ╔═══════════════════════════════════════╗
  ║   💀  GAME OVER                        
  ╚═══════════════════════════════════════╝""" + Style.RESET_ALL)

        # Fun fact reveal
        print(f"\n  {Fore.MAGENTA}✦ Did you know?{Style.RESET_ALL}")
        print(f"  {self.fact}\n")


# ── Menu ──────────────────────────────────────────────────────────────────────

def print_banner():
    print(Fore.MAGENTA + Style.BRIGHT + """
  ╔══════════════════════════════════════════════════════╗
  ║                                                      ║
  ║        ♀   W O M E N   I N   S T E M   ♀            ║
  ║                   H A N G M A N                      ║
  ║                                                      ║
  ║    Guess the names of women who changed the world    ║
  ║                                                      ║
  ╚══════════════════════════════════════════════════════╝
    """ + Style.RESET_ALL)

def choose_difficulty() -> str:
    print(f"  Select difficulty:\n")
    print(f"  {Fore.GREEN}[1] Easy{Style.RESET_ALL}   — well-known names  (10 pts base)")
    print(f"  {Fore.YELLOW}[2] Medium{Style.RESET_ALL} — trailblazers      (20 pts base)")
    print(f"  {Fore.RED}[3] Hard{Style.RESET_ALL}   — unsung heroes     (35 pts base)\n")
    while True:
        choice = input(f"  {Fore.CYAN}Enter 1, 2 or 3: {Style.RESET_ALL}").strip()
        if choice == "1": return "easy"
        if choice == "2": return "medium"
        if choice == "3": return "hard"
        print(f"  {Fore.YELLOW}Please enter 1, 2, or 3.{Style.RESET_ALL}")

def play_again() -> bool:
    ans = input(f"\n  {Fore.CYAN}Play again? (y/n): {Style.RESET_ALL}").strip().lower()
    return ans in ("y", "yes")

def main():
    os.system("cls" if os.name == "nt" else "clear")
    print_banner()

    name = input(f"  {Fore.CYAN}Enter your name: {Style.RESET_ALL}").strip() or "Player"
    player = Player(name)

    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print_banner()
        print(f"  Welcome, {Fore.CYAN}{player.name}{Style.RESET_ALL}!\n")

        difficulty = choose_difficulty()
        game = HangmanGame(player, difficulty)
        game.play()

        print(f"\n  Your stats: {player.stats_line()}\n")

        if not play_again():
            os.system("cls" if os.name == "nt" else "clear")
            print_banner()
            print(f"\n  Thanks for playing, {Fore.CYAN}{player.name}{Style.RESET_ALL}!")
            print(f"  Final stats: {player.stats_line()}")
            print(f"\n  {Fore.MAGENTA}Keep celebrating the women who built our world. ♀{Style.RESET_ALL}\n")
            break

if __name__ == "__main__":
    main()
