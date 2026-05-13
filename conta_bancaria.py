import json
import modulo_contabancaria as mcb

contas_cadastradas = {}
investimentos = {
    'Tesouro Direto':      {'rendimento': '12% a.a.', 'risco': 'Baixo',     'saldo': 0.0},
    'CDB':                 {'rendimento': '13% a.a.', 'risco': 'Baixo',     'saldo': 0.0},
    'Fundos Imobiliários': {'rendimento': '15% a.a.', 'risco': 'Médio',     'saldo': 0.0},
    'Ações':               {'rendimento': '20% a.a.', 'risco': 'Alto',      'saldo': 0.0},
    'Criptomoedas':        {'rendimento': '50% a.a.', 'risco': 'Muito Alto', 'saldo': 0.0}
}

def salvar_dados():
    contas_json = {}
    for id, conta in contas_cadastradas.items():
        contas_json[str(id)] = {
            'titular': conta.Titular,
            'senha':   conta.Senha,
            'saldo':   conta.Saldo,
        }
    dados = {
        'contas': contas_json,
        'investimentos': investimentos
    }
    with open('Dados_Contas_Bancárias.json', 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)


def carregar_dados():
    global investimentos
    try:
        with open('Dados_Contas_Bancárias.json', 'r', encoding='utf-8') as f:
            dados = json.load(f)
        for id, info in dados['contas'].items():
            conta = mcb.conta_bancaria(
                ID=int(id),
                Titular=info['titular'],
                Senha=info['senha'],
                Saldo=info['saldo'],
            )
            contas_cadastradas[int(id)] = conta
        investimentos = dados['investimentos']
    except (FileNotFoundError, json.JSONDecodeError):
        pass


def listar_contas():
    if not contas_cadastradas:
        print('\n' + 'NENHUMA CONTA CADASTRADA'.center(60))
        return
    print('\n', end='')
    mcb.linha('')
    print('\n' + 'CONTAS CADASTRADAS'.center(60) + '\n')
    for id, conta in contas_cadastradas.items():
        print(f'ID: {id} | Titular: {conta.Titular}')
    print('\n', end='')
    mcb.linha('')


def transferir(conta_origem):
    if conta_origem.Saldo == 0:
        print('\n', end='')
        mcb.linha('')
        print('\n' + 'VOCÊ NÃO POSSUI SALDO PARA TRANSFERIR!'.center(60))
        return
    if len(contas_cadastradas) < 2:
        print('\n', end='')
        mcb.linha('')
        print('\n' + 'NÃO HÁ OUTRAS CONTAS CADASTRADAS PARA TRANSFERIR!'.center(60))
        return
    print('\n', end='')
    mcb.linha('')
    print('\n' + 'CONTAS DISPONÍVEIS'.center(60) + '\n')
    for id, conta in contas_cadastradas.items():
        if id != conta_origem.ID:
            print(f'ID: {id} | Titular: {conta.Titular}')
    mcb.linha('')
    entrada_id = input('\nDigite o ID da Conta de Destino [CANCELAR Para Voltar]: ').strip()
    if entrada_id.upper() == 'CANCELAR':
        print('\n' + 'TRANSFERÊNCIA CANCELADA'.center(60))
        return
    try:
        id_destino = int(entrada_id)
        if id_destino not in contas_cadastradas:
            print('ERRO! Conta não Encontrada!')
            return
        if id_destino == conta_origem.ID:
            print('ERRO! Não é Possível Transferir Para a Própria Conta!')
            return
        entrada_valor = input(f'Qual o Valor da Transferência? SALDO DISPONÍVEL [R${conta_origem.Saldo:,.2f}] [CANCELAR Para Voltar]: R$').strip()
        if entrada_valor.upper() == 'CANCELAR':
            print('\n' + 'TRANSFERÊNCIA CANCELADA'.center(60))
            return
        valor = float(entrada_valor)
        valor = round(valor, 2)
        if valor <= 0:
            print('ERRO! Valor Inválido!')
            return
        if valor > conta_origem.Saldo:
            print('ERRO! Saldo Insuficiente!')
            return
        conta_destino = contas_cadastradas[id_destino]
        if conta_destino.Saldo + valor > 1000000:
            print('ERRO! Essa Transferência Excederia o Limite da Conta de Destino!')
            return
        conta_origem.Saldo = round(conta_origem.Saldo - valor, 2)
        conta_destino.Saldo = round(conta_destino.Saldo + valor, 2)
        print('\n', end='')
        mcb.linha('')
        print(f'\nTransferência de R${valor:,.2f} realizada com sucesso!')
        print(f'Destinatário: {conta_destino.Titular}')
        print(f'Seu Saldo Atual: R${conta_origem.Saldo:,.2f}\n')
        mcb.linha('')
        salvar_dados()
    except ValueError:
        print('ERRO! Valor Inválido!')


def menu_investimentos(conta):
    while True:
        print('\n', end='')
        mcb.linha('')
        print('\n' + 'INVESTIMENTOS DISPONÍVEIS'.center(60) + '\n')
        c = 0
        for nome, info in investimentos.items():
            c += 1
            print(f'{c}°: {nome} | Rendimento: {info["rendimento"]} | Risco: {info["risco"]} | Seu Saldo: R${info["saldo"]:,.2f}')
        print('\n', end='')
        mcb.linha('')
        print(f'\nSaldo em Conta: R${conta.Saldo:,.2f}\n')
        mcb.linha('')
        print('\n[1-5] Investir   [SAIR] Voltar\n')
        opcao = input('Escolha uma opção: ').strip().upper()
        if opcao == 'SAIR':
            break
        if not opcao.isdigit() or int(opcao) not in range(1, len(investimentos) + 1):
            print('ERRO! Opção Inválida!')
            continue
        nome_inv = list(investimentos.keys())[int(opcao) - 1]
        try:
            entrada_valor = input(f'Quanto Deseja Investir em {nome_inv}? [CANCELAR Para Voltar]: R$').strip()
            if entrada_valor.upper() == 'CANCELAR':
                print('\n' + 'INVESTIMENTO CANCELADO'.center(60))
                continue
            valor = float(entrada_valor)
            valor = round(valor, 2)
            if valor <= 0:
                print('ERRO! Valor Inválido!')
                continue
            if valor > conta.Saldo:
                print('ERRO! Saldo Insuficiente!')
                continue
            conta.Saldo = round(conta.Saldo - valor, 2)
            investimentos[nome_inv]['saldo'] = round(investimentos[nome_inv]['saldo'] + valor, 2)
            print('\n', end='')
            mcb.linha('')
            print(f'\nInvestimento de R${valor:,.2f} em {nome_inv} realizado!')
            print(f'Saldo em Conta: R${conta.Saldo:,.2f}\n')
            mcb.linha('')
            salvar_dados()
        except ValueError:
            print('ERRO! Valor Inválido!')


def menu_conta(conta):
    while True:
        print('\n', end='')
        mcb.linha('')
        print('\n' + f'Olá, {conta.Titular}'.center(60) + '\n')
        mcb.linha('')
        print('\n[CONTA]          Ver Saldo e Dados'
              '\n[DEPOSITAR]      Depositar Valor'
              '\n[SACAR]          Sacar Valor'
              '\n[TRANSFERIR]     Transferir Para Outra Conta'
              '\n[INVESTIR]       Aplicar em Investimentos'
              '\n[SENHA]          Redefinir Senha'
              '\n\n[SAIR]           Voltar ao Menu Principal\n')
        mcb.linha('')
        resposta = input('\nO Que Você Gostaria de Fazer?: ').strip().upper()
        if resposta not in ('CONTA', 'DEPOSITAR', 'SACAR', 'TRANSFERIR', 'INVESTIR', 'SENHA', 'SAIR'):
            print('ERRO! Tente Novamente')
            continue
        elif resposta == 'CONTA':
            print('\n', end='')
            mcb.linha('')
            print(f'\n{str(conta)}')
        elif resposta == 'DEPOSITAR':
            if conta.Saldo >= 1000000:
                print('\n' + 'VOCÊ JÁ POSSUI O SALDO MÁXIMO DE R$1.000.000!'.center(60))
            else:
                conta.depositar()
                salvar_dados()
        elif resposta == 'SACAR':
            conta.sacar()
            salvar_dados()
        elif resposta == 'TRANSFERIR':
            transferir(conta)
        elif resposta == 'INVESTIR':
            menu_investimentos(conta)
        elif resposta == 'SENHA':
            conta.redefinir_senha()
            salvar_dados()
        else:
            print('\n', end='')
            mcb.linha('')
            print('\n' + 'SAINDO DA CONTA'.center(60))
            break
carregar_dados()
while True:
    print('\n', end='')
    mcb.linha('')
    print('\n' + 'BANCO — MENU PRINCIPAL'.center(60) + '\n')
    mcb.linha('')
    print('\n[NOVA CONTA]      Criar Uma Nova Conta'
          '\n[ACESSAR CONTA]   Entrar em uma Conta Existente'
          '\n\n[SAIR]            Encerrar o Sistema\n')
    mcb.linha('')
    opcao = input('\nO Que Você Gostaria de Fazer?: ').strip().upper()
    if opcao not in ('NOVA CONTA', 'ACESSAR CONTA', 'SAIR'):
        print('ERRO! Tente Novamente')
        continue
    elif opcao == 'NOVA CONTA':
        conta = mcb.conta_bancaria()
        resultado = conta.titular()
        if resultado is None:
            continue
        contas_cadastradas[conta.ID] = conta
        salvar_dados()
        menu_conta(conta)
    elif opcao == 'ACESSAR CONTA':
        if not contas_cadastradas:
            print('\n', end='')
            mcb.linha('')
            print('\n' + 'NENHUMA CONTA CADASTRADA!'.center(60))
            continue
        listar_contas()
        while True:
            try:
                entrada_id = input('\nDigite seu ID [CANCELAR Para Voltar]: ').strip()
                if entrada_id.upper() == 'CANCELAR':
                    print('\n' + 'LOGIN CANCELADO'.center(60))
                    break
                id_digitado = int(entrada_id)
                if id_digitado not in contas_cadastradas:
                    print('ERRO! Conta não Encontrada!')
                    continue
                else:
                    break
            except ValueError:
                print('ERRO! ID Inválido!')
                continue
        if entrada_id.upper() == 'CANCELAR':
            continue
        while True:
            senha_digitada = input('Digite sua Senha [CANCELAR Para Voltar]: ').strip()
            if senha_digitada.upper() == 'CANCELAR':
                print('\n' + 'LOGIN CANCELADO'.center(60))
                break
            if senha_digitada != contas_cadastradas[id_digitado].Senha:
                print('ERRO! SENHA INCORRETA!\n')
                continue
            else:
                break
        if senha_digitada.upper() == 'CANCELAR':
            continue
        menu_conta(contas_cadastradas[id_digitado])
    else:
        print('\n', end='')
        mcb.linha('')
        print('\n' + 'FECHANDO SISTEMA DO BANCO'.center(60) + '\n')
        mcb.linha('')
        break