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
|19/11/2018|2.0|Adição de nova versão dos 46 cenários existentes| Renan Schadt e Rômulo Souza|
|19/11/2018|2.1|Adição da estrutura da página| Renan Schadt e Rômulo Souza|

***
## 1. Introdução

Os cenários são uma técnica de modelagem, com foco em requisitos funcionais, que descreve processos em forma de episódios, ele se divide em: objetivo, contexto/pré-condição, atores, recursos, episódios,pós-condições, restrições e exceções.

## 2. Objetivos

Este documento tem por finalidade apresentar os cenários identificados no aplicativo da Uber.

## 3. Metodologia

O grupo dividiu o aplicativo em setores e cada membro ficou responsável por um setor. Entre eles, podemos destacar os setores: passageiro, motorista, avaliação, cancelamento de viagem e pagamento. Antes da entrega final, todos os cenários foram refatorados, adotando um novo padrão de modelagem e com linkagem completa. Nessa refatoração, foram encontrados alguns cenários repetidos e, portanto, não foram evoluídos. Esses cenários estão representados nos seus respectivos links. Ressalta-se que essa repetição ocorre devido a setores com intersecção.

## 4. Cenários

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
* [Cenário 028 - Passageiro SUV e Bag Pega Carona (Cenário Repetido e Não Evoluído)](passageiro-suv-e-bag-pega-carona)
* [Cenário 029 - Passageiro Uber Pegar Carona (Cenário Repetido e Não Evoluído)](passageiro-uber-pegar-carona)
* [Cenário 030 - Passageiro Uber Pool Pega Carona (Cenário Repetido e Não Evoluído)](passageiro-uber-pool-pega-carona)
* [Cenário 031 - Fazer login no Aplicativo de Passageiros](fazer-login-no-aplicativo-de-passageiros)
* [Cenário 032 - Abrir menu do Aplicativo de Passageiros](abrir-menu-do-aplicativo-de-passageiros)
* [Cenário 033 - Editar conta no Aplicativo de Passageiros](editar-conta-no-aplicativo-de-passageiros)
* [Cenário 034 - Selecionar o Destino da Viagem](selecionar-destino-da-viagem)
* [Cenário 035 - Escolher o Tipo de Carro](escolher-o-tipo-de-carro)
* [Cenário 036 - Opiniões sobre o Motorista](opiniões-sobre-o-motorista)
* [Cenário 037 - Relatar um acidente](relatar-um-acidente)
* [Cenário 038 - Escolher forma de pagamento (Cenário Repetido e Não Evoluído)](Escolher-forma-de-pagamento)
* [Cenário 039 - Realizar pagamento com cartão crédito/débito](Realizar-pagamento-com-crédito-débito)
* [Cenário 040 - Realizar pagamento com uber pré-pago](Realizar-pagamento-com-uber-pré-pago)
* [Cenário 041 - Fazer elogio ao motorista](Fazer-elogio)
* [Cenário 042 - Dar feedback ao motorista](Dar-feedback)
* [Cenário 043 - Realizar viagem](Realizar-viagem)
* [Cenário 044 - Visualizar histórico de viagens](visualizar-historico-de-viagens)
* [Cenário 045 - Reportar item perdido](reportar-item-perdido)
* [Cenário 046 - Realizar cadastro](realizar-cadastro)

## 5. Conclusões

Com os cenários, foi possível ter o fluxo de diversos processos dentro do aplicativo da Uber. Através destes, também foi possível criar e validar requisitos funcionais.
