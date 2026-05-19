# 🧩 Etapa 1 do projeto
#Objetivo:

# Criar um script que:

# percorre uma pasta
# identifica arquivos
# descobre a extensão
# cria pastas baseado na extensão
# move os arquivos (caso não exista ainda um igual)


from pathlib import Path

pasta_path = Path(r'D:\Teste_Projeto')

for item in pasta_path.iterdir():
    if item.is_file():
        if item.suffix == '':
            destino = 'sem_extensao'
        else:
            destino = item.suffix[1:].lower()
            
        pasta_destino = pasta_path / destino
        if not pasta_destino.exists():
            pasta_destino.mkdir()
        destino_final = pasta_destino / item.name
        if not destino_final.exists():
            item.rename(destino_final)
        else:
            print('Aqui faremos um log futuro')
            


