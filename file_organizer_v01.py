# 🧩 Etapa 1 do projeto
#Objetivo:

# Criar um script que:

# percorre uma pasta
# identifica arquivos
# descobre a extensão
# cria pastas baseado na extensão
# move os arquivos (caso não exista ainda um igual)


from pathlib import Path

pasta_path = Path(r'D:\Teste_organizador_v02')
extensoes_aceitas = ('jpg', 'txt', 'pdf', 'png', 'docx')
caderno = {}


for item in pasta_path.iterdir():
    if item.is_file():
        if item.suffix == '':
           caderno.setdefault('Sem Extensão', []).append(item)
        else:
            extensao = item.suffix[1:].lower()
            if extensao in extensoes_aceitas:
                caderno.setdefault(extensao,[]).append(item)
            else:
                caderno.setdefault('Extensão Inválida',[]).append(item)

print('---- Conteúdo do Caderno ----')
for chave,valor in caderno.items():
    numero_arquivos = len(valor)
    nome_arquivo = [arquivo.name for arquivo in valor]
    arquivos_formatados = ", ".join(nome_arquivo)
    print(f'Extensão:{chave} | Quantidade de arquivos: {numero_arquivos} | Arquivos existentes: {arquivos_formatados}')

count = 0
while count < 3:
    autorizacao = input('Deseja autorizar estas mudanças? s/n: ').strip().lower()
    if autorizacao == 's':
        print('Movendo arquivos!')
        break
        #começar a mover arquivos
    else:
        if autorizacao == 'n':
            print('Certo. Nada será movido')
            break
        else:
            count += 1
            print(f'Opção inválida! Tente novamente. Você tem mais {3-count} chances!')
        

    
    


            
        # pasta_destino = pasta_path / destino
        # if not pasta_destino.exists():
        #     pasta_destino.mkdir()
        # destino_final = pasta_destino / item.name
        # if not destino_final.exists():
        #     item.rename(destino_final)
        # else:
        #     print('Aqui faremos um log futuro')
            


