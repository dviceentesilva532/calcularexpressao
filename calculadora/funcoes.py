import re
from pathlib import Path

CAMINHO = Path(__file__).parent
NAME = "icon.png"
FILE = CAMINHO / NAME


def isNumb(text:str):
    return bool(re.search(r'[0-9]', text))

def eValido(text:str):
    valido = None
    try:
        int(text)
        valido = True
    except:
        valido = False
    return valido
