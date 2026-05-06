import csv



def ler_csv(nome_do_arquivo_csv: str) -> list[dict]:
    """
    ler o arquivo csv
    """
    lista = []
    with open(nome_do_arquivo_csv, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            lista.append(linha)
    return lista

def filtrar_produtos_nao_entregues(lista: list[dict]) -> list[dict]:
    """
    filtra os produtos que não foram entregues
    """
    lista_filtrada = []
    for produto in lista:
        if produto.get("entregue") == "True":
            lista_filtrada.append(produto)
    return lista_filtrada


def somar_valores_dos_produtos_entregues(lista_filtrada: list[dict]) -> float:
    """
    filtra os produtos que não foram entregues
    """
    valor_total=0
    for produto in lista_filtrada:
        valor_total += float(produto.get("price"))
    return valor_total

