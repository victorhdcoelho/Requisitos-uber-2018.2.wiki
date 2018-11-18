|Data|Versão|Descrição|Autor|
|----|------|---------|-----|
|18/09/2018|1.0|Adição de cenários iniciais|Davi Alves, Renan Schadt, Rômulo Souza|
|18/09/2018|1.1|Adição de cenários Formas de Pagamento|Luciano Santos|
|18/09/2018|1.2|Adição de cenários relacionados a carros|Davi Alves|
|18/09/2018|1.3|Adição de cenários relacionados à avaliação|Rômulo  Souza|
|19/09/2018|1.4|Adição de cenários relacionados a aplicativo - passageiro|João Vítor Morandi|
|19/09/2018|1.5|Adição de cenários relacionados a passageiros|Victor Hugo|
|19/09/2018|1.6|Adição de cenários relacionados a motorista|João Lucas|
|19/09/2018|1.7|Adição de cenários relacionados a Formas de Pagamento|Luciano Santos|
|19/09/2018|1.8|Adição de léxicos relacionados a Cancelamento de Viagem|Renan Schadt|
|25/09/2018|1.9|Adição de cenários relacionados a Formas de Pagamento|Luciano Santos|


***


## Cenários

## C045 - Realizar Cadastro - V1.0

### Objetivo:
* Mostrar o processo de cadastro no [aplicativo](aplicativo) de [passageiros](Passageiro)

### Contexto / Pré-Condições: 
* [Passageiro](Passageiro) não tem uma conta Uber
* [Passageiro](Passageiro) deseja utilizar os serviços providos pela Uber

### Atores:
* [Passageiro]((léxico)-Passageiro)

### Recursos: 
* [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((léxico)-Passageiro) entra na loja de aplicativos disponível para seu sistema operacional
* Passageiro baixa o aplicativo da Uber
* Passageiro entra no aplicativo da Uber
* Passageiro insere nome e sobrenome
* Passageiro insere um número de telefone válido
* Passageiro insere um email válido
* Passageiro insere uma senha válida
* Passageiro concorda com Termos de Uso e Declaração de Privacidade

### Pós-Condições:
* Os dados inseridos pelo passageiro são criptografados e salvos em um banco de dados da Uber
* Passageiro está apto a realizar o login para ter acesso as funcionalidades da Uber

### Restrições: 
* O [passageiro]((léxico)-Passageiro) deve ter conexão com a internet

### Exceções: 
* [Celular](Smartphone) deixa de funcionar
* [Aplicativo](Aplicativo) trava
* Falha na transmissão de informações para a central de processamento Uber
* Passageiro insere alguma informação inválida
* Passageiro não concorda com Termos de Uso ou Declaração de Privacidade

### Versões Anteriores:

### Referências:
https://help.uber.com/pt-BR/riders/article/como-crio-uma-conta-uber?nodeId=fdfc0273-f67e-4545-9885-f89d0ca0aacf


## C031 - Fazer Login - V1.1

### Objetivo: 
* Mostrar o processo de login no [aplicativo](aplicativo) de [passageiros](Passageiro)

### Contexto / Pré-Condições: 
* C045 - Realizar Cadastro
* [Passageiro](Passageiro) está com o aplicativo aberto na tela de login

### Atores: 
* [Passageiro]((léxico)-Passageiro)

### Recursos: 
* [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((léxico)-Passageiro) escolhe se deseja logar com número de celular ou com rede social
* Se desejar entrar com rede social, o [passageiro]((léxico)-Passageiro) deve escolher uma [conta](conta) já existente em uma das redes sociais disponíveis
* Se desejar entrar pelo número de telefone, o [passageiro]((léxico)Passageiro) deve inserir seu número de telefone anteriormente cadastrado
* O [passageiro]((léxico)-Passageiro) deve digitar sua senha anteriormente cadastrada

### Pós-Condições:
* Login efetuado
* Passageiro é direcionado a tela inicial do aplicativo

### Restrições: 
* O [passageiro]((léxico)-Passageiro) deve ter conexão com a internet

### Exceções: 
* [Celular](Smartphone) deixa de funcionar
* [Aplicativo](Aplicativo) trava
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-Passageiro) insere um número de telefone não cadastrado na Uber
* [Passageiro]((léxico)-Passageiro) seleciona uma rede social na qual ele não tem conta
* [Passageiro]((léxico)-Passageiro) digita a senha incorretamente

### Versões Anteriores:
* [C031 - Fazer Login - V1.0](fazer-login-no-aplicativo-de-passageiros)

### Referências:

## C043 - Realizar Viagem - V1.1 

### Objetivo: 
* Realizar uma viagem no [aplicativo da Uber](aplicativo).

### Contexto / Pré-Condições: 
* C010 - Solicitar Viagem

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular,  [Aplicativo](aplicativo), Conexão com a Internet, Localização

### Episódios: 
* Passageiro acompanha localização do motorista até chegar ao local de partida
* Passageiro é notificado da chegada do motorista
* Passageiro entra no carro
* Passageiro é entregue em seu destino escolhido

### Pós-Condições:
* Passageiro paga a viagem com o método de pagamento selecionado anteriormente
* Motorista está apto a buscar novos passageiros
* Passageiro pode solicitar novas viagens

### Restrições: 
* Passageiro pode acompanhar o trajeto com a viagem em andamento 

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-passageiro) não está no local de partida
* Motorista não busca passageiro

### Versões Anteriores:
* [C043 - Realizar viagem - V1.0](Realizar-viagem)

### Referências:

* [Cenário 001 - Cancelar Viagem (Passageiro)](cancelar-viagem-passageiro)
* [Cenário 002 - Cancelar Viagem (Motorista)](cancelar-viagem-motorista)
* [Cenário 003 - Cancelar Viagem (Em Andamento)](cancelar-viagem-andamento)
* [Cenário 004 - Adicionar Local Salvo](Adicionar-local-salvo)
* [Cenário 005 - Criar Perfil Familiar](Criar-Perfil-Familiar)
* [Cenário 006 - Avaliação dos Passageiros](avaliação-dos-passageiros)
* [Cenário 007 - Avaliação dos Motoristas](avaliação-dos-motoristas)
* [Cenário 008 - Gorjeta do Motorista em Dinheiro](gorjeta-do-motorista-em-dinheiro)
* [Cenário 009 - Gorjeta do Motorista pelo Aplicativo](gorjeta-do-motorista-pelo-aplicativo)
* [Cenário 010 - Solicitar Viagem](solicitar-viagem)
* [Cenário 011 - Uber Black](uber-black)
* [Cenário 012 - Uber Pool](uber-pool)
* [Cenário 013 - Uber X](uber-x)
* [Cenário 014 - Uber Select](uber-select)
* [Cenário 015 - Uber SUV](uber-suv)
* [Cenário 016 - Adicionar uma Forma de Pagamento](adicionar-uma-forma-de-pagamento)
* [Cenário 017 - Realizar um Pagamento](realizar-pagamento)
* [Cenário 018 - Adicionar um Código Promocional](adicionar-código-promocional)
* [Cenário 019 - Realizar Pagamento com Dinheiro](realizar-pagamento-com-dinheiro)
* [Cenário 020 - Realizar Pagamento com Paypal](realizar-pagamento-com-paypal)
* [Cenário 021 - Criar Perfil de Motoristas](criar-perfil-de-motoristas)
* [Cenário 022 - Fazer Login (Motorista)](fazer-login-motorista)
* [Cenário 023 - Cadastrar Carro de Motorista](cadastrar-carro-de-motorista)
* [Cenário 024 - Adicionar Mais Carros](adicionar-mais-carros)
* [Cenário 025 - Planejamento do Motorista](planejamento-do-motorista)
* [Cenário 026 - Motorista Aceita Corrida](motorista-aceita-corrida)
* [Cenário 027 - Motorista Não Aceita Corrida](motorista-não-aceita-corrida)
* [Cenário 028 - Passageiro SUV e Bag Pega Carona](passageiro-suv-e-bag-pega-carona)
* [Cenário 029 - Passageiro Uber Pegar Carona](passageiro-uber-pegar-carona)
* [Cenário 030 - Passageiro Uber Pool Pega Carona](passageiro-uber-pool-pega-carona)
* [Cenário 031 - Fazer login no Aplicativo de Passageiros](fazer-login-no-aplicativo-de-passageiros)
* [Cenário 032 - Abrir menu do Aplicativo de Passageiros](abrir-menu-do-aplicativo-de-passageiros)
* [Cenário 033 - Editar conta no Aplicativo de Passageiros](editar-conta-no-aplicativo-de-passageiros)
* [Cenário 034 - Selecionar o Destino da Viagem](selecionar-destino-da-viagem)
* [Cenário 035 - Escolher o Tipo de Carro](escolher-o-tipo-de-carro)
* [Cenário 036 - Opiniões sobre o Motorista](opiniões-sobre-o-motorista)
* [Cenário 037 - Relatar um acidente](relatar-um-acidente)
* [Cenário 038 - Escolher forma de pagamento](Escolher-forma-de-pagamento)
* [Cenário 039 - Realizar pagamento com cartão crédito/débito](Realizar-pagamento-com-crédito-débito)
* [Cenário 040 - Realizar pagamento com uber pré-pago](Realizar-pagamento-com-uber-pré-pago)
* [Cenário 041 - Fazer elogio ao motorista](Fazer-elogio)
* [Cenário 042 - Dar feedback ao motorista](Dar-feedback)
* [Cenário 043 - Realizar viagem](Realizar-viagem)
* [Cenário 044 - Visualizar histórico de viagens](visualizar-historico-de-viagens)
* [Cenário 045 - Reportar item perdido](reportar-item-perdido)