numero_grupo = 4
integrantes = [
    ("João Gabriel Lemos", "255264"),
    ("Lucas Soares", "255675"),
]
variante_label = "Variante 4-5"

PRECO_INTEIRA = 28.00
DESCONTO_PROMO = 0.30
DIA_PROMOCIONAL = "quarta"
CAPACIDADE = 45
GENERO_EXTRA = "Terror"

CLASSIFICACOES_VALIDAS = (0, 10, 12, 14, 16, 18)

print("==========================================")
print(f"Grupo {numero_grupo} - {variante_label}")
print("Integrantes:")
for nome_int, mat_int in integrantes:
    print(f"  - {nome_int} ({mat_int})")
print("==========================================")

dia_hoje = input("Qual é o dia da semana hoje? ")
eh_dia_promocional = (dia_hoje == DIA_PROMOCIONAL)

# DADOS INICIAIS DO NOTION
filmes = [
    {
        "codigo": 101,
        "titulo": "Maré Alta no Capibaribe",
        "genero": "Drama",
        "classificacao": 12,
        "duracao": 110,
        "sessoes": ("14:00", "19:00"),
        "ocupados": {"14:00": set(), "19:00": set()},
    },
    {
        "codigo": 102,
        "titulo": "Robôs do Sertão",
        "genero": "Ficção científica",
        "classificacao": 10,
        "duracao": 95,
        "sessoes": ("15:30", "18:00", "20:30"),
        "ocupados": {"15:30": set(), "18:00": set(), "20:30": set()},
    },
    {
        "codigo": 103,
        "titulo": "O Segredo do Casarão",
        "genero": "Terror",
        "classificacao": 16,
        "duracao": 102,
        "sessoes": ("21:00",),
        "ocupados": {"21:00": set()},
    },
    {
        "codigo": 104,
        "titulo": "Frevo no Pé",
        "genero": "Comédia",
        "classificacao": 0,
        "duracao": 88,
        "sessoes": ("13:00", "16:00"),
        "ocupados": {"13:00": set(), "16:00": set()},
    },
    {
        "codigo": 105,
        "titulo": "Sombras do Recife Antigo",
        "genero": GENERO_EXTRA,
        "classificacao": 14,
        "duracao": 105,
        "sessoes": ("17:00", "20:00"),
        "ocupados": {"17:00": set(), "20:00": set()},
    },
]

vendas = []

# MENU 
while True:
    print("\n===== CINERECIFE =====")
    print("1 - Listar filmes em cartaz")
    print("2 - Cadastrar filme")
    print("3 - Remover filme")
    print("4 - Buscar filmes por gênero")
    print("5 - Vender ingresso")
    print("6 - Cancelar venda")
    print("7 - Relatório da bilheteria")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    # 5.1 Filmes em cartaz
    if opcao == "1":
        if len(filmes) == 0:
            print("Não há filmes em cartaz.")
            continue

        for filme in filmes:
            if filme["classificacao"] == 0:
                texto_class = "Livre"
            else:
                texto_class = f"{filme['classificacao']} anos"

            print("\n------------------------------------------")
            print(f"Código: {filme['codigo']} | Título: {filme['titulo']}")
            print(f"Gênero: {filme['genero']} | Classificação: {texto_class} | Duração: {filme['duracao']} min")
            print("Sessões e assentos livres:")
            for horario in filme["sessoes"]:
                livres = CAPACIDADE - len(filme["ocupados"][horario])
                print(f"  - {horario}: {livres} assentos livres")

    # 5.2 Cadastrar filme
    elif opcao == "2":
        codigo_novo = int(input("Digite o código numérico do filme: "))

        existe = False
        for filme in filmes:
            if filme["codigo"] == codigo_novo:
                existe = True
                break

        if existe:
            print("Erro: já existe um filme com esse código.")
            continue

        titulo_novo = input("Digite o título do filme: ")
        if titulo_novo == "":
            print("Erro: o título não pode ficar vazio.")
            continue

        genero_novo = input("Digite o gênero do filme: ")
        class_nova = int(input("Digite a classificação (0, 10, 12, 14, 16 ou 18): "))
        if class_nova not in CLASSIFICACOES_VALIDAS:
            print("Erro: classificação inválida.")
            continue

        duracao_nova = int(input("Digite a duração em minutos (60 a 240): "))
        if duracao_nova < 60 or duracao_nova > 240:
            print("Erro: duração inválida.")
            continue

        qtd_sessoes = int(input("Quantas sessões o filme terá (1 a 4)? "))
        if qtd_sessoes < 1 or qtd_sessoes > 4:
            print("Erro: quantidade de sessões inválida.")
            continue

        lista_horarios = []
        for i in range(qtd_sessoes):
            horario = input(f"Digite o horário da sessão {i + 1}: ")
            lista_horarios.append(horario)

        tupla_sessoes = tuple(lista_horarios)
        dict_ocupados = {}
        for horario in tupla_sessoes:
            dict_ocupados[horario] = set()

        novo_filme = {
            "codigo": codigo_novo,
            "titulo": titulo_novo,
            "genero": genero_novo,
            "classificacao": class_nova,
            "duracao": duracao_nova,
            "sessoes": tupla_sessoes,
            "ocupados": dict_ocupados,
        }
        filmes.append(novo_filme)
        print("Filme cadastrado com sucesso!")

    # 5.3 Remover filme
    elif opcao == "3":
        codigo_rem = int(input("Digite o código do filme a remover: "))

        filme_rem = None
        indice_rem = -1
        for i in range(len(filmes)):
            if filmes[i]["codigo"] == codigo_rem:
                filme_rem = filmes[i]
                indice_rem = i
                break

        if filme_rem is None:
            print("Filme não encontrado.")
            continue

        tem_venda = False
        for venda in vendas:
            if venda["codigo_filme"] == codigo_rem:
                tem_venda = True
                break

        if tem_venda:
            print("Não é possível remover o filme: existem vendas registradas para ele.")
        else:
            filmes.pop(indice_rem)
            print("Filme removido com sucesso!")

    # 5.4 Buscar filmes por gênero
    elif opcao == "4":
        genero_busca = input("Digite o gênero para buscar: ")
        encontrados = []
        for filme in filmes:
            if filme["genero"] == genero_busca:
                encontrados.append(filme)

        if len(encontrados) == 0:
            print("Nenhum filme encontrado para esse gênero.")
        else:
            for filme in encontrados:
                print(f"  - [{filme['codigo']}] {filme['titulo']} ({filme['genero']})")

    # 5.5 Vender ingresso
    elif opcao == "5":
        codigo_venda = int(input("Digite o código do filme: "))

        filme_escolhido = None
        for filme in filmes:
            if filme["codigo"] == codigo_venda:
                filme_escolhido = filme
                break

        if filme_escolhido is None:
            print("Filme não encontrado.")
            continue

        for i in range(len(filme_escolhido["sessoes"])):
            print(f"{i + 1} - {filme_escolhido['sessoes'][i]}")

        escolha_sessao = int(input("Escolha o número da sessão: "))
        if escolha_sessao < 1 or escolha_sessao > len(filme_escolhido["sessoes"]):
            print("Sessão inválida.")
            continue

        sessao_escolhida = filme_escolhido["sessoes"][escolha_sessao - 1]
        set_ocupados = filme_escolhido["ocupados"][sessao_escolhida]

        if len(set_ocupados) >= CAPACIDADE:
            print("Sessão lotada.")
            continue

        idade_cliente = int(input("Digite a idade do cliente: "))
        if idade_cliente < filme_escolhido["classificacao"]:
            print(f"Venda bloqueada: filme para maiores de {filme_escolhido['classificacao']} anos")
            continue

        pref_resp = input("O cliente é preferencial (idoso, gestante ou PcD)? (S/N): ")
        eh_preferencial = (pref_resp == "S" or pref_resp == "s")

        assentos_livres = [a for a in range(1, CAPACIDADE + 1) if a not in set_ocupados]
        print("Assentos livres:", assentos_livres)

        while True:
            assento_escolhido = int(input(f"Escolha o número do assento (1 a {CAPACIDADE}): "))

            if assento_escolhido < 1 or assento_escolhido > CAPACIDADE:
                print("Assento inválido.")
                continue

            if assento_escolhido in set_ocupados:
                print("Assento já ocupado.")
                continue

            if assento_escolhido >= 1 and assento_escolhido <= 5 and not eh_preferencial:
                print("Assentos de 1 a 5 são reservados para clientes preferenciais.")
                continue

            break

        tipo_ingresso = input("Tipo do ingresso - (I)nteira ou (M)eia: ")
        if tipo_ingresso == "M" or tipo_ingresso == "m":
            tipo_texto = "Meia"
        elif tipo_ingresso == "I" or tipo_ingresso == "i":
            tipo_texto = "Inteira"
        else:
            print("Tipo de ingresso inválido.")
            continue

        valor_calculado = PRECO_INTEIRA
        if tipo_texto == "Meia":
            valor_calculado = valor_calculado * 0.5
        if eh_dia_promocional:
            valor_calculado = valor_calculado * (1 - DESCONTO_PROMO)

        set_ocupados.add(assento_escolhido)

        nova_venda = {
            "id": len(vendas) + 1,
            "codigo_filme": filme_escolhido["codigo"],
            "titulo": filme_escolhido["titulo"],
            "sessao": sessao_escolhida,
            "assento": assento_escolhido,
            "tipo": tipo_texto,
            "valor": valor_calculado,
        }
        vendas.append(nova_venda)

        print("\n========== COMPROVANTE DE VENDA ==========")
        print(f"ID: {nova_venda['id']}")
        print(f"Código do filme: {nova_venda['codigo_filme']}")
        print(f"Filme: {nova_venda['titulo']}")
        print(f"Sessão: {nova_venda['sessao']}")
        print(f"Assento: {nova_venda['assento']}")
        print(f"Tipo: {nova_venda['tipo']}")
        print(f"Valor: R$ {nova_venda['valor']:.2f}")
        print("==========================================")

    # 5.6 Cancelar venda
    elif opcao == "6":
        id_cancelar = int(input("Digite o ID da venda a cancelar: "))

        venda_encontrada = None
        indice_venda = -1
        for i in range(len(vendas)):
            if vendas[i]["id"] == id_cancelar:
                venda_encontrada = vendas[i]
                indice_venda = i
                break

        if venda_encontrada is None:
            print("Venda não encontrada.")
            continue

        for filme in filmes:
            if filme["codigo"] == venda_encontrada["codigo_filme"]:
                filme["ocupados"][venda_encontrada["sessao"]].discard(venda_encontrada["assento"])
                break

        vendas.pop(indice_venda)
        print(f"Venda cancelada. Valor estornado: R$ {venda_encontrada['valor']:.2f}")

    # 5.7 Relatório da bilheteria
    elif opcao == "7":
        print("\n===== RELATÓRIO DA BILHETERIA =====")

        total_ingressos = 0.0
        if len(vendas) == 0:
            print("Ainda não há vendas de ingressos.")
        else:
            qtd_inteiras = 0
            qtd_meias = 0
            contagem_filmes = {}

            for venda in vendas:
                total_ingressos += venda["valor"]
                if venda["tipo"] == "Inteira":
                    qtd_inteiras += 1
                else:
                    qtd_meias += 1

                titulo_v = venda["titulo"]
                if titulo_v in contagem_filmes:
                    contagem_filmes[titulo_v] += 1
                else:
                    contagem_filmes[titulo_v] = 1

            print(f"Total arrecadado (ingressos): R$ {total_ingressos:.2f}")
            print(f"Ingressos vendidos: {len(vendas)} | Inteiras: {qtd_inteiras} | Meias: {qtd_meias}")

            print("\nIngressos por filme:")
            for titulo_f, qtd_f in contagem_filmes.items():
                print(f"  - {titulo_f}: {qtd_f}")

            filme_campeao = ""
            maior_qtd = -1
            for titulo_f, qtd_f in contagem_filmes.items():
                if qtd_f > maior_qtd:
                    maior_qtd = qtd_f
                    filme_campeao = titulo_f
            print(f"\nFilme com mais ingressos vendidos: {filme_campeao} ({maior_qtd})")

            print("\nSimulação de reajuste (+10%):")
            for venda in vendas:
                valor_reajuste = venda["valor"] * 1.10
                print(f"  - Venda #{venda['id']}: R$ {valor_reajuste:.2f}")

        print("\nTaxa de ocupação por sessão:")
        for filme in filmes:
            print(f"  Filme: {filme['titulo']}")
            for horario in filme["sessoes"]:
                ocupados_s = len(filme["ocupados"][horario])
                taxa = (ocupados_s / CAPACIDADE) * 100
                print(f"    - {horario}: {taxa:.2f}%")

        generos_set = set()
        for filme in filmes:
            generos_set.add(filme["genero"])
        print("\nGêneros em cartaz:", generos_set)

    # 5.8 Sair
    elif opcao == "0":
        total_qtd = len(vendas)
        total_valor = 0.0
        for venda in vendas:
            total_valor += venda["valor"]

        print("\n===== RESUMO DO DIA =====")
        print(f"Total de ingressos vendidos: {total_qtd}")
        print(f"Total arrecadado: R$ {total_valor:.2f}")
        print("Obrigado por utilizar o CineRecife!")
        break

    else:
        print("Opção inválida.")