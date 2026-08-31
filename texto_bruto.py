import re

def formatar_orcamento(texto_bruto):
    
    padrao = re.compile(r'([A-Za-z].*?)(\d+),000')#([A-Za-z].*?) - PROCURE O INICIO DO NOME DO PRODUTO E TUDO QUE VIER A SEGUIR
                                                  #(\d+),000 PARE DE PROCURAR QUANDO ENCONTRAR UM NUMERO TERMINADO EM 000  
            
    linhas = texto_bruto.strip().split('\n')
    itens_formatados = []
    contador_item = 1
    
    for linha in linhas:
        linha = linha.strip()
        
        if not linha or ',000' not in linha:
            continue
            
        match = padrao.search(linha)
        if match:
            # Pega a descrição (que ainda está com o PRD)
            descricao = match.group(1).strip()
            qtd = match.group(2).strip()
            
            # --- A MÁGICA ACONTECE AQUI ---
            # Remove a palavra "PRD", os números depois dela e os espaços em branco
            descricao = re.sub(r'PRD\d+\s*', '', descricao).strip() #PEGA A LINHA DOS PRD000 E FILTRA OS MESMOS , PRD - PROCURA AS LETRAS PRD , \d+ - QUALQUER QUANTIDADE DE NUMEROS QUE VIER APOS , \s* - PROCURA ESPACOS VAZIOS APOS O FILTRO
            
            # Formata: "1 - (11) PAINEL..."
            itens_formatados.append(f"({qtd}) - {descricao}")
            contador_item += 1
            
    return " \\\\ ".join(itens_formatados)

# --- INTERFACE DO TERMINAL ---
print(" COLE O SEU ORÇAMENTO ABAIXO:")
print("Quando terminar de colar, digite FIM e aperte ENTER.")
print("-" * 60)

linhas_entrada = []
while True:
    linha = input()
    if linha.strip().upper() == 'FIM':
        break
    linhas_entrada.append(linha)

texto = "\n".join(linhas_entrada)

resultado = formatar_orcamento(texto)

print("\n" + "=" * 60)
print("✨ ORÇAMENTO FORMATADO (É só copiar):")
print("=" * 60)
print(resultado)
print("=" * 60 + "\n")
