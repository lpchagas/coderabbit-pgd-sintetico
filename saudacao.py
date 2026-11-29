def saudacao():
    return "Ola, visitante!"


def saudacao_personalizada(nome: str) -> str:
    nome = nome.strip()
    if not nome:
        raise ValueError("O nome nao pode ser vazio.")
    return f"Ola, {nome}!"
