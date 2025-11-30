print("=== LOJA DE ROUPAS ===")

# Entrada de dados
valor = float(input("Digite o valor total da compra: R$ "))

print("\nFormas de pagamento:")
print("1 - À vista (10% de desconto)")
print("2 - Cartão de crédito (5% de desconto)")
print("3 - Parcelado (sem desconto)")

opcao = int(input("\nEscolha a forma de pagamento (1, 2 ou 3): "))

# Processamento
if opcao == 1:
    desconto = valor * 0.10
    total = valor - desconto
    print("\nPagamento à vista selecionado.")
    print("Desconto de 10% aplicado.")

elif opcao == 2:
    desconto = valor * 0.05
    total = valor - desconto
    print("\nPagamento no cartão selecionado.")
    print("Desconto de 5% aplicado.")

elif opcao == 3:
    total = valor
    print("\nPagamento parcelado selecionado.")
    print("Não há desconto.")

else:
    print("\nOpção inválida!")
    total = valor

# Saída de dados
print("\nValor final a pagar: R$", total)
