lanche_input = float(input("Digite o valor do lanche: "))
bebida_input = float(input("Digite o valor da bebida: "))
cupom_desconto = float(input("Digite o valor do cupom de desconto: "))
taxa_de_entrega = float(input("Digite o valor da taxa de entrega: "))
taxa_de_servico = int(input("Digite a taxa de serviço: "))

total_lanche = (lanche_input + bebida_input) - cupom_desconto + taxa_de_entrega

valor_com_taxa = total_lanche + (total_lanche*taxa_de_servico)/100

print(f'O valor final do lanche é de R$ {valor_com_taxa}')