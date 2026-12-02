Diário de desenvolvimento — CineRecife
[29/11] — [duração, : 1h30] — João Gabriel Lemos e Lucas Soares
O que fizemos: eu (João) montei a lista filmes com os cinco filmes iniciais, o menu com while True e a listagem (opção 1). O Lucas revisou os dados do Notion e conferiu se os horários e classificações estavam certos.
Erro ou dificuldade: ao criar os assentos ocupados de cada sessão, usei {} achando que era um set vazio. Na hora de vender apareceu: AttributeError: 'dict' object has no attribute 'add'.
Como resolvi: descobri que {} cria um dicionário vazio e que o set vazio precisa ser set(). Troquei em todos os filmes.
Próximo passo: fazer o cadastro de filme com as validações (opção 2).
[29/11] — [duração, ex.: 2h] — João Gabriel Lemos e Lucas Soares
O que fizemos: eu (Lucas) comecei a venda de ingresso (opção 5): escolha do filme e da sessão, checagem de lotação, de idade e do tipo de ingresso. O João revisou o cálculo do preço (meia e desconto da quarta).
Erro ou dificuldade: quando o assento escolhido era inválido, o programa voltava para o menu e o cliente tinha que refazer a venda inteira.
Como resolvi: coloquei só o pedido do assento dentro de um while True, que repete até o assento estar entre 1 e 45, livre e permitido (1 a 5 só para preferencial).
Próximo passo: gerar o comprovante e começar a remoção e a busca por gênero.
[01/12] — [duração, ex.: 1h30] — João Gabriel Lemos e Lucas Soares
O que fizemos: eu (João) fiz o cadastro de filme (opção 2) com as validações de código repetido, título vazio, classificação, duração e quantidade de sessões. Fiz também a remoção (opção 3) e a busca por gênero (opção 4). O Lucas testou digitando valores errados de propósito.
Erro ou dificuldade: no filme cadastrado, a venda dava erro de chave porque os horários novos não tinham um set criado em ocupados.
Como resolvi: depois de ler os horários, transformei em tupla e criei um set vazio para cada horário dentro do dicionário ocupados, igual aos filmes iniciais. Na remoção, bloqueei filmes que já têm venda registrada.
Próximo passo: cancelamento de venda e relatório.
[02/11] — [duração, ex.: 2h] — João Gabriel Lemos e Lucas Soares
O que fizemos: eu (Lucas) fiz o cancelamento (opção 6), o relatório da bilheteria (opção 7) e o resumo do dia ao sair (opção 0). O João testou uma venda completa e um cancelamento e escreveu a maior parte do README.
Erro ou dificuldade: no cancelamento, o assento não voltava a ficar livre quando eu procurava o filme errado, e usar remove no set dava erro se o assento não estivesse lá.
Como resolvi: guardei o código do filme, a sessão e o assento em cada venda para localizar o set certo, e troquei remove por discard. No relatório, usei um dicionário para contar ingressos por filme.
Próximo passo: revisar o README, preencher a declaração de IA e entregar.