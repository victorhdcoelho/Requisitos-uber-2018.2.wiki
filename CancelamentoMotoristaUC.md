
# Caso de Uso: Cancelamento de Viagem - Motorista
![Caso de Uso: Cancelamento Motorista](http://i64.tinypic.com/29fcgls.jpg)
## Descrição
Este caso de uso relata como é feito o cancelamento de viagem por parte do motorista, no aplicativo da Uber.
## Atores
* **Passageiro –** O passageiro é o “cliente” da Uber, ele utiliza o aplicativo para ser levado de um local inicial até um destino final.
* **Motorista –** Motorista é o “funcionário” da Uber, só através dele que as viagens dos passageiros são possíveis.
* **Uber –** Uber é a “plataforma” de negócio, através dela que as viagens são requisitadas e o pagamento é realizado.

## Pré-Condições
* Passageiro solicitou uma viagem
* Motorista confirmou a viagem
* Motorista deseja cancelar a viagem
* Passageiro ainda não entrou no carro do motorista

## Fluxo Básico
1. Motorista solicita cancelamento
2. Motorista recebe informações acerca do cancelamento
3. Motorista informa motivo do cancelamento
4. Motorista confirma cancelamento
5. Passageiro recebe a informação da viagem cancelada

## Fluxo Alternativo
* **FA003- 4a-** Motorista não confirma cancelamento – Fim do Fluxo

## Fluxo de Exceção
* **FE004- 2a-** Motorista não recebe informações sobre o cancelamento
* **FE005- 3a-** Motorista não informa o motivo do cancelamento
* **FE006- 5a-** Passageiro não recebe informação da viagem cancelada

## Pós-Condições
* Passageiro está apto a solicitar nova viagem
* Motorista está apto a receber nova viagem
* O índice de viagens canceladas do motorista deve subir

