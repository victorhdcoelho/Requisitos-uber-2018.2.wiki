## Descrição
Este caso de uso relata como é feito o processo de realizar um pagamento com crédito/débito por parte do passageiro, no aplicativo da Uber.
## Atores
* **Passageiro –** O passageiro é o “cliente” da Uber, ele utiliza o aplicativo para ser levado de um local inicial até um destino final.
* **Uber –** Uber é a “plataforma” de negócio, através dela que as viagens são requisitadas e o pagamento é realizado.

## Pré-Condições
* Passageiro deve estar logado no aplicativo. 
* Passageiro deve ter solicitado uma viagem. 
* Passageiro deve possuir cartão de crédito/débito.

## Fluxo Básico
1. O caso de uso começa quando o passageiro solicita uma viagem.
2. Passageiro é apresentado a tela de pagamento.
3. Passageiro seleciona  crédito/débito como forma de pagamento.
4. O Passageiro é redirecionado para a tela de cartão de crédito/débito e seleciona cartão 	de preferência.
5. Sistema uber processa pagamento e retorna resposta para o passageiro.
## Fluxo Alternativo
* **FA001** Caso o pagamento com crédito/débito seja recusado o uber retornará mensagem de erro e o passageiro deve selecionar outra forma de pagamento. – Fim do Fluxo

## Fluxo de Exceção

## Pós-Condições
* Pagamento com crédito/débito realizado.
