import board
from kmk.keys import KC
from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers

keyboard = KMKKeyboard()
keyboard.modules.append(Layers())

keyboard.col_pins = (
    board.GP2, board.GP3, board.GP4, board.GP5, board.GP6, board.GP7, board.GP8,
    board.GP9, board.GP10, board.GP11, board.GP12, board.GP13, board.GP14, board.GP15,
)
keyboard.row_pins = (
    board.GP16, board.GP17, board.GP18, board.GP19, board.GP20,
)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

# Layer 0: Base 60% Layer
BASE_MAP = {
    # Row 0 (0..13)
    0: KC.GRAVE, 1: KC.N1, 2: KC.N2, 3: KC.N3, 4: KC.N4, 5: KC.N5, 6: KC.N6,
    7: KC.N7, 8: KC.N8, 9: KC.N9, 10: KC.N0, 11: KC.MINS, 12: KC.EQL, 13: KC.BSPC,

    # Row 1 (14..27)
    14: KC.TAB, 15: KC.Q, 16: KC.W, 17: KC.E, 18: KC.R, 19: KC.T, 20: KC.Y,
    21: KC.U, 22: KC.I, 23: KC.O, 24: KC.P, 25: KC.LBRC, 26: KC.RBRC, 27: KC.BSLS,

    # Row 2 (28..41) - Index 40 skipped for 2.25u Enter
    28: KC.CAPS, 29: KC.A, 30: KC.S, 31: KC.D, 32: KC.F, 33: KC.G, 34: KC.H,
    35: KC.J, 36: KC.K, 37: KC.L, 38: KC.SCLN, 39: KC.QUOT, 41: KC.ENT,

    # Row 3 (42..55) - Verify whether RSFT sits on 53, 54, or 55 in your matrix
    42: KC.LSFT, 43: KC.Z, 44: KC.X, 45: KC.C, 46: KC.V, 47: KC.B, 48: KC.N,
    49: KC.M, 50: KC.COMM, 51: KC.DOT, 52: KC.SLSH, 53: KC.RSFT,

    # Row 4 (56..69)
    56: KC.LCTL, 57: KC.LGUI, 58: KC.LALT, 61: KC.SPC,
    65: KC.RALT, 67: KC.MO(1), 68:KC.LGUI, 69: KC.RCTL,
}

# Layer 1: Function Layer (Hold Fn / Index 67)
FN_MAP = {
    0: KC.ESC, 1: KC.F1, 2: KC.F2, 3: KC.F3, 4: KC.F4, 5: KC.F5, 6: KC.F6,
    7: KC.F7, 8: KC.F8, 9: KC.F9, 10: KC.F10, 11: KC.F11, 12: KC.F12, 13: KC.DEL,
    16: KC.UP, 29: KC.LEFT, 30: KC.DOWN, 31: KC.RGHT,
}

total_keys = len(keyboard.col_pins) * len(keyboard.row_pins)
layer_0 = [BASE_MAP.get(i, KC.NO) for i in range(total_keys)]
layer_1 = [FN_MAP.get(i, KC.TRNS) for i in range(total_keys)]

keyboard.keymap = [
    layer_0,
    layer_1,
]

if __name__ == '__main__':
    keyboard.go()