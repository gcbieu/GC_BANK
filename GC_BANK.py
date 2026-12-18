import sqlite3
conexao = sqlite3.connect('banco_gc.db')
cursor = conexao.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS transacoes (id INTEGER PRIMARY KEY AUTOINCREMENT, tipo TEXT, valor REAL, data TEXT)')
conexao.commit()

saldo = deposito = qtd = 0
cursor.execute('SELECT COALESCE(SUM(valor), 0) FROM transacoes')
saldo = cursor.fetchone()[0]
cedula = [100, 50, 20, 10, 5, 1]

while True:
    print('==' * 15)
    print('{:^30}'.format('GC BANK'))
    print('==' * 15)
    print('Menu')
    print('[1] SALDO')
    print('[2] DEPOSITAR')
    print('[3] SACAR')
    print('[4] TRANSAÇÕES')
    print('[5] SAIR')
    print('==' * 15)

    resp = input('>>> ')
    if resp == '1':
        print(f'\nSeu saldo é de: R${saldo:.2f} \n')

    elif resp == '2':
        print('\n')
        depositar = float(input('Quanto você quer depositar?: R$ '))
        if depositar <= 0:
            print('Valor inválido: Digite um valor valido!')
        else:
            saldo += depositar
            print(f'Depósito no valor de R${depositar:.2f} concluído com sucesso!\n')
            cursor.execute('INSERT INTO transacoes (tipo, valor, data) VALUES (?, ?, CURRENT_TIMESTAMP)', ('Depósito', depositar))
            conexao.commit()

    elif resp == '3':
        print('\n')
        saque = float(input('Quanto você quer sacar?: R$ '))
        if saque <= 0:
            print('Valor inválido: Saque menor ou igual a zero, digite um valor valido!\n')

        elif saque > saldo:
            print('Saldo insuficiente, tente novamente! \n')

        else:
            saldo = saldo - saque
            valor_saque = saque
            print('Saque realizado com sucesso!')
            for c in cedula:
                qtd = saque // c
                saque = saque % c
                if qtd > 0:
                    print(f'total de {qtd:.0f} cédulas de R${c}')
            cursor.execute('INSERT INTO transacoes (tipo, valor, data) VALUES (?, ?, CURRENT_TIMESTAMP)', ('Saque', -valor_saque))
            conexao.commit()
            print(f'Seu novo saldo R${saldo:.2f}\n')


    elif resp == '4':
        print('\n')
        print('Historico de transações:\n')
        cursor.execute('SELECT tipo, valor, data FROM transacoes ORDER BY id')
        linhas = cursor.fetchall()
        if len(linhas) == 0:
            print('Nenhuma transação ainda')
        else:
            for linha in linhas:
                print(f'{linha[2][:16]} - {linha[0]}: R${linha[1]:+.2f}')

    elif resp == '5':
        conexao.close()
        break
    else:
        print('Opção inválida, digite de 1 a 5!\n')

print('GC BANK agradece sua preferência, volte sempre!')
print('FIM DO PROGRAMA')