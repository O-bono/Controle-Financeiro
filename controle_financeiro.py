#1 - Adicionar receita
#2 - Adicionar despesa
#3 - Listar movimentações
#4 - Ver saldo
#5 - Relatório
#6 - Sair

receitas = []
despesas =[]
movimentacoes=[]

i=0
print ("#" * 30)
print ("#BEM VINDO A LINHA DE CONTROLE FINANCEIRO")
print ("#" * 30)



def varias_movientacoes(receitas, despesas):
     
     while True:
        print("MENU DE MOVIMENTAÇÕES")
        tipo= input("Digite o tipo da movimentação (Receita) ou (Despesa): ").lower()
        valor=int (input("Digite o valor da movimentação: "))
        descricao=input("Digite a descrição (ex: salário, aluguel, bebidas, enfim.): ")
        escolha=input("Caso deseje voltar para o menu principal, digite 'a', caso queira continuar digite b").lower()
        movimentacao={
                     "Tipo": tipo,
                     "Valor": valor,
                     "Descrição": descricao,
                }

        
        if escolha=="b":
             break
        elif escolha =="a":

         if tipo=='receita':
             print ("Valor adicionado em Receitas! ")
             receitas.append(movimentacao)
         elif tipo=='despesa':
              print ("Valor adicionado em Despesas! ")
              despesas.append(movimentacao)
         else:
              print ("Tipo inserido está incorreto, por favor, escreva novamente, se atentando aos erros ")
              continue
        
         
         movimentacao(movimentacoes, "receita")
         movimentacao(movimentacoes, "despesa")
         movimentacoes.append(movimentacao)
        else: 
             print ("Insira um valor correto para a escolha.")
             continue
def saldo_total (receitas, despesas):
     while True:
                 print ("\n" * 20)
                 print ("#" * 30 )
                 print ("SALDO")
                 print ("#" * 30 )
                 despesas_totais=sum (despesas)
                 receita_totais=sum (receitas)
                 saldo = receita_totais - despesas_totais
                 print (f"\n\n\nSeu saldo atual é de: {saldo}")
def relatorio_transacoes():
     while True:
                 print ("\n" * 20)
                 print ("#" * 30 )
                 print ("RELATÓRIO DE TRANSAÇÕES")
                 print ("#" * 30 )
     

while True: 
    print ("Faça a sua escolha, o que você deseja fazer?\n")
    escolha= int(input("1-Adicionar receta ou despesas\n2-Ver Saldo\n3-Ver o relatório\n4-Sair\n Digite sua resposta: "))

    if (escolha==1):
        print (varias_movientacoes(receitas, despesas))         

    elif (escolha==2):
        print (saldo_total(receitas, despesas))

    elif (escolha==3):
        print (relatorio_transacoes())

    elif (escolha==4):
     print ("Saindo, até uma próxima")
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