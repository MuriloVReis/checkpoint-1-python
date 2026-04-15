import random
from datetime import datetime as dt
import os
# ── ANSI ──────────────────────────────────────────────────────────────────────
RESET   = "\033[0m"
BOLD    = "\033[1m"
RED     = "\033[31m"
GREEN   = "\033[32m"
YELLOW  = "\033[33m"
BLUE    = "\033[34m"
MAGENTA = "\033[35m"
CYAN    = "\033[36m"
WHITE   = "\033[37m"
# ──────────────────────────────────────────────────────────────────────────────

def deseja_continuar():
    while True:
        print(f"\n{CYAN}Deseja Continuar?{RESET}")
        print(f" {GREEN}[1]{RESET} - Sim")
        print(f" {RED}[2]{RESET} - Nao")
        escolha = input(f"\n{WHITE}Escolha uma opcao: {RESET}")

        if escolha == "1":
            return True
        elif escolha == "2":
            return False
        else:
            print(f"\n{RED}Opção inválida! Digite 1 ou 2.{RESET}")
yugioh_monstros = {
    "Blue-Eyes White Dragon": {
        "tipo": "Dragon",
        "atributo": "LIGHT",
        "ataque": 3000,
        "defesa": 2500
    },
    "Dark Magician": {
        "tipo": "Spellcaster",
        "atributo": "DARK",
        "ataque": 2500,
        "defesa": 2100
    },
    "Red-Eyes Black Dragon": {
        "tipo": "Dragon",
        "atributo": "DARK",
        "ataque": 2400,
        "defesa": 2000
    },
    "Summoned Skull": {
        "tipo": "Fiend",
        "atributo": "DARK",
        "ataque": 2500,
        "defesa": 1200
    },
    "Exodia the Forbidden One": {
        "tipo": "Spellcaster",
        "atributo": "DARK",
        "ataque": 1000,
        "defesa": 1000
    },
    "Obelisk the Tormentor": {
        "tipo": "Divine-Beast",
        "atributo": "DIVINE",
        "ataque": 4000,
        "defesa": 4000
    },
    "Slifer the Sky Dragon": {
        "tipo": "Divine-Beast",
        "atributo": "DIVINE",
        "ataque": "?",  # depende da mão
        "defesa": "?"
    },
    "The Winged Dragon of Ra": {
        "tipo": "Divine-Beast",
        "atributo": "DIVINE",
        "ataque": "?",
        "defesa": "?"
    },
    "Dark Magician Girl": {
        "tipo": "Spellcaster",
        "atributo": "DARK",
        "ataque": 2000,
        "defesa": 1700
    },
    "Kuriboh": {
        "tipo": "Fiend",
        "atributo": "DARK",
        "ataque": 300,
        "defesa": 200
    }
}
pokemon_fofos = {
    "Pikachu": {
        "tipo": "Electric",
        "ataque": 55,
        "defesa": 40,
        "hp": 35,
        "aparicao": "Pikachu apareceu! Ele farejou o ar e te olhou com carinha de bobo. <(^.^)>"
    },
    "Eevee": {
        "tipo": "Normal",
        "ataque": 55,
        "defesa": 50,
        "hp": 55,
        "aparicao": "Eevee saltou dos arbustos! Ele inclinou a cabecinha e abanou o rabinho. (=^w^=)"
    },
    "Jigglypuff": {
        "tipo": "Normal/Fairy",
        "ataque": 45,
        "defesa": 20,
        "hp": 115,
        "aparicao": "Jigglypuff apareceu cantando! Cuidado... voce ja esta com sono? zzZZ (o_o)~♪"
    },
    "Togepi": {
        "tipo": "Fairy",
        "ataque": 20,
        "defesa": 65,
        "hp": 35,
        "aparicao": "Togepi saiu do ovo! Ele te olhou feliz e ficou todo animadinho. (*^▽^*)"
    },
    "Clefairy": {
        "tipo": "Fairy",
        "ataque": 45,
        "defesa": 48,
        "hp": 70,
        "aparicao": "Clefairy desceu da lua so pra te visitar! Que honra, hein. (★^O^★)"
    },
    "Snorlax": {
        "tipo": "Normal",
        "ataque": 110,
        "defesa": 65,
        "hp": 160,
        "aparicao": "Snorlax apareceu... ele bocejou, virou de lado e voltou a dormir. zzZZ (-_-)zzz"
    },
    "Mew": {
        "tipo": "Psychic",
        "ataque": 100,
        "defesa": 100,
        "hp": 100,
        "aparicao": "Mew apareceu flutuando! Ele deu uma voltinha no ar e piscou pra voce. (◕‿◕✿)"
    },
    "Squirtle": {
        "tipo": "Water",
        "ataque": 48,
        "defesa": 65,
        "hp": 44,
        "aparicao": "Squirtle saiu da agua! Ele ajustou o oculos escuro e te encarou estiloso. (•_•)b"
    },
    "Charmander": {
        "tipo": "Fire",
        "ataque": 52,
        "defesa": 43,
        "hp": 39,
        "aparicao": "Charmander apareceu! Ele balancou o rabinho com fogo e te deu um sorrisao. (>w<)"
    },
    "Bulbasaur": {
        "tipo": "Grass/Poison",
        "ataque": 49,
        "defesa": 49,
        "hp": 45,
        "aparicao": "Bulbasaur saiu do jardim! Ele te cheirou com o focinho e achou que voce e gente boa. (^-^)"
    }
}
frases = [
    "Disciplina vence motivação todos os dias.",
    "Feito é melhor que perfeito.",
    "Consistência constrói resultado inevitável.",
    "Você não precisa estar motivado, precisa estar comprometido.",
    "Pequenas ações diárias geram grandes resultados no longo prazo.",
    "Foco elimina 90% dos seus problemas.",
    "Se é importante, você encontra um jeito. Se não, uma desculpa.",
    "Resultados vêm de repetição, não de intensidade isolada.",
    "Pare de pensar demais e execute.",
    "A dor de hoje evita o arrependimento de amanhã.",
    "Quem faz o básico bem feito já está na frente da maioria.",
    "Tempo vai passar de qualquer forma. Use a seu favor.",
    "Você colhe exatamente o que pratica.",
    "Sem consistência, não existe progresso.",
    "Seu nível atual é reflexo direto dos seus hábitos.",
    "Ficar parado também é uma decisão — e custa caro.",
    "Clareza vem depois da ação, não antes.",
    "Menos planejamento, mais execução.",
    "A diferença entre quem consegue e quem não consegue é simples: ação.",
    "Se fosse fácil, todo mundo teria resultado."
]
lista = []
options = ''
usuario = str(input(f"\n{CYAN}Digite o seu nome meu amigo: {RESET}").strip())

while options != 'sair':
    print(f"\n{BOLD}{CYAN}============================={RESET}")
    print(f"{BOLD}{GREEN}Olá {usuario}{RESET}, Por favor, escolha uma das opcoes abaixo")
    print(f"{BOLD}{CYAN}============================={RESET}")
    print(f" {RED}[0]{RESET} - Para Encerrar o Programa.")
    print(f" {GREEN}[1]{RESET} - Para Cadastrar Um Item Em Uma Lista.")
    print(f" {GREEN}[2]{RESET} - Para Contar Quantos Itens Existem Na Lista.")
    print(f" {GREEN}[3]{RESET} - Para Mostrar o Horário Atual.")
    print(f" {GREEN}[4]{RESET} - Para Mostrar a Data de Hoje.")
    print(f" {YELLOW}[5]{RESET} - Para Exibir Uma Frase Motivacional.")
    print(f" {MAGENTA}[6]{RESET} - Para Exibir Um Monstro Poderoso de Yu-Gi-Oh!!.")
    print(f" {CYAN}[7]{RESET} - Para Exibir Um Monstro Fofo de Pókemon!!.")
    print(f" {WHITE}[8]{RESET} - Para Limpar o Terminal.\n")

    options = str(input(f"{WHITE}Digite uma opcao: {RESET}").strip())

    match options:
        case "0":
            options = "sair"
            continue

        case "1":
            continuacao_interna = ''
            while continuacao_interna != "2":
                produtos = str(input(f"\n{WHITE}Digite o item que voce deseja colocar na lista {GREEN}{usuario}{WHITE}: {RESET}"))
                lista.append(produtos)
                print(f"\n{GREEN}O item '{WHITE}{produtos}{GREEN}' foi adicionado com sucesso {usuario}.{RESET}\n")
                print(f"{CYAN}Deseja adicionar mais um item?{RESET}\n \n{GREEN}[1]{RESET} - Sim \n{RED}[2]{RESET} - Nao\n")
                continuacao_interna = str(input(f"{WHITE}Digite uma opcao: {RESET}"))

        case "2":
            print(f"\n{CYAN}A Quantidade de Items Existentes Na Lista é {BOLD}{GREEN}{len(lista)}{RESET}{CYAN}.{RESET}")

        case "3":
            agora = dt.now()
            print(f"\n{CYAN}O horário atual é: {BOLD}{WHITE}{agora.time()}{RESET}")

        case "4":
            agora = dt.now()
            print(f"\n{CYAN}A data de hoje é {BOLD}{WHITE}{agora.date()}{RESET}")

        case "5":
            continuacao_interna = ''
            while continuacao_interna != "2":
                print(f"\n{BOLD}{YELLOW}{random.choice(frases)}{RESET}")
                print(f"\n{WHITE}Deseja ler mais uma frase motivacional foda? seu perdedor{RESET}\n \n{GREEN}[1]{RESET} - Sim \n{RED}[2]{RESET} - Nao\n")
                continuacao_interna = str(input(f"{WHITE}Digite uma opcao: {RESET}"))

        case "6":
            continuacao_interna = ''
            while continuacao_interna != "2":
                nome, dados = random.choice(list(yugioh_monstros.items()))
                print(f"\n{BOLD}{MAGENTA}Monstro:{RESET} {WHITE}{nome}{RESET}")
                print(f"{MAGENTA}Tipo:{RESET} {dados['tipo']}")
                print(f"{MAGENTA}Atributo:{RESET} {dados['atributo']}")
                print(f"{MAGENTA}Ataque:{RESET} {RED}{dados['ataque']}{RESET}")
                print(f"{MAGENTA}Defesa:{RESET} {BLUE}{dados['defesa']}{RESET}")
                print(f"\n{CYAN}Deseja adicionar mais um item?{RESET}\n \n{GREEN}[1]{RESET} - Sim \n{RED}[2]{RESET} - Nao\n")
                continuacao_interna = str(input(f"{WHITE}Digite uma opcao: {RESET}"))

        case "7":
            continuacao_interna = ''
            while continuacao_interna != "2":
                nome, dados = random.choice(list(pokemon_fofos.items()))
                print(f"\n{BOLD}{YELLOW}★·.·´¯`·.·★ Pokemon Selvagem ★·.·´¯`·.·★{RESET}")
                print(f"\n{BOLD}{CYAN}{dados['aparicao']}{RESET}")
                print(f"\n{WHITE}  Nome  {RESET}» {BOLD}{CYAN}{nome}{RESET}")
                print(f"{WHITE}  Tipo  {RESET}» {YELLOW}{dados['tipo']}{RESET}")
                print(f"{WHITE}  HP    {RESET}» {GREEN}{'█' * (dados['hp'] // 20)} {dados['hp']}{RESET}")
                print(f"{WHITE}  Atk   {RESET}» {RED}{'▲' * (dados['ataque'] // 20)} {dados['ataque']}{RESET}")
                print(f"{WHITE}  Def   {RESET}» {BLUE}{'◆' * (dados['defesa'] // 20)} {dados['defesa']}{RESET}")
                print(f"\n{CYAN}Deseja encontrar outro Pokemon fofo?{RESET}\n \n{GREEN}[1]{RESET} - Sim \n{RED}[2]{RESET} - Nao\n")
                continuacao_interna = str(input(f"{WHITE}Digite uma opcao: {RESET}"))

        case "8":
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Seu terminal está limpo")
            continue

        case _:
            print(f"\n{RED}Opcao Invalida{RESET}")
            continue

    if options != "sair":
        continuar = deseja_continuar()

        if continuar == False:
            options = "sair"
            print(f"\n{RED}Encerrando o programa...{RESET}")
        else:
            print(f"\n{GREEN}Legal! Continue interagindo com o menu.{RESET}")