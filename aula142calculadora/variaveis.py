from pathlib import Path
import re

ROOT_FOLDER = Path(__file__).parent
FILES_FOLDER = ROOT_FOLDER / 'files'
ICON = FILES_FOLDER / 'icon.png'



# sizing
BIG_FONT_SIZE = 30
MEDIUM_FONT_SIZE = 24
SMALL_FONT_SIZE = 14
TEXT_MARGIN = 15
MINIMUM_WIDTH = 300
PRIMARY_COLOR = "#1e81b0"
DARKER_PRIMARY_COLOR = '#16658a'
DARKEST_PRIMARY_COLOR = '#115270'


# VARIAVEL DE NÃO SEI OQ

NUM_REGEX = re.compile(r'^[0-9.]$')

def isNUmDot(string: str):
    return bool(NUM_REGEX.search(string))

def eValido(string: str):
    valido = False
    try:
        float(string)
        valido = True
    except:
        valido = False
    return valido

def isEmpty(string: str):
    return len(string) == 0

def NumItero(numero: float):
    if numero.is_integer():
        num = int(numero)
        return num
    return numero

print(NumItero(1))