with MeuContexto() as contexto:
    print("Executando código dentro do bloco 'with'")
    # Forçar uma exceção para ver como o 'with' lida com ela
    raise ValueError("Erro proposital")
    print("Código fora do bloco 'with'")