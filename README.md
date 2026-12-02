# 🎬 CineRecife — Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação 2026.2 — Profª Rafaella Matos

## Grupo 4

| Integrante | Matrícula | Usuário GitHub | Funções sob sua responsabilidade |
|Lucas Soares de Oliveira|255675|
lucassoaresdeoliveira03-beep|Constantes da variante e dia promocional, vender ingresso , cancelar venda , relatório da bilheteria, resumo do dia ao sair
|Joao Gabriel Lemos|255264|jglemosb072|	Dados iniciais dos filmes, menu principal, listar filmes , cadastrar filme , remover filme , buscar por gênero|

- Líder:Lucas Soares
- Variante:4-5 — R$ 28,00, quarta-feira, 30%, 45 assentos, Terror

## Sobre o sistema
O CineRecife é um sistema de terminal para gerir a bilheteria de um cinema. Ele mantém um catálogo de filmes em cartaz, cada um com suas sessões e assentos, e permite cadastrar e remover filmes, buscar por gênero, vender e cancelar ingressos e consultar um relatório. Na venda, o sistema confere a classificação indicativa, reserva os assentos de 1 a 5 para clientes preferenciais e calcula o preço (inteira, meia e desconto de 30% na quarta-feira). Ao sair, mostra o resumo do dia.

## Como executar
1. Tenha o Python 3 instalado (ou use o Codespaces / Colab).
2. Baixe o arquivo cinerecife.py.
3. No terminal, rode: python cinerecife.py
4. Informe o dia da semana (em minúsculas, ex.: quarta) e use o menu numérico.

## Funcionalidades
- [x] Listar filmes
- [x] Cadastrar filme
- [x] Remover filme
- [x] Buscar por gênero
- [x] Vender ingresso
- [x] Cancelar venda
- [x] Relatório
(Marque com [x] o que funciona. Se algo ficou incompleto, explique aqui.)

-O dia promocional só é ativado se o dia digitado no início for exatamente quarta (minúsculo).
-Um filme com vendas registradas não pode ser removido; é preciso cancelar as vendas antes.
-A busca por gênero compara o texto exatamente como foi digitado (maiúsculas e minúsculas importam).

## Estruturas de dados utilizadas
-Lista: guarda coleções que crescem e diminuem durante a execução. filmes guarda todos os filmes em cartaz, vendas guarda o histórico de vendas (com append e pop para cadastrar/remover e vender/cancelar), e listas temporárias montam os horários de um filme novo, os filmes encontrados na busca e os assentos livres exibidos na venda.

-Tupla: guarda dados que não devem mudar depois de criados. sessoes de cada filme (os horários), CLASSIFICACOES_VALIDAS (0, 10, 12, 14, 16, 18) e integrantes do grupo. Ao cadastrar um filme, a lista de horários digitada é convertida em tupla.

-Set: controla os assentos ocupados de cada sessão (ocupados). Como um assento não pode ser vendido duas vezes, o set evita repetição automaticamente, a checagem assento in set_ocupados é direta, add registra a venda e discard libera o assento no cancelamento sem dar erro. Também usamos um set (generos_set) no relatório para listar os gêneros em cartaz sem repetir.

-Dictionary: representa registros com campos nomeados. Cada filme é um dicionário (codigo, titulo, genero, classificacao, duracao, sessoes, ocupados), cada venda também (id, codigo_filme, titulo, sessao, assento, tipo, valor). Dentro do filme, ocupados é um dicionário que liga cada horário ao set de assentos daquela sessão. No relatório, contagem_filmes conta ingressos por título.

## Como funciona cada parte


### Nome do integrante — funções: exemplo_1(), exemplo_2()
João Gabriel Lemos — blocos: dados iniciais, menu, opções 1, 2, 3 e 4

Fiquei com a base do sistema: a lista filmes com os cinco filmes iniciais e o menu principal em while True. Na listagem (opção 1), percorro os filmes, converto a classificação 0 em "Livre" e mostro os assentos livres de cada sessão, calculados como CAPACIDADE - len(ocupados[horario]). No cadastro (opção 2), valido o código (não pode repetir), o título (não pode ser vazio), a classificação (tem que estar na tupla de válidas), a duração (60 a 240) e a quantidade de sessões (1 a 4); só então monto o dicionário do filme. Na remoção (opção 3), procuro o filme pelo código e antes de remover verifico se existe alguma venda dele, para não perder o histórico da bilheteria. Na busca (opção 4), filtro os filmes pelo gênero digitado. Uma decisão minha foi guardar os horários em tupla e criar, para cada horário do filme novo, um set vazio dentro do dicionário ocupados, assim o filme cadastrado já nasce com o mesmo formato dos filmes iniciais e funciona na venda sem tratamento especial.

Lucas Soares — blocos: constantes da variante, opções 5, 6, 7 e 0

Fiquei com as regras de negócio. No início, defini as constantes da variante (preço, desconto, dia promocional, capacidade e gênero extra) e a verificação eh_dia_promocional. Na venda (opção 5), o fluxo é: escolher filme e sessão, checar se a sessão está lotada, checar a idade contra a classificação, perguntar se o cliente é preferencial, mostrar os assentos livres e repetir o pedido de assento até ser válido (dentro de 1 a 45, não ocupado, e não de 1 a 5 se o cliente não for preferencial). Depois calculo o valor (meia = 50% e, na quarta, mais 30% de desconto) e imprimo o comprovante. No cancelamento (opção 6), localizo a venda pelo ID, libero o assento com discard no set da sessão e removo a venda da lista. No relatório (opção 7), somo o total arrecadado, separo inteiras e meias, conto ingressos por filme com um dicionário, descubro o campeão, simulo o reajuste de 10% e calculo a taxa de ocupação por sessão. Uma decisão minha foi usar o set de assentos ocupados em vez de uma lista: a verificação de assento repetido fica simples e o discard evita erro ao cancelar.


## Exemplo de uso
Qual é o dia da semana hoje? quarta

===== CINERECIFE =====
Escolha uma opção: 5
Digite o código do filme: 101
1 - 14:00
2 - 19:00
Escolha o número da sessão: 1
Digite a idade do cliente: 25
O cliente é preferencial (idoso, gestante ou PcD)? (S/N): N
Assentos livres: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, ..., 45]
Escolha o número do assento (1 a 45): 3
Assentos de 1 a 5 são reservados para clientes preferenciais.
Escolha o número do assento (1 a 45): 10
Tipo do ingresso - (I)nteira ou (M)eia: I

========== COMPROVANTE DE VENDA ==========
ID: 1
Código do filme: 101
Filme: Maré Alta no Capibaribe
Sessão: 14:00
Assento: 10
Tipo: Inteira
Valor: R$ 19.60
==========================================
## Maior dificuldade e como resolvi
A maior dificuldade foi manter os dados consistentes entre filmes, sessões, assentos e vendas. Ao vender, o assento precisa entrar no set da sessão certa e a venda precisa guardar o horário e o assento; ao cancelar, o caminho inverso precisa liberar exatamente o mesmo assento. Resolvemos guardando em cada venda o código do filme, a sessão e o assento, e usando um dicionário de sets (ocupados) por filme, o que permitiu adicionar e liberar assentos sem afetar outras sessões. Outra dificuldade foi validar a entrada na venda, o que resolvemos com um laço que repete o pedido do assento até todas as regras (faixa, ocupação e reserva preferencial) serem atendidas.
## Declaração de uso de Inteligência Artificial
Marque UMA opção:

- [ ] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [x] Declaro que utilizei IA apenas para os fins permitidos, conforme abaixo:

| Integrante | Ferramenta | Data | Pergunta feita (copie exatamente) | O que fez com a resposta |
|------------|------------|------|-----------------------------------|--------------------------|
|Lucas Soares|   Claude   |30/11 |Claude, Com base neste LInk que enviei, preciso fazer estre trabalho em dupla, divida oq da melhor forma oq cada um deve fazer                                   |Utilizamod a divisao que a IA propos|

Declaramos que todo o código deste repositório foi escrito pelos integrantes do grupo.