import re

def isNumero(text):
    if re.search(r'[0-9]', text):
        return True

def isLetra(text):
    if re.search(r'[A-Za-z]', text):
        return True


if __name__ == "__main__":
    test = 'à'

    if isLetra(test):
        print('deu certo')