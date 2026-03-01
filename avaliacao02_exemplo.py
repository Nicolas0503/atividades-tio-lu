# Nicolas Bastos

def analisar_caracteres(nome):
    """
    Função que analisa cada caractere de um nome,
    mostrando informações detalhadas sobre divisão por 4
    """
    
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
    
    
    print("\nExemplo de execução com o nome 'Luciano':")
    analisar_caracteres("Luciano")
    
    print("\n" + "="*60)
    print("Agora digite seu nome para análise:")
    
    
    nome = input("Digite seu nome: ")
    analisar_caracteres(nome)
    
    print("\nPrograma finalizado!")


if __name__ == "__main__":
    main()
