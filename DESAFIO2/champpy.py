"""
ChampPy - Sistema de Gerenciamento de Campeonatos Esportivos.

Desafio 2 de Lógica de Programação - Tema 4 (Etapas 1 e 2).
Campeonato de futebol em pontos corridos: vitória 3, empate 1, derrota 0.
Todos os dados ficam em memória (listas e dicionários), sem banco e sem arquivos.
Requer Python 3.10 ou superior, por causa do match ... case.
"""

import unicodedata  # biblioteca padrão: usada só para ignorar acentos na ordem alfabética

# ============================================================
# VARIÁVEIS GLOBAIS
# ============================================================

# Constantes de pontuação: globais, lidas dentro de atualizar_estatisticas().
PONTOS_VITORIA = 3
PONTOS_EMPATE = 1
PONTOS_DERROTA = 0

LINHA = "=" * 36  # separador usado nos relatórios

# Dados do campeonato. Cada equipe e cada partida é um dicionário.
# Equipe:  {"codigo", "nome", "cidade", "treinador", "pj", "v", "e", "d", "gp", "gc", "sg", "pts"}
# Partida: {"mandante", "visitante", "gols_mandante", "gols_visitante"}  (guarda CÓDIGOS das equipes)
equipes = []
partidas = []


# ============================================================
# BLOCO 1 - ENTRADA DE DADOS E MENU (Requisitos 01 e 17)
# ============================================================

def ler_inteiro(mensagem, minimo=None, maximo=None):
    """
    Lê um número inteiro do teclado, repetindo a pergunta até receber um valor válido.

    Parâmetros:
        mensagem (str): texto mostrado ao usuário.
        minimo (int | None): menor valor aceito; None não limita.
        maximo (int | None): maior valor aceito; None não limita.

    Retorno:
        int: o número digitado.
    """
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            # int() gera ValueError quando o texto não é inteiro (ex.: "abc", "2.5", vazio)
            print("Erro: digite um número inteiro.")
            continue
        if minimo is not None and valor < minimo:
            print(f"Erro: o valor deve ser maior ou igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"Erro: o valor deve ser menor ou igual a {maximo}.")
        else:
            return valor


def chave_nome(nome):
    """
    Prepara um nome para a comparação alfabética: sem acentos e sem diferença de maiúsculas.
    Sem isso, "Ávila" ficaria depois de "Zebra", porque o Python compara pelo código de cada letra.

    Parâmetros:
        nome (str): nome da equipe.

    Retorno:
        str: nome normalizado (ex.: "Ávila FC" vira "avila fc").
    """
    # NFD separa a letra do acento: "Á" vira "A" + acento; depois descartamos os acentos.
    decomposto = unicodedata.normalize("NFD", nome)
    sem_acento = ""
    for caractere in decomposto:
        if not unicodedata.combining(caractere):
            sem_acento += caractere
    return sem_acento.casefold()


def ler_texto(mensagem):
    """
    Lê um texto obrigatório, repetindo a pergunta enquanto vier vazio.

    Parâmetros:
        mensagem (str): texto mostrado ao usuário.

    Retorno:
        str: o texto digitado, sem espaços nas pontas.
    """
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("Erro: este campo é obrigatório.")


def exibir_menu():
    """
    Mostra o menu principal do ChampPy (opções 0 a 15).

    Parâmetros: nenhum.
    Retorno: nenhum.
    """
    print()
    print("CHAMPPY | MENU PRINCIPAL")
    print("1 - Cadastrar equipe")
    print("2 - Listar equipes")
    print("3 - Registrar partida")
    print("4 - Consultar equipe")
    print("5 - Consultar resultados")
    print("6 - Exibir classificação")
    print("7 - Consultar resumo do campeonato")
    print("8 - Alterar cadastro de equipe")
    print("9 - Excluir equipe")
    print("10 - Visualizar matriz de confrontos")
    print("11 - Consultar análise estatística")
    print("12 - Consultar ranking de aproveitamento")
    print("13 - Realizar busca recursiva")
    print("14 - Calcular total de gols por recursão")
    print("15 - Gerar relatório consolidado")
    print("0 - Encerrar aplicação")


# ============================================================
# BLOCO 2 - CADASTRO E LISTAGEM DE EQUIPES (Requisitos 02 e 03)
# ============================================================

def buscar_equipe(equipes, codigo):
    """
    Busca convencional (iterativa) de uma equipe pelo código.

    Parâmetros:
        equipes (list): lista de equipes.
        codigo (int): código procurado.

    Retorno:
        dict | None: a equipe encontrada ou None se não existir.
    """
    for equipe in equipes:
        if equipe["codigo"] == codigo:
            return equipe
    return None


def nome_existe(equipes, nome, codigo_ignorado=None):
    """
    Verifica se já existe equipe com o nome informado, sem diferenciar maiúsculas e minúsculas.

    Parâmetros:
        equipes (list): lista de equipes.
        nome (str): nome a verificar.
        codigo_ignorado (int | None): código de uma equipe que não entra na comparação
            (usado na alteração, para a equipe não conflitar com o próprio nome).

    Retorno:
        bool: True se o nome já estiver em uso por outra equipe.
    """
    for equipe in equipes:
        if equipe["nome"].lower() == nome.lower() and equipe["codigo"] != codigo_ignorado:
            return True
    return False


def cadastrar_equipe(equipes):
    """
    Cadastra uma nova equipe com indicadores zerados.

    Parâmetros:
        equipes (list): lista de equipes; recebe a nova equipe no final.

    Retorno:
        bool: True se cadastrou, False se alguma regra impediu.
    """
    print("\n--- CADASTRO DE EQUIPE ---")
    # Limite de 5 dígitos mantém as colunas da matriz alinhadas.
    codigo = ler_inteiro("Código da equipe (1 a 99999): ", 1, 99999)
    if buscar_equipe(equipes, codigo) is not None:
        print(f"Erro: já existe uma equipe com o código {codigo}.")
        return False

    nome = ler_texto("Nome da equipe: ")
    if nome_existe(equipes, nome):
        print(f"Erro: já existe uma equipe chamada '{nome}'.")
        return False

    cidade = ler_texto("Cidade de origem: ")
    treinador = ler_texto("Nome do treinador: ")

    # Variável composta: dicionário com dados cadastrais e indicadores zerados.
    equipe = {
        "codigo": codigo, "nome": nome, "cidade": cidade, "treinador": treinador,
        "pj": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "sg": 0, "pts": 0,
    }
    equipes.append(equipe)
    print(f"Equipe '{nome}' cadastrada com sucesso.")
    return True


def listar_equipes(equipes):
    """
    Lista as equipes na ordem de cadastro (código, nome, cidade, treinador).

    Parâmetros:
        equipes (list): lista de equipes.

    Retorno: nenhum.
    """
    if len(equipes) == 0:
        print("Nenhuma equipe cadastrada.")
        return
    print("\nEQUIPES CADASTRADAS")
    print(f"{'Código':<8}{'Nome':<22}{'Cidade':<22}{'Treinador'}")
    for equipe in equipes:
        # [:21] corta textos longos para não desalinhar as colunas.
        print(f"{equipe['codigo']:<8}{equipe['nome'][:21]:<22}{equipe['cidade'][:21]:<22}{equipe['treinador']}")


# ============================================================
# BLOCO 3 - REGISTRO DE PARTIDAS E ESTATÍSTICAS (Requisitos 04 e 05)
# ============================================================

def confronto_existe(partidas, mandante, visitante):
    """
    Verifica se a combinação mandante x visitante já foi registrada.
    O mando invertido (visitante x mandante) é outro confronto e não conta.

    Parâmetros:
        partidas (list): lista de partidas.
        mandante (int): código do mandante.
        visitante (int): código do visitante.

    Retorno:
        bool: True se o confronto já existir.
    """
    for partida in partidas:
        if partida["mandante"] == mandante and partida["visitante"] == visitante:
            return True
    return False


def atualizar_estatisticas(equipe, gols_pro, gols_contra):
    """
    Atualiza os indicadores de UMA equipe após uma partida.
    O dicionário é alterado diretamente (a função recebe a referência dele).

    Parâmetros:
        equipe (dict): equipe a atualizar.
        gols_pro (int): gols marcados pela equipe na partida.
        gols_contra (int): gols sofridos pela equipe na partida.

    Retorno: nenhum.
    """
    equipe["pj"] += 1
    equipe["gp"] += gols_pro
    equipe["gc"] += gols_contra
    equipe["sg"] = equipe["gp"] - equipe["gc"]  # SG = GP - GC

    if gols_pro > gols_contra:
        equipe["v"] += 1
        equipe["pts"] += PONTOS_VITORIA
    elif gols_pro == gols_contra:
        equipe["e"] += 1
        equipe["pts"] += PONTOS_EMPATE
    else:
        equipe["d"] += 1
        equipe["pts"] += PONTOS_DERROTA


def registrar_partida(equipes, partidas):
    """
    Registra uma partida após validar todas as regras e atualiza as duas equipes.

    Parâmetros:
        equipes (list): lista de equipes.
        partidas (list): lista de partidas; recebe a nova partida no final.

    Retorno:
        bool: True se registrou, False se alguma regra impediu.
    """
    print("\n--- REGISTRO DE PARTIDA ---")
    if len(equipes) < 2:
        print("Erro: cadastre pelo menos duas equipes antes de registrar partidas.")
        return False

    codigo_mandante = ler_inteiro("Código da equipe mandante: ")
    mandante = buscar_equipe(equipes, codigo_mandante)
    if mandante is None:
        print(f"Erro: não existe equipe com o código {codigo_mandante}.")
        return False

    codigo_visitante = ler_inteiro("Código da equipe visitante: ")
    if codigo_visitante == codigo_mandante:
        print("Erro: uma equipe não pode enfrentar a si mesma.")
        return False
    visitante = buscar_equipe(equipes, codigo_visitante)
    if visitante is None:
        print(f"Erro: não existe equipe com o código {codigo_visitante}.")
        return False

    if confronto_existe(partidas, codigo_mandante, codigo_visitante):
        print(f"Erro: o confronto {mandante['nome']} x {visitante['nome']} já foi registrado.")
        return False

    # minimo=0: gols negativos fazem a função pedir o valor de novo.
    # maximo=99: placar realista e colunas da matriz alinhadas.
    gols_mandante = ler_inteiro(f"Gols de {mandante['nome']}: ", 0, 99)
    gols_visitante = ler_inteiro(f"Gols de {visitante['nome']}: ", 0, 99)

    # Cada equipe é atualizada do seu ponto de vista: gols pró e contra trocam de lugar.
    atualizar_estatisticas(mandante, gols_mandante, gols_visitante)
    atualizar_estatisticas(visitante, gols_visitante, gols_mandante)

    partidas.append({
        "mandante": codigo_mandante, "visitante": codigo_visitante,
        "gols_mandante": gols_mandante, "gols_visitante": gols_visitante,
    })

    if gols_mandante > gols_visitante:
        print(f"Partida registrada: vitória de {mandante['nome']}.")
    elif gols_mandante < gols_visitante:
        print(f"Partida registrada: vitória de {visitante['nome']}.")
    else:
        print("Partida registrada: empate.")
    return True


# ============================================================
# BLOCO 4 - CONSULTAS, CLASSIFICAÇÃO E RESUMO (Requisitos 06 a 09)
# ============================================================

def formatar_saldo(saldo):
    """
    Formata o saldo de gols com sinal: +4, 0, -2.

    Parâmetros:
        saldo (int): saldo de gols.

    Retorno:
        str: saldo formatado.
    """
    if saldo > 0:
        return f"+{saldo}"
    return str(saldo)


def consultar_equipe(equipes):
    """
    Pede um código e mostra o relatório de desempenho da equipe.

    Parâmetros:
        equipes (list): lista de equipes.

    Retorno: nenhum.
    """
    codigo = ler_inteiro("Código da equipe: ")
    equipe = buscar_equipe(equipes, codigo)
    if equipe is None:
        print(f"Não existe equipe cadastrada com o código {codigo}.")
        return
    print(LINHA)
    print("DESEMPENHO DA EQUIPE")
    print(LINHA)
    print(f"Código: {equipe['codigo']}")
    print(f"Equipe: {equipe['nome']}")
    print(f"Cidade: {equipe['cidade']}")
    print(f"Treinador: {equipe['treinador']}")
    print(f"Partidas jogadas: {equipe['pj']}")
    print(f"Vitórias: {equipe['v']}")
    print(f"Empates: {equipe['e']}")
    print(f"Derrotas: {equipe['d']}")
    print(f"Gols marcados: {equipe['gp']}")
    print(f"Gols sofridos: {equipe['gc']}")
    print(f"Saldo de gols: {formatar_saldo(equipe['sg'])}")
    print(f"Pontos conquistados: {equipe['pts']}")
    print(LINHA)


def descrever_partida(equipes, partida):
    """
    Monta o texto de uma partida no formato "Atlético Vale 3 x 1 União FC".

    Parâmetros:
        equipes (list): lista de equipes (para trocar código por nome).
        partida (dict): partida a descrever.

    Retorno:
        str: texto da partida.
    """
    # Equipes com partida não podem ser excluídas, então a busca sempre encontra.
    mandante = buscar_equipe(equipes, partida["mandante"])
    visitante = buscar_equipe(equipes, partida["visitante"])
    return (f"{mandante['nome']} {partida['gols_mandante']} x "
            f"{partida['gols_visitante']} {visitante['nome']}")


def listar_resultados(equipes, partidas):
    """
    Lista todas as partidas registradas, na ordem de registro.

    Parâmetros:
        equipes (list): lista de equipes.
        partidas (list): lista de partidas.

    Retorno: nenhum.
    """
    if len(partidas) == 0:
        print("Nenhuma partida registrada.")
        return
    print("\nRESULTADOS REGISTRADOS")
    for partida in partidas:
        print(descrever_partida(equipes, partida))


def chave_classificacao(equipe):
    """
    Chave de ordenação da classificação. O sorted() compara as tuplas da esquerda para a direita.
    Os números ficam negativos para que o maior venha primeiro; o nome fica no fim, em ordem alfabética.

    Parâmetros:
        equipe (dict): equipe.

    Retorno:
        tuple: (-PTS, -V, -SG, -GP, nome).
    """
    return (-equipe["pts"], -equipe["v"], -equipe["sg"], -equipe["gp"], chave_nome(equipe["nome"]))


def gerar_classificacao(equipes):
    """
    Gera a classificação sem alterar a lista original: sorted() devolve uma NOVA lista.

    Parâmetros:
        equipes (list): lista de equipes.

    Retorno:
        list: equipes ordenadas pelos critérios PTS, V, SG, GP e nome.
    """
    return sorted(equipes, key=chave_classificacao)


def exibir_classificacao(equipes):
    """
    Mostra a tabela de classificação.

    Parâmetros:
        equipes (list): lista de equipes.

    Retorno: nenhum.
    """
    if len(equipes) == 0:
        print("Nenhuma equipe cadastrada.")
        return
    print("\nCLASSIFICAÇÃO")
    print(f"{'Pos.':<6}{'Equipe':<22}{'PJ':>4}{'V':>4}{'E':>4}{'D':>4}{'GP':>4}{'GC':>4}{'SG':>5}{'PTS':>5}")
    posicao = 1
    for equipe in gerar_classificacao(equipes):
        print(f"{str(posicao) + 'º':<6}{equipe['nome'][:21]:<22}{equipe['pj']:>4}{equipe['v']:>4}"
              f"{equipe['e']:>4}{equipe['d']:>4}{equipe['gp']:>4}{equipe['gc']:>4}"
              f"{formatar_saldo(equipe['sg']):>5}{equipe['pts']:>5}")
        posicao += 1


def lista_gols(partidas):
    """
    Monta a lista com o total de gols de cada partida (usada nas somas iterativa e recursiva).

    Parâmetros:
        partidas (list): lista de partidas.

    Retorno:
        list: [gols da partida 1, gols da partida 2, ...].
    """
    gols = []
    for partida in partidas:
        gols.append(partida["gols_mandante"] + partida["gols_visitante"])
    return gols


def somar_gols_iterativo(gols):
    """
    Soma os gols com repetição convencional (for). Serve de comparação com a versão recursiva.

    Parâmetros:
        gols (list): total de gols de cada partida.

    Retorno:
        int: soma dos gols.
    """
    total = 0
    for gols_partida in gols:
        total += gols_partida
    return total


def contar_resultados(partidas):
    """
    Conta vitórias de mandantes, vitórias de visitantes e empates.

    Parâmetros:
        partidas (list): lista de partidas.

    Retorno:
        tuple: (vitorias_mandante, vitorias_visitante, empates).
    """
    vitorias_mandante = 0
    vitorias_visitante = 0
    empates = 0
    for partida in partidas:
        if partida["gols_mandante"] > partida["gols_visitante"]:
            vitorias_mandante += 1
        elif partida["gols_mandante"] < partida["gols_visitante"]:
            vitorias_visitante += 1
        else:
            empates += 1
    return vitorias_mandante, vitorias_visitante, empates


def resumo_campeonato(equipes, partidas):
    """
    Mostra o resumo geral: equipes, partidas, gols, média, empates e partidas com vencedor.

    Parâmetros:
        equipes (list): lista de equipes.
        partidas (list): lista de partidas.

    Retorno: nenhum.
    """
    total_partidas = len(partidas)
    total_gols = somar_gols_iterativo(lista_gols(partidas))
    vitorias_mandante, vitorias_visitante, empates = contar_resultados(partidas)

    print(LINHA)
    print("RESUMO DO CAMPEONATO")
    print(LINHA)
    print(f"Equipes cadastradas: {len(equipes)}")
    print(f"Partidas realizadas: {total_partidas}")
    print(f"Gols marcados: {total_gols}")
    if total_partidas == 0:
        # Evita divisão por zero.
        print("Média de gols por partida: ainda não há partidas para calcular.")
    else:
        print(f"Média de gols por partida: {total_gols / total_partidas:.2f}")
    print(f"Partidas empatadas: {empates}")
    print(f"Partidas com vencedor: {vitorias_mandante + vitorias_visitante}")
    print(LINHA)


# ============================================================
# BLOCO 5 - ALTERAÇÃO E EXCLUSÃO DE EQUIPES (Requisito 10)
# ============================================================

def alterar_equipe(equipes):
    """
    Altera nome, cidade ou treinador de uma equipe.
    O código e as estatísticas não são editáveis.

    Parâmetros:
        equipes (list): lista de equipes.

    Retorno: nenhum.
    """
    codigo = ler_inteiro("Código da equipe a alterar: ")
    equipe = buscar_equipe(equipes, codigo)
    if equipe is None:
        print(f"Não existe equipe cadastrada com o código {codigo}.")
        return

    opcao = ""
    while opcao != "0":
        print(f"\nEquipe {equipe['codigo']}: {equipe['nome']} | {equipe['cidade']} | {equipe['treinador']}")
        print("1 - Nome")
        print("2 - Cidade")
        print("3 - Treinador")
        print("0 - Concluir alteração")
        opcao = input("Campo a alterar: ").strip()
        match opcao:
            case "1":
                novo_nome = ler_texto("Novo nome: ")
                # Ignora a própria equipe: permite trocar só maiúsculas/minúsculas do nome.
                if nome_existe(equipes, novo_nome, equipe["codigo"]):
                    print(f"Erro: já existe outra equipe chamada '{novo_nome}'.")
                else:
                    equipe["nome"] = novo_nome
                    print("Nome alterado.")
            case "2":
                equipe["cidade"] = ler_texto("Nova cidade: ")
                print("Cidade alterada.")
            case "3":
                equipe["treinador"] = ler_texto("Novo treinador: ")
                print("Treinador alterado.")
            case "0":
                print("Alteração concluída.")
            case _:
                print("Erro: opção inválida.")


def excluir_equipe(equipes):
    """
    Exclui uma equipe após confirmação. Equipes que já jogaram não podem ser excluídas.

    Parâmetros:
        equipes (list): lista de equipes.

    Retorno:
        bool: True se excluiu, False caso contrário.
    """
    codigo = ler_inteiro("Código da equipe a excluir: ")
    equipe = buscar_equipe(equipes, codigo)
    if equipe is None:
        print(f"Não existe equipe cadastrada com o código {codigo}.")
        return False
    # PJ só cresce ao registrar partida, então PJ > 0 significa que a equipe tem partidas.
    if equipe["pj"] > 0:
        print(f"Erro: '{equipe['nome']}' já participou de partidas e não pode ser excluída.")
        return False

    # Repete até a resposta ser clara, para não cancelar por engano (ex.: "SIM").
    resposta = ""
    while resposta not in ("S", "SIM", "N", "NAO", "NÃO"):
        resposta = input(f"Confirma a exclusão de '{equipe['nome']}'? (S/N): ").strip().upper()
    if resposta in ("S", "SIM"):
        equipes.remove(equipe)
        print("Equipe excluída.")
        return True
    print("Exclusão cancelada.")
    return False


# ============================================================
# BLOCO 6 - MATRIZES DE CONFRONTOS (Requisito 11)
# ============================================================

def gerar_matrizes(equipes, partidas):
    """
    Constrói as duas matrizes de confrontos com listas aninhadas.
    Linha = mandante, coluna = visitante, ambas na ordem crescente dos códigos.
    -1 = confronto sem resultado (inclui a diagonal principal).

    Parâmetros:
        equipes (list): lista de equipes.
        partidas (list): lista de partidas.

    Retorno:
        tuple: (codigos, gols_marcados, gols_sofridos)
            codigos: lista de códigos que dá a ordem das linhas e colunas;
            gols_marcados: matriz com os gols do mandante;
            gols_sofridos: matriz com os gols sofridos pelo mandante.
    """
    codigos = []
    for equipe in equipes:
        codigos.append(equipe["codigo"])
    codigos.sort()

    n = len(codigos)
    gols_marcados = []
    gols_sofridos = []
    for i in range(n):
        # Cada linha precisa ser uma lista NOVA; [[-1] * n] * n repetiria a mesma linha n vezes.
        gols_marcados.append([-1] * n)
        gols_sofridos.append([-1] * n)

    for partida in partidas:
        linha = codigos.index(partida["mandante"])
        coluna = codigos.index(partida["visitante"])
        gols_marcados[linha][coluna] = partida["gols_mandante"]
        gols_sofridos[linha][coluna] = partida["gols_visitante"]

    return codigos, gols_marcados, gols_sofridos


def exibir_matriz(titulo, codigos, matriz):
    """
    Mostra uma matriz em forma de tabela, com os códigos nas bordas.

    Parâmetros:
        titulo (str): título da matriz.
        codigos (list): códigos na ordem das linhas e colunas.
        matriz (list): lista de listas com os valores.

    Retorno: nenhum.
    """
    print(f"\n{titulo}")
    cabecalho = "M \\ V".rjust(8)
    for codigo in codigos:
        cabecalho += f"{codigo:>6}"
    print(cabecalho)
    for i in range(len(matriz)):
        linha = f"{codigos[i]:>8}"
        for j in range(len(matriz[i])):
            linha += f"{matriz[i][j]:>6}"
        print(linha)


def visualizar_matrizes(equipes, partidas):
    """
    Gera e mostra as duas matrizes de confrontos, com a legenda dos códigos.

    Parâmetros:
        equipes (list): lista de equipes.
        partidas (list): lista de partidas.

    Retorno: nenhum.
    """
    if len(equipes) < 2:
        print("Cadastre pelo menos duas equipes para gerar a matriz.")
        return
    codigos, gols_marcados, gols_sofridos = gerar_matrizes(equipes, partidas)

    print("\nLEGENDA (M = mandante na linha, V = visitante na coluna, -1 = sem resultado)")
    for codigo in codigos:
        print(f"{codigo}: {buscar_equipe(equipes, codigo)['nome']}")
    exibir_matriz("GOLS MARCADOS PELO MANDANTE", codigos, gols_marcados)
    exibir_matriz("GOLS SOFRIDOS PELO MANDANTE", codigos, gols_sofridos)


# ============================================================
# BLOCO 7 - ANÁLISE ESTATÍSTICA E RANKING (Requisitos 12 e 13)
# ============================================================

def calcular_aproveitamento(equipe):
    """
    Calcula o aproveitamento: A = PTS / (PJ x 3) x 100.

    Parâmetros:
        equipe (dict): equipe.

    Retorno:
        float: percentual de aproveitamento; 0 se a equipe não jogou (evita divisão por zero).
    """
    if equipe["pj"] == 0:
        return 0.0
    return equipe["pts"] / (equipe["pj"] * PONTOS_VITORIA) * 100


def media_gols_sofridos(equipe):
    """
    Calcula a média de gols sofridos por partida.

    Parâmetros:
        equipe (dict): equipe que já jogou (PJ > 0).

    Retorno:
        float: GC / PJ.
    """
    return equipe["gc"] / equipe["pj"]


def obter_gols_marcados(equipe):
    """
    Devolve os gols marcados (GP). Passada como parâmetro para escolher_destaque().

    Parâmetros:
        equipe (dict): equipe.

    Retorno:
        int: GP.
    """
    return equipe["gp"]


def obter_saldo(equipe):
    """
    Devolve o saldo de gols (SG). Passada como parâmetro para escolher_destaque().

    Parâmetros:
        equipe (dict): equipe.

    Retorno:
        int: SG.
    """
    return equipe["sg"]


def equipes_que_jogaram(equipes):
    """
    Filtra as equipes com pelo menos uma partida.

    Parâmetros:
        equipes (list): lista de equipes.

    Retorno:
        list: nova lista só com as equipes de PJ > 0.
    """
    resultado = []
    for equipe in equipes:
        if equipe["pj"] > 0:
            resultado.append(equipe)
    return resultado


def escolher_destaque(candidatas, obter_valor, maior_e_melhor=True):
    """
    Escolhe a melhor equipe por um indicador. Em caso de empate, vence o nome em ordem alfabética.

    Parâmetros:
        candidatas (list): equipes que concorrem.
        obter_valor (function): função que recebe uma equipe e devolve o valor do indicador.
        maior_e_melhor (bool): True quando o maior valor vence (ataque); False quando o menor vence (defesa).

    Retorno:
        dict | None: equipe destaque, ou None se a lista estiver vazia.
    """
    destaque = None
    valor_destaque = 0
    for equipe in candidatas:
        valor = obter_valor(equipe)
        if destaque is None:
            e_melhor = True
        elif valor == valor_destaque:
            e_melhor = chave_nome(equipe["nome"]) < chave_nome(destaque["nome"])
        elif maior_e_melhor:
            e_melhor = valor > valor_destaque
        else:
            e_melhor = valor < valor_destaque
        if e_melhor:
            destaque = equipe
            valor_destaque = valor
    return destaque


def total_gols_partida(partida):
    """
    Soma os gols das duas equipes numa partida.

    Parâmetros:
        partida (dict): partida.

    Retorno:
        int: gols do mandante + gols do visitante.
    """
    return partida["gols_mandante"] + partida["gols_visitante"]


def diferenca_gols(partida):
    """
    Calcula a diferença absoluta de gols de uma partida.

    Parâmetros:
        partida (dict): partida.

    Retorno:
        int: |gols do mandante - gols do visitante|.
    """
    return abs(partida["gols_mandante"] - partida["gols_visitante"])


def partida_destaque(partidas, obter_valor):
    """
    Encontra a partida com o maior valor de um indicador.
    No empate, fica a partida registrada primeiro (critério cronológico): o desempate por nome
    do enunciado vale para equipes, e uma partida envolve dois nomes.

    Parâmetros:
        partidas (list): lista de partidas.
        obter_valor (function): total_gols_partida ou diferenca_gols.

    Retorno:
        dict | None: partida destaque, ou None se não houver partidas.
    """
    destaque = None
    for partida in partidas:
        if destaque is None or obter_valor(partida) > obter_valor(destaque):
            destaque = partida
    return destaque


def analise_estatistica(equipes, partidas):
    """
    Mostra o relatório estatístico: média, maior goleada, melhor ataque, melhor defesa,
    maior saldo, maior aproveitamento, percentual de empates e total de gols.

    Parâmetros:
        equipes (list): lista de equipes.
        partidas (list): lista de partidas.

    Retorno: nenhum.
    """
    if len(partidas) == 0:
        print("Nenhuma partida registrada: não há dados suficientes para a análise estatística.")
        return

    total_partidas = len(partidas)
    total_gols = somar_gols_iterativo(lista_gols(partidas))
    empates = contar_resultados(partidas)[2]
    jogaram = equipes_que_jogaram(equipes)

    goleada = partida_destaque(partidas, diferenca_gols)
    ataque = escolher_destaque(jogaram, obter_gols_marcados)
    defesa = escolher_destaque(jogaram, media_gols_sofridos, False)
    saldo = escolher_destaque(jogaram, obter_saldo)
    aproveitamento = escolher_destaque(jogaram, calcular_aproveitamento)

    print(LINHA)
    print("ANÁLISE ESTATÍSTICA")
    print(LINHA)
    print(f"Média de gols por partida: {total_gols / total_partidas:.2f}")
    if diferenca_gols(goleada) == 0:
        print("Maior goleada: todas as partidas terminaram empatadas.")
    else:
        print(f"Maior goleada: {descrever_partida(equipes, goleada)}")
    print(f"Melhor ataque: {ataque['nome']} ({ataque['gp']} gols)")
    print(f"Melhor defesa: {defesa['nome']} ({media_gols_sofridos(defesa):.2f} gols sofridos por jogo)")
    if saldo["sg"] > 0:
        print(f"Maior saldo de gols: {saldo['nome']} ({formatar_saldo(saldo['sg'])})")
    else:
        print("Maior saldo de gols: nenhuma equipe com saldo positivo.")
    print(f"Maior aproveitamento: {aproveitamento['nome']} ({calcular_aproveitamento(aproveitamento):.1f}%)")
    print(f"Percentual de empates: {empates / total_partidas * 100:.1f}%")
    print(f"Total de gols: {total_gols}")
    print(LINHA)


def chave_ranking(equipe):
    """
    Chave de ordenação do ranking: aproveitamento, vitórias e saldo (decrescentes), depois nome.

    Parâmetros:
        equipe (dict): equipe.

    Retorno:
        tuple: (-aproveitamento, -V, -SG, nome).
    """
    return (-calcular_aproveitamento(equipe), -equipe["v"], -equipe["sg"], chave_nome(equipe["nome"]))


def ranking_aproveitamento(equipes):
    """
    Mostra o ranking de aproveitamento, só com as equipes que já jogaram.
    Usa sorted(), então a lista original não muda.

    Parâmetros:
        equipes (list): lista de equipes.

    Retorno: nenhum.
    """
    jogaram = equipes_que_jogaram(equipes)
    if len(jogaram) == 0:
        print("Nenhuma equipe disputou partidas ainda: ranking indisponível.")
        return
    print("\nRANKING DE APROVEITAMENTO")
    print(f"{'Pos.':<6}{'Código':<8}{'Equipe':<22}{'PJ':>4}{'PTS':>5}{'%':>8}")
    posicao = 1
    for equipe in sorted(jogaram, key=chave_ranking):
        print(f"{str(posicao) + 'º':<6}{equipe['codigo']:<8}{equipe['nome'][:21]:<22}"
              f"{equipe['pj']:>4}{equipe['pts']:>5}{calcular_aproveitamento(equipe):>7.1f}%")
        posicao += 1


# ============================================================
# BLOCO 8 - RECURSIVIDADE (Requisitos 14 e 15)
# ============================================================

def buscar_equipe_recursivo(equipes, codigo, indice=0):
    """
    Busca uma equipe pelo código usando recursividade, sem for nem while.

    Parâmetros:
        equipes (list): lista de equipes.
        codigo (int): código procurado.
        indice (int): posição da lista verificada nesta chamada (começa em 0).

    Retorno:
        dict | None: a equipe encontrada ou None.
    """
    # Caso-base 1: passou do fim da lista, a equipe não existe.
    if indice >= len(equipes):
        return None
    # Caso-base 2: encontrou a equipe nesta posição.
    if equipes[indice]["codigo"] == codigo:
        return equipes[indice]
    # Chamada recursiva: verifica a próxima posição.
    return buscar_equipe_recursivo(equipes, codigo, indice + 1)


def comparar_buscas(equipes):
    """
    Executa a busca recursiva e a convencional para o mesmo código e compara os resultados.

    Parâmetros:
        equipes (list): lista de equipes.

    Retorno: nenhum.
    """
    codigo = ler_inteiro("Código da equipe a buscar: ")
    try:
        resultado_recursivo = buscar_equipe_recursivo(equipes, codigo, 0)
    except RecursionError:
        # O Python limita a cerca de 1000 chamadas recursivas aninhadas.
        print("Erro: equipes demais para a busca recursiva (limite de recursão do Python).")
        return
    resultado_convencional = buscar_equipe(equipes, codigo)

    if resultado_recursivo is None:
        print("Busca recursiva: None (equipe não encontrada).")
    else:
        print(f"Busca recursiva: {resultado_recursivo['codigo']} - {resultado_recursivo['nome']}")
    if resultado_convencional is None:
        print("Busca convencional: None (equipe não encontrada).")
    else:
        print(f"Busca convencional: {resultado_convencional['codigo']} - {resultado_convencional['nome']}")

    # "is" confirma que as duas buscas devolveram o MESMO objeto (ou ambas None).
    if resultado_recursivo is resultado_convencional:
        print("As duas buscas retornaram o mesmo resultado.")
    else:
        print("Atenção: as buscas retornaram resultados diferentes.")


def somar_gols_recursivo(gols, indice=0):
    """
    Soma os gols de todas as partidas usando recursividade, sem for nem while.
    Cada chamada processa um elemento (o da posição indice) e delega o restante.

    Parâmetros:
        gols (list): total de gols de cada partida.
        indice (int): posição processada nesta chamada (começa em 0).

    Retorno:
        int: soma dos elementos de indice até o fim da lista.
    """
    # Caso-base: passou do fim da lista, não há mais nada a somar.
    if indice >= len(gols):
        return 0
    # Elemento atual + soma recursiva do restante.
    return gols[indice] + somar_gols_recursivo(gols, indice + 1)


def comparar_somas(partidas):
    """
    Calcula o total de gols do campeonato por recursão e por repetição, e compara.

    Parâmetros:
        partidas (list): lista de partidas.

    Retorno: nenhum.
    """
    if len(partidas) == 0:
        print("Nenhuma partida registrada: total de gols = 0.")
        return
    gols = lista_gols(partidas)
    try:
        total_recursivo = somar_gols_recursivo(gols)
    except RecursionError:
        # O Python limita a cerca de 1000 chamadas recursivas aninhadas.
        print("Erro: partidas demais para a soma recursiva (limite de recursão do Python).")
        return
    total_iterativo = somar_gols_iterativo(gols)
    print(f"Gols por partida: {gols}")
    print(f"Total de gols do campeonato (recursão): {total_recursivo}")
    print(f"Total de gols do campeonato (repetição): {total_iterativo}")
    if total_recursivo == total_iterativo:
        print("Os dois métodos chegaram ao mesmo total.")
    else:
        print("Atenção: os totais são diferentes.")


# ============================================================
# BLOCO 9 - RELATÓRIO CONSOLIDADO E PROGRAMA PRINCIPAL (Requisitos 16 e 17)
# ============================================================

def relatorio_consolidado(equipes, partidas):
    """
    Mostra o relatório gerencial consolidado do campeonato.

    Parâmetros:
        equipes (list): lista de equipes.
        partidas (list): lista de partidas.

    Retorno: nenhum.
    """
    total_partidas = len(partidas)
    total_gols = somar_gols_iterativo(lista_gols(partidas))

    print(LINHA)
    print("RELATÓRIO CONSOLIDADO")
    print(LINHA)
    print(f"Equipes cadastradas: {len(equipes)}")
    print(f"Partidas realizadas: {total_partidas}")
    print(f"Gols marcados: {total_gols}")
    if total_partidas == 0:
        # Sem partidas não há média, líder nem destaques: evita divisão por zero.
        print("Ainda não há partidas registradas: média, resultados, líder e")
        print("destaques não podem ser calculados.")
        print(LINHA)
        return

    vitorias_mandante, vitorias_visitante, empates = contar_resultados(partidas)
    jogaram = equipes_que_jogaram(equipes)
    lider = gerar_classificacao(equipes)[0]
    ataque = escolher_destaque(jogaram, obter_gols_marcados)
    defesa = escolher_destaque(jogaram, media_gols_sofridos, False)
    aproveitamento = escolher_destaque(jogaram, calcular_aproveitamento)
    mais_gols = partida_destaque(partidas, total_gols_partida)
    maior_diferenca = partida_destaque(partidas, diferenca_gols)

    print(f"Média de gols por partida: {total_gols / total_partidas:.2f}")
    print(f"Vitórias dos mandantes: {vitorias_mandante}")
    print(f"Vitórias dos visitantes: {vitorias_visitante}")
    print(f"Empates: {empates}")
    print(f"Líder da classificação: {lider['nome']} ({lider['pts']} pontos)")
    print(f"Melhor ataque: {ataque['nome']} ({ataque['gp']} gols)")
    print(f"Melhor defesa: {defesa['nome']} ({media_gols_sofridos(defesa):.2f} gols sofridos por jogo)")
    print(f"Maior aproveitamento: {aproveitamento['nome']} ({calcular_aproveitamento(aproveitamento):.1f}%)")
    print(f"Partida com mais gols: {descrever_partida(equipes, mais_gols)} "
          f"({total_gols_partida(mais_gols)} gols)")
    if diferenca_gols(maior_diferenca) == 0:
        print("Partida com maior diferença: todas as partidas terminaram empatadas.")
    else:
        print(f"Partida com maior diferença: {descrever_partida(equipes, maior_diferenca)} "
              f"({diferenca_gols(maior_diferenca)} gols de diferença)")
    print(LINHA)


def main():
    """
    Laço principal: mostra o menu e executa a opção escolhida até o usuário digitar 0.
    Usa as listas globais equipes e partidas, passando-as como parâmetro às funções.

    Parâmetros: nenhum.
    Retorno: nenhum.
    """
    try:
        executar_menu()
    except (EOFError, KeyboardInterrupt):
        # Ctrl+D / Ctrl+C: encerra sem mostrar erro do Python.
        print("\nEncerrando o ChampPy. Até logo!")


def executar_menu():
    """
    Mostra o menu e executa a opção escolhida até o usuário digitar 0.

    Parâmetros: nenhum.
    Retorno: nenhum.
    """
    while True:
        exibir_menu()
        opcao = input("Informe a opção desejada: ").strip()
        match opcao:
            case "1":
                cadastrar_equipe(equipes)
            case "2":
                listar_equipes(equipes)
            case "3":
                registrar_partida(equipes, partidas)
            case "4":
                consultar_equipe(equipes)
            case "5":
                listar_resultados(equipes, partidas)
            case "6":
                exibir_classificacao(equipes)
            case "7":
                resumo_campeonato(equipes, partidas)
            case "8":
                alterar_equipe(equipes)
            case "9":
                excluir_equipe(equipes)
            case "10":
                visualizar_matrizes(equipes, partidas)
            case "11":
                analise_estatistica(equipes, partidas)
            case "12":
                ranking_aproveitamento(equipes)
            case "13":
                comparar_buscas(equipes)
            case "14":
                comparar_somas(partidas)
            case "15":
                relatorio_consolidado(equipes, partidas)
            case "0":
                print("Encerrando o ChampPy. Até logo!")
                break
            case _:
                print("Erro: opção inválida. Escolha um número de 0 a 15.")


# Só inicia o menu quando o arquivo é executado diretamente.
if __name__ == "__main__":
    main()
