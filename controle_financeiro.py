#1 - Adicionar receita
#2 - Adicionar despesa
#3 - Listar movimentações
#4 - Ver saldo
#5 - Relatório
#6 - Sair

receitas = []
despesas =[]
movimentacoes=[]
receitas_adicionadas=0
despesas_adicionadas=0

i=0




def varias_movientacoes(receitas, despesas):
     
     while True:
        print ("\n"*20)
        print ("#"*30)
        print("MENU DE MOVIMENTAÇÕES")
        print ("#"*30)
        try:
            escolha=input("Caso deseje voltar para o menu principal, digite 'b', caso queira continuar digite a").lower()
            tipo= input("Digite o tipo da movimentação (Receita) ou (Despesa): ").lower()
            valor=float (input("Digite o valor da movimentação: "))
            descricao=input("Digite a descrição (ex: salário, aluguel, bebidas, enfim.): ")
            movimentacao={
                     "Tipo": tipo,
                     "Valor": valor,
                     "Descrição": descricao,
                }
        except ValueError:
             print ("Somente numeros são aceitos para 'valor', palavras para 'descrição' e 'tipo'")
        
        if escolha=="b":
             break
        elif escolha =="a":

         if tipo=='receita':
             print ("Valor adicionado em Receitas! ")
             receitas.append(movimentacao)
             movimentacoes.append(movimentacao)


         elif tipo=='despesa':
              print ("Valor adicionado em Despesas! ")
              despesas.append(movimentacao)
              movimentacoes.append(movimentacao)
         

         else:
              print ("Tipo inserido está incorreto, por favor, escreva novamente, se atentando aos erros ")
              continue
        else: 
             print ("Insira um valor correto para a escolha.")
             continue
def saldo_total (receitas, despesas):
     #adicionar mais coisas no futuro
     while True:
                 print ("\n" * 20)
                 print ("#" * 30 )
                 print ("SALDO TOTAL ")
                 print ("#" * 30 )
                 # despesas_totais=[valor for valor in despesas]
                 # receitas_totais=[valor for valor in receitas]
                 #saldo_total = receitas_totais - despesas_totais
                 saldos= [movimentacao for movimentacao in movimentacoes if isinstance(tipo, "") ]

                 print (f"\n\n\nSeu saldo atual é de: {saldo_total}")
                 try:
                    escolha_saldo= input ("Pressione b para sair do menu de saldo total\n :").lower()
                    if escolha_saldo == 'b':
                        break
                    else: 
                        print ("Você só vai sair do menu se digitar b. Infelizmente não temos muita coisa para mostrar aqui.")
                 except ValueError: 
                      print ("Digite somente b, para sair.")
                 except Exception:
                      print ("Você está fazendo algo de errado. Esse menu é só para ver o saldo total e sair.")

def filtrar_pelo_tipo(movimentacoes, tipo_desejado):
    return [movimentacao for movimentacao in movimentacoes if movimentacao["Tipo"] == tipo_desejado]

receitas_filtradas = filtrar_pelo_tipo(movimentacoes, "receita")
despesas_filtradas = filtrar_pelo_tipo(movimentacoes, "despesa")

def relatorio_transacoes(movimentacoes):
     varias_movientacoes(receitas, despesas)
     receitas_filtradas=filtrar_pelo_tipo(movimentacoes, "receita")
     despesas_filtradas=filtrar_pelo_tipo(movimentacoes, "despesa")
     while True:
                 print ("\n" * 20)
                 print ("#" * 30 )
                 print ("RELATÓRIO DE TRANSAÇÕES")
                 print ("#" * 30 )
                 if len(movimentacoes)>=0:
                      print ("O relatórios de transações está abaixo: ")
                      print (f"Quanto a receitas: {receitas_filtradas}")
                      print (f"Quanto a despesas: {despesas_filtradas}")

                 escolha_movimentacoes=input("Caso queira sair do menu, pressione 'b': ").lower()
                 if escolha_movimentacoes== 'b':
                      break
                 else:
                      print ("Pressione somente a tecla b e de enter para sair do menu. Não temos mais muitas coisas para mostrar aqui.")



print ("#" * 30)
print ("#BEM VINDO A LINHA DE CONTROLE FINANCEIRO")
print ("#" * 30)     

while True: 
    print ("Faça a sua escolha, o que você deseja fazer?\n")
    escolha= int(input("1-Adicionar receta ou despesas\n2-Ver Saldo\n3-Ver o relatório\n4-Sair\n Digite sua resposta: "))

    if (escolha==1):
        (varias_movientacoes(receitas, despesas))         

    elif (escolha==2):
        (saldo_total(receitas, despesas))

    elif (escolha==3):
        (relatorio_transacoes())

    elif (escolha==4):
     ("Saindo, até uma próxima")
     break
     
#salvando o negócio
import json

def salvar_dados(receitas, despesas):
    with open("financas.json", "w") as f:
        json.dump({"receitas": receitas, "despesas": despesas}, f)

def carregar_dados():
    try:
        with open("financas.json") as f:
            d = json.load(f)
            return d["receitas"], d["despesas"]
    except FileNotFoundError:
        return [], []



# o negócio vai ficar enorme, então é melhor mexer com funções