produtos = []     
vendas_dia = 0.0   
gastos = 0.0      


def ler_texto(mensagem):
    try:
        return input(mensagem).strip()
    except (KeyboardInterrupt, EOFError):
        print("\nPara sair, use a opção 6 do menu.")
        return ""


def ler_inteiro(mensagem):
    while True:
        texto = ler_texto(mensagem)
        try:
            numero = int(texto)
        except ValueError:
            print("Digite somente números inteiros.")
            continue
        if numero <= 0:
            print("O número precisa ser maior que zero.")
        elif numero > 1000000:
            print("Número muito grande.")
        else:
            return numero


def ler_valor(mensagem):
    while True:
        texto = ler_texto(mensagem).replace(",", ".")
        try:
            valor = float(texto)
        except ValueError:
            print("Digite um valor válido. Exemplo: 10,50")
            continue
        if valor != valor or valor > 1000000:   
            print("Valor inválido.")
        elif valor <= 0:
            print("O valor precisa ser maior que zero.")
        else:
            return round(valor, 2)


def buscar_produto(id_produto):
    for produto in produtos:
        if produto["id"] == id_produto:
            return produto
    return None


def adicionar_produto():
    print("\n--- ADICIONAR PRODUTO ---")
    id_produto = ler_inteiro("ID do produto: ")
    produto = buscar_produto(id_produto)
    if produto is not None:
        print(f"O ID {id_produto} já existe. Vamos adicionar mais unidades a ele.")
        quantidade = ler_inteiro("Quantidade a adicionar: ")
        produto["estoque"] += quantidade
        print(f"Estoque atualizado: {produto['estoque']} unidades.")
    else:
        preco = ler_valor("Preço de venda: R$ ")
        quantidade = ler_inteiro("Quantidade em estoque: ")
        produtos.append({"id": id_produto, "preco": preco, "estoque": quantidade})
        print("Produto cadastrado com sucesso!")


def registrar_venda():
    global vendas_dia
    print("\n--- VENDAS ---")
    if len(produtos) == 0:
        print("Nenhum produto cadastrado ainda.")
        return
    produto = buscar_produto(ler_inteiro("ID do produto: "))
    if produto is None:
        print("Produto não encontrado.")
    elif produto["estoque"] == 0:
        print("Esse produto está sem estoque.")
    else:
        quantidade = ler_inteiro("Unidades vendidas: ")
        if quantidade > produto["estoque"]:
            print(f"Estoque insuficiente. Disponível: {produto['estoque']} unidades.")
        else:
            total = round(produto["preco"] * quantidade, 2)
            produto["estoque"] -= quantidade
            vendas_dia = round(vendas_dia + total, 2)
            print(f"Venda registrada! Total: R$ {total:.2f}")


def registrar_saida():
    global gastos
    print("\n--- SAÍDAS (GASTOS) ---")
    valor = ler_valor("Valor gasto: R$ ")
    gastos = round(gastos + valor, 2)
    print(f"Saída de R$ {valor:.2f} registrada.")


def mostrar_estoque():
    print("\n--- ESTOQUE ---")
    if len(produtos) == 0:
        print("Nenhum produto cadastrado ainda.")
        return
    for produto in produtos:
        print(f"ID: {produto['id']} | Preço: R$ {produto['preco']:.2f} | "
              f"Estoque: {produto['estoque']} unidades")


def mostrar_caixa():
    print("\n--- CAIXA ---")
    saldo = round(vendas_dia - gastos, 2)
    print(f"Vendido no dia: R$ {vendas_dia:.2f}")
    print(f"Gastos:         R$ {gastos:.2f}")
    if saldo < 0:
        print(f"Caixa:         -R$ {-saldo:.2f}  (NEGATIVO: você está devendo)")
    else:
        print(f"Caixa:          R$ {saldo:.2f}")


while True:
    print("\n===== MENU =====")
    print("1 - Adicionar produto")
    print("2 - Vendas")
    print("3 - Saídas (gastos)")
    print("4 - Estoque")
    print("5 - Caixa")
    print("6 - Sair")
    opcao = ler_texto("Escolha uma opção: ")

    if opcao == "1":
        adicionar_produto()
    elif opcao == "2":
        registrar_venda()
    elif opcao == "3":
        registrar_saida()
    elif opcao == "4":
        mostrar_estoque()
    elif opcao == "5":
        mostrar_caixa()
    elif opcao == "6":
        print("Sistema encerrado. Até logo!")
        break
    else:
        print("Opção inválida. Digite um número de 1 a 6.")