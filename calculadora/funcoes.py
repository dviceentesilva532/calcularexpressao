import re

def isNumb(text:str):
    if re.search(r'[0-9\.]', text):
        return True
    return False
