import json



class conta_bancaria:
    """Conta Bancária envolvendo Saques e Depósitos (Saldo Inicial = R$1.000.000)

       Depois de CONFIRMADO, o Nome do Titular NÃO PODE ser ALTERADO
       O Saque NÃO PODE ser maior do que 20% do SALDO DISPONÍVEL
       O Depósito NÃO PODE Exceder R$100.000"""

    def __init__(self, ID=0, Titular='Unknown', Senha='None', Saldo=1000000):
        self.ID = ID
        self.Titular = Titular
        self.Senha = Senha
        self.Saldo = Saldo


    def idconta(self, titular):
        valor_letras = {' ': 0, 'a': 2, 'b': 3, 'c': 4, 'd': 5, 'e': 6, 'f': 7, 'g': 8,
                        'h': 9, 'i': 10, 'j': 11, 'k': 12, 'l': 13, 'm': 14, 'n': 15,
                        'o': 16, 'p': 17, 'q': 18, 'r': 19, 's': 20, 't': 21, 'u': 22,
                        'v': 23, 'w': 24, 'x': 25, 'y': 26, 'z': 27}
        idconta = ''
        for letra in titular.lower():
            idconta += str(valor_letras[letra])
        return int(idconta[:16])


    def titular(self):
        while True:
            titular = ''
            resposta = ''
            senha = ''
            confirmarsenha = ''
            titular = input('\nQual é o Seu NOME COMPLETO? [CANCELAR Para Voltar]: ').strip()
            if titular.upper() == 'CANCELAR':
                print('\n' + 'CRIAÇÃO DE CONTA CANCELADA'.center(60))
                return None
            if not titular or all((letra.isalpha()) or (letra == ' ') for letra in titular) == False:
                print('ERRO! Digite Apenas Letras!')
                continue 
            else:
                resposta = str(input('Tem Certeza Que Seu Nome Está CORRETO?: [S/N]: ').strip().lower().capitalize())
                while resposta not in ('S', 'Sim', 'N', 'Nao', 'Não'):
                    resposta = str(input('ERRO! Tente Novamente!\n'
                                         'Tem Certeza Que Seu Nome Está CORRETO?: [S/N]: ').strip().lower().capitalize())
                if resposta in ('N', 'Nao', 'Não'):
                    continue
                verificar_titular = titular.title()
                try:
                    with open('Dados_Contas_Bancárias.json', 'r', encoding='utf-8') as f:
                        dados = json.load(f)
                    nomes = [info['titular'] for info in dados['contas'].values()]
                    if verificar_titular in nomes:
                        print('ERRO! Já Existe uma Conta com Esse Nome!')
                        continue
                except (FileNotFoundError, json.JSONDecodeError):
                    pass
                while True:
                    senha = input('\nQual Será a SENHA DA CONTA? [CANCELAR Para Voltar]: ').strip()
                    if senha.upper() == 'CANCELAR':
                        print('\n' + 'CRIAÇÃO DE CONTA CANCELADA'.center(60))
                        return None
                    if (len(senha) < 8) or (len(senha) > 16) or (not senha) or (' ' in senha):
                        print('A Senha Deve Ter de 8-16 CARACTERES e SEM ESPAÇOS')
                        continue
                    else:
                        confirmarsenha = input('Digite a Senha Novamente Para Confirmar: ').strip()
                        if confirmarsenha != senha:
                            print('As Senhas São Diferentes! Tente Novamente')
                            continue
                        else:
                            print('\n', end='')
                            linha('')
                            print('\n' + 'CONTA CRIADA COM SUCESSO!'.center(60))
                            break
                self.Senha = senha
                self.ID = self.idconta(titular)
                titular = titular.title()
                self.Titular = titular
                print('\n', end='')
                linha('')
                print(f'\nID: {self.ID}\nNOME: {self.Titular}')
                break


    def redefinir_senha(self):
        while True:
            senha = input('\nPara Redefinir a Senha, Digite a SENHA ATUAL [CANCELAR Para Voltar]: ').strip()
            if senha.upper() == 'CANCELAR':
                print('\n' + 'REDEFINIÇÃO DE SENHA CANCELADA'.center(60))
                return
            if senha != self.Senha:
                print('Senha INCORRETA! Tente Novamente!')
            else:
                while True:
                    senha = input('Qual Será a NOVA SENHA? [CANCELAR Para Voltar]: ').strip()
                    if senha.upper() == 'CANCELAR':
                        print('\n' + 'REDEFINIÇÃO DE SENHA CANCELADA'.center(60))
                        return
                    if (len(senha) < 8) or (len(senha) > 16) or (not senha) or (' ' in senha):
                        print('A Senha Deve Ter de 8-16 CARACTERES e SEM ESPAÇOS')
                        continue
                    else:
                        confirmarsenha = input('Digite a Senha Novamente Para Confirmar: ').strip()
                        if confirmarsenha != senha:
                            print('As Senhas São Diferentes! Tente Novamente')
                            continue
                        else:
                            self.Senha = senha
                            print('\n' + 'SENHA REDEFINIDA COM SUCESSO!'.center(60))
                            break
                break


    def sacar(self):
        if self.Saldo == 0:
            print('\n' + 'VOCÊ NÃO POSSUI SALDO PARA SACAR!'.center(60))
            return
        while True:
            try:
                entrada = input(f'Qual Será o Valor do Saque? SALDO DISPONÍVEL [R${self.Saldo:,.2f}] [CANCELAR Para Voltar]: R$').strip()
                if entrada.upper() == 'CANCELAR':
                    print('\n' + 'SAQUE CANCELADO'.center(60))
                    return
                saque = float(entrada)
                saque = round(saque, 2)
                if saque > (self.Saldo * 0.2):
                    print(f'ERRO! O Saque NÃO PODE Ser Maior do Que 20% do SALDO DISPONÍVEL [20% = R${self.Saldo * 0.2:,.2f}]!')
                    continue
            except (ValueError, TypeError):
                print('ERRO! Tente Novamente')
            else:
                self.Saldo = round(self.Saldo - saque, 2)
                print('\n', end='')
                linha('')
                print(f'\nSALDO ATUAL: R${self.Saldo:,.2f}\n')
                linha('')
                break


    def depositar(self):
        while True:
            try:
                entrada = input(f'Qual Será o Valor do Depósito? SALDO ATUAL [R${self.Saldo:,.2f}] [CANCELAR Para Voltar]: R$').strip()
                if entrada.upper() == 'CANCELAR':
                    print('\n' + 'DEPÓSITO CANCELADO'.center(60))
                    return
                deposito = float(entrada)
                deposito = round(deposito, 2)
                if deposito > 100000:
                    print('ERRO! O Depósito NÃO PODE Ser Maior do que R$100.000!')
                    continue
                elif self.Saldo + deposito > 1000000:
                    print('ERRO! O Saldo NÃO PODE Exceder R$1.000.000!')
                    continue
            except (ValueError, TypeError):
                print('ERRO! Tente Novamente')
            else:
                self.Saldo = round(self.Saldo + deposito, 2)
                print('\n', end='')
                linha('')
                print(f'\nSALDO ATUAL: R${self.Saldo:,.2f}\n')
                linha('')
                break


    def __str__(self):
        return (f'Account ID: {self.ID}\n'
                f'Titular: {self.Titular}\n'
                f'\nSALDO DISPONÍVEL: R${self.Saldo:,.2f}')


def linha(txt=''):
    txt = ''
    print(('~' * 60) + txt)