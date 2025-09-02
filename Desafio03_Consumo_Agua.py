# Sistema de Recomendação de consumo diario de agua

# Entrada de dados
try:
    nome_usuario =  input('Digite seu nome: ')
    numero_Whatsapp = input('Digite o numero do seu Whatsapp: ')
    peso_do_cliente = float(input('Digite seu peso em kilograma: '))
    altura_do_cliente = float(input('Digite sua altura em metros: '))

    # Calculo do IMC
    # Formula = Peso (kg) / altura (m^2)
    ICM = peso_do_cliente / (altura_do_cliente ** 2)

    quantidade_agua_ml = peso_do_cliente * 35
    quantidade_agua_litros = quantidade_agua_ml / 1000

    # Exibir os resultados
    print("\n--- Resultados ---")
    print(f"Seu IMC é: {ICM:.2f}")
    print(f"Você deve beber cerca de {quantidade_agua_ml:.0f} ml (ou {quantidade_agua_litros:.2f} L) de água por dia.")

except ValueError:
    print("Entrada inválida. Por favor, insira números para altura e peso.")
except Exception as e:
    print(f"Ocorreu um erro: {e}")