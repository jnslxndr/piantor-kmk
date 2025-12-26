from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners.keypad import KeysScanner


class Piantor(KMKKeyboard):
    def __init__(self, pins):
        super().__init__()
        # create and register the scanner
        self.matrix = KeysScanner(
            pins=pins,
            value_when_pressed=False,
        )

        # flake8: noqa
        # fmt: off
        self.coord_mapping = [
             0,  1,  2,  3,  4,  5,   21, 22, 23, 24, 25, 26,
             6,  7,  8,  9, 10, 11,   27, 28, 29, 30, 31, 32,
            12, 13, 14, 15, 16, 17,   33, 34, 35, 36, 37, 38,
                        18, 19, 20,   39, 40, 41
        ]
