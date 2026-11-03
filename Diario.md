# Degrau 0.1 · Python essencial

- Pergunta do projeto: (uma frase: "Como eu faço para que o organizador de arquivos funcione com Portabilidade e Reprodutibilidade?")
- Nível-alvo: 3
- Critério de pronto: resolve exercícios de manipular listas e dicionários sem consulta e explica mutável vs imutável
- Fica de fora: decorators avançados, metaprogramação
- Fonte oficial: tutorial oficial do Python, capítulo 5 (Estruturas de dados)
- Tempo limite: 6 a 10 horas

---

## Sessão 2026-10-13 · plantão (modo teoria)

- O que fiz: leitura do capítulo 5 (seções 5.1 a 5.5), tabela das 4 estruturas, previsão de 3 trechos de código
- Tabela das estruturas:

| Estrutura | O que é | Pode ser alterada? | Uso no Organizador |
| --- | --- | --- | --- |
| list | sequência ordenável mutável e homogênea | pode ser alterada | armazenar arquivos encontrados ou nome dos arquivos a serem processados |
| tuple | sequência ordenável e imutável | não podem ser alteradas | guardar configurações fixas, como definir as extensões aceitas |
| set | coleção não ordenada de elementos únicos | mutável | nome dos arquivos existentes, para evitar duplicados |
| dict | Estrutura de mapeamento com chave e valor, onde chaves são imutáveis | os valores são mutáveis | organização de pastas e arquivos, mais agil que a procura por indices usando tuple |

- Erros de conceito que corrigi:
  - (o que eu pensava sobre o set, e o que é o correto): Defini como imutável e não sabia que o set não era hashable
  - (o que eu pensava sobre "homogênea", e o que é o correto): Existe convenções, que é diferente da regra em python. List pode ser heterogenea, mas a convenção diz para armazenar apenas dados da mesma "família" por fins de organização.
- Bugs que descobri sozinho:
  - (o que "README".split(".")[-1] devolve, e por que é um problema) : README não tem extensão, logo, devolveria README como se fosse a extensão na hora de comparar e daria bug silencioso.
  - (o que acontece com FOTO.JPG e foto.jpg, e como resolver) : precisa padronizar as extensões com .lower
- Decisão de arquitetura: (por que separar "extrair a extensão" de "validar a extensão"): Pois é de bom tom na organização do código ter funções que possuem apenas uma responsabilidade direta. O lugar que valida NÃO pode ser o mesmo que processa. A função de validar já deve receber o dado de entrada "pronto", assim como uma função que vai processar, já deve receber o dado validado.
- Ponto de atenção: precisão na saída exata e responder todos os itens pedidos
- Perguntas para a próxima sessão:
  1. Por que um set não aceita uma lista como elemento?
  R -  Set embora seja mutável, os itens dentro do set devem ser imutáveis por conta da estrutura de como o set funciona, usando tabela de hash na busca pelos seus itens. 
  2. O que Path("fotos.verão").suffix devolve, e por que isso não é um erro do pathlib?
  R - devolve verão como extensão, o que é um erro. por isso é bom comparar a extensão extraída com o set que armazena as extensões aceitas.
  3. Lista ou set para as extensões aceitas, e por quê?
  R - Set. Para não haver repetições de extensões, margem para erro etc. Mas principalmente pela velocidade. com Set, a comparação usará hash, e a busca será mais rápida do que comparar com cada item.

---

## Sessão (data de hoje) · folga (modo sintaxe)

- Respostas das 3 perguntas da sessão anterior, sem consulta:
# trecho 1:
x = (1, 2)
y = x
y = y + (3,)
print(x, y)
=============

# Trecho 2
extensoes = ["jpg", "txt", "jpg", "pdf"]
print(len(extensoes), len(set(extensoes)))
=============

# trecho 3
nomes = ["Ana", "Bruno", "Carlos"]
r = [n.upper() for n in nomes if len(n) > 3]
print(r)

  1. ((1,2) (1,2,3))
  2. (4 3 )
  3. ('BRUNO', 'CARLOS' )
- Conferência dos trechos (rodei e comparei com o que eu tinha previsto):
  - Trecho 1 · previ: (verão ) · saiu: (.verão ) · acertei? (parcialmente )
  - Trecho 2 · previ: (vazio ou erro ) · saiu: (vazio ) · acertei? (sim )
  - Trecho 3 · previ: (.jpg) · saiu: (.jpg ) · acertei? (sim)
  - Path("README").suffix · previ: (vazio ou erro ) · saiu: (vazio )
  - Path("fotos.verão").suffix · previ: (verão ) · saiu: (.verão)
  - Path("foto.jpg").suffix · previ: (.jpg ) · saiu: ( .jpg )
- O que fiz: (importei o pathlib e criei um codigo simples com arquivo hipotético para ver o suffix )
- Onde travei: (não lembrava sozinho o método do pathlib )
- Como resolvi: (consultei )
- Erro provocado de propósito e a causa: ( usar arquivos sem extensão, causa um retorno vazio. Ou usar arquivos com outro nome após o "." sem ser a extensão, causando erro na captura da extensão e notei a necessidade de criar um set comparativo para validação)

- Perguntas para a próxima sessão:
  1. Meu set de extensões aceitas é {"jpg", "pdf"} e eu comparo com Path(arquivo).suffix.
     O que acontece com "foto.jpg"? Quais são as duas formas de corrigir?
  2. O que ".jpg"[-1] devolve? E ".jpg"[1:]? Qual dos dois remove o ponto, e por quê?
  3. O que Path("README").suffix devolve? Como o meu código deve tratar esse caso,
     e por que essa decisão não é responsabilidade do pathlib?
- Dúvidas para estudar:
  - Como iterar sobre os arquivos existentes e comparar com o set de extensões da melhor forma?
  - Validar vs processar: como organizar e qual arquitetura usar?

- Perguntas sobre o projeto escrito:

1. O que acontece com fotos.verão? Compare com a decisão que você mesmo tomou hoje sobre extensões aceitas.
R: Rapós extrair e processar, o código trata que "verão" é uma extensão e vai criar uma pasta pra ele, obviamente um bug silencioso, ou seja, o código FUNCIONA tecnicamente, não trava ou acusa erro, porém a arquitetura e prevenção de bug silencioso está errada ao gerar uma pasta chamda "verão" como se fosse extensão.

2. O que acontece se um arquivo estiver aberto em outro programa no momento do rename? O programa continua com os outros arquivos ou para tudo?
R: No windows ocorrerá um travamento do script, dando um PermissionError. Preciso criar um tratamento de exceção para o programa continuar e capturar o erro sem travar.

3. O mkdir() tem um parâmetro que tornaria o if not pasta_destino.exists() desnecessário. Descubra qual na documentação do pathlib. Depois pense: vale a pena trocar?

R: O trecho ficaria : 
pasta_destino = pasta_path / destino
# Cria a pasta se ela não existir; se existir, não faz nada e não gera erro
pasta_destino.mkdir(exist_ok=True) 

4. Você disse, no dia 13, que não automatizaria nada sem validação humana. Hoje o código move cada arquivo no mesmo instante em que o encontra. Como o usuário veria o que vai acontecer antes de acontecer?
R: Neste caso, criando um log sobre cada vez que um processamento terminar, armazenando qual o nome do arquivo que foi processado e seu resultado(se foi movido e para qual pasta foi, ou se deu algum erro e qual tipo de erro foi).

---

## Fechamento do degrau
(preencher só quando achar que cumpriu o critério de pronto)

- Autoteste do degrau 0.1: respondido em ( ) · acertos: ( de 4 )
- Perguntas universais do nível 3: respondidas? ( )
- Critério de pronto cumprido: ( sim / não, e o que falta )
- Horas gastas vs tempo limite: ( )

##  v0.2 tem cinco tarefas, nesta ordem:

- definir o set de extensões aceitas, num formato só, com ou sem ponto.
- Percorrer a pasta e montar o caderno (extensão → lista de arquivos), sem mover nada. Nesse passo, cada arquivo:
- tem a extensão normalizada com .lower(), para Fotos.JPG e capa.jpg caírem juntos;
- vai para uma etiqueta própria se não tiver extensão, como o README;
- vai para outra etiqueta própria se a extensão estiver fora do set, como o fotos.verão.
- Mostrar o plano na tela: para cada etiqueta, quantos arquivos e quais.
- Perguntar ao usuário se confirma, sim ou não.
- Só se a resposta for sim, mover os arquivos, reaproveitando a lógica da v0.1: criar a pasta se não existir e não sobrescrever um arquivo que já esteja no destino.

## Resultado esperado · v0.2
Extensões aceitas: (escreva o set, no formato que você escolheu)

| Arquivo | v0.1 faz hoje | v0.2 deve fazer |
| --- | --- | --- |
| capa.jpg | vai criar a pasta jpg e guardar o arquivo | continua fazendo o mesmo trabalho |
| Fotos.JPG |vai tambem guardar na pasta JPG, mas antes vai normalizar em lower a extensão | mesmo trabalho |
| fotos.verão.jpg |o .suffix consegue assinalar apenas o .jpg corretamente| mantem o arquivo na pasta jpg |
| nota.pdf |cria  a pasta pdf | cria a pasta pdf igualmente |
| README |vai para pasta sem extensão | continua a ir pra pasta sem extensão|
| fotos.verão |cria a pasta verão como se fosse extensão | comparar se a extensão existe no set, caso contrario, ir para uma pasta unica |## 2026-11-03 · Organizador de arquivos · v0.2
- Aprendi:
  - Montar um dicionário de listas com setdefault, e por que o append funciona (a lista é mutável e o dict guarda a referência)
  - .items() para percorrer chave e valor juntos
  - List comprehension no código real e str.join para apresentar
  - Método sem parênteses é referência, não chamada (bug do .lower)
  - Todo caminho de um loop precisa de uma saída (bug do break no "n")
  - Extensão é parte do nome, não o formato do arquivo
- Testes feitos: conjunto de 6 arquivos de borda; o caderno saiu igual ao esperado
- Decisões tomadas:
  - Guardar Path no caderno e converter só na apresentação
  - Extensões aceitas sem ponto, com suffix[1:] e depois lower()
  - Normalizar, depois validar; decidir (momento A) antes de executar (momento B)
  - Só "s" explícito autoriza; o if depois do loop decide se o bloco 3 roda
  - Um branch por versão; main só recebe versão pronta
- Dúvidas pendentes:
  - Variável de decisão (autorizado = True/False) vs testar a última resposta
- Próximo passo:
  - Bloco 3: mover a partir do caderno
  - Mensagem ao esgotar as tentativas
  - Trocar a tupla de extensões pelo set
- Perguntas para a próxima sessão:
  1. Como garantir que a execução só ocorra se o usuário permitir(APENAS em 's')
  2. Como gerar relatório do que foi movido ao final
  