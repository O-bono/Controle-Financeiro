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

def adicionar_receita (receitas):
    while True:
                print ("\n" * 20)
                print ("#" * 30 )
                print ("MENU DE RECEITA")
                print ("#" * 30 )
                print ("Quantas receitas você deseja inserir?\n  ")
                print ("Caso deseje voltar para o menu principal, digite -1")
                try:
                    receita = float (input("Digite o número: "))
                    receitas.append(receita)
                    if receita==-1:
                        break
                    else:
                        continue
                except ValueError:
                     print ("Valor inserido corretamente, por favor, digite apenas números. Caso deseje escrever um número com vírgula, troque a vígula pelo .\
                            exemplo: 18.29 = 18,29")
                except TypeError:
                     print ("Por favor, digite apenas números")
                except Exception:
                     print ("Algo deu errado por favor faça o comando novamente ou retorne ao menu principal e, posteriormente, acesse esse menu")

def adicionar_despesa(despesas):
    while True: 
                print ("\n" * 20)
                print ("#" * 30 )
                print ("MENU DE Despesa")
                print ("#" * 30 )
                print ("Quantas despesas você deseja inserir?\n  ")
                print ("Caso deseje voltar para o menu principal, digite -1")
                try:
                    gasto = float (input("Digite o número:"))
                    despesas.append(gasto)
                    if gasto==-1:
                        break
                except ValueError:
                        print ("Valor inserido corretamente, por favor, digite apenas números. Caso deseje escrever um número com vírgula, troque a vígula pelo .\
                            exemplo: 18.29 = 18,29")
                except TypeError:
                        print ("Por favor, digite apenas números")
                except Exception:
                        print ("Algo deu errado por favor faça o comando novamente ou retorne ao menu principal e, posteriormente, acesse esse menu")
    
def varias_movientacoes(receitas, despesas):
     
     while True:
        print("MENU DE MOVIMENTAÇÕES")
        if not receitas and not despesas:
                 print("Nenhuma movimentação registrada ainda.")
        else:
                 print("\nRECEITAS:")
                 for r in receitas:
                     print(f"  + R${r:.2f}")
                 print("\nDESPESAS:")
                 for d in despesas:
                     print(f"  - R${d:.2f}")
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
    escolha= int(input("1-Adicionar receita\n2-Adicionar Despesa\n3-Ver a Lista de Movimentações\n4-Ver Saldo\n5-Ver o relatório\n6-Sair\n Digite sua resposta: "))

    if (escolha==1):
        print (adicionar_receita)
                    
        


    if (escolha==2):
        print (adicionar_despesa)
        

        
    elif escolha == 3:
        print (varias_movientacoes)
    elif (escolha==4):
        print (saldo_total)

    elif (escolha==5):
        print (relatorio_transacoes)

    elif (escolha==6):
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