import sqlite3
from pathlib import Path


CAMINHO = Path(__file__).parent
ARQUIVO = 'sql/calculos.sql'
NOMEARQUIVO = CAMINHO/ARQUIVO
NEWTABLE = 'TabelaFuncao'




def inserindo(valor_A, valor_B, valor_C):
    string = (f'INSERT INTO {NEWTABLE}'
                    ' (coluna_A, coluna_B, coluna_C) '
                    ' VALUES'
                    ' (?, ?, ?)'
    )

    select = (f' SELECT coluna_A, coluna_B, coluna_C FROM {NEWTABLE} '
            ' GROUP BY coluna_A, coluna_B, coluna_C '
            ' ORDER BY coluna_A;'
    )

    boleano = True
    lista = (valor_A, valor_B, valor_C)
    
    sql = sqlite3.connect(NOMEARQUIVO)
    cursor = sql.cursor()

    cursor.execute(select)
    agrupado = cursor.fetchall()
    sql.commit()

    for numer, tupla in  enumerate(agrupado):
        if tupla != (valor_A, valor_B, valor_C):
            boleano = True
        else:
            boleano = False
            break
    if boleano is True:
        cursor.execute(string, (lista))
        
    sql.commit()
    cursor.close()
    sql.close()


inserindo(1, 2, 3)