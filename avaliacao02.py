#Nicolas Bastos

def analisar_caracteres():
    """
    Função que solicita um nome ao usuário e analisa cada caractere,
    mostrando informações detalhadas sobre divisão por 4
    """
    
    
    nome = input("Digite seu nome: ")
    
    print(f"\nAnálise dos caracteres do nome '{nome}':")
    print("=" * 60)
    
    
    for i, caractere in enumerate(nome):
       
        valor_inteiro = ord(caractere)
        
        
        divisao_resultado = valor_inteiro / 4
        parte_inteira = valor_inteiro // 4
        parte_fracionada = divisao_resultado - parte_inteira
        resto_divisao = valor_inteiro % 4
        
        
        print(f"\nCaractere {i+1}: '{caractere}'")
        print(f"  O caractere: {caractere}")
        print(f"  O valor inteiro: {valor_inteiro}")
        print(f"  A divisão por 4: {valor_inteiro}/4 = {divisao_resultado}")
        print(f"  O resultado da divisão: {divisao_resultado}")
        print(f"  A parte inteira da divisão: {parte_inteira}")
        print(f"  A parte fracionada da divisão: {parte_fracionada}")
        print(f"  O resto da divisão: {resto_divisao}")
        print("-" * 40)

def main():
    """Função principal do programa"""
    print("LABORATÓRIO PRÁTICO")
    print("PARCIAL DE NOTA AVALIAÇÃO 02")
    print("=" * 40)
    
    
    analisar_caracteres()
    
    print("\nPrograma finalizado!")


if __name__ == "__main__":
    main()
