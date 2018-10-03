# Caso de Uso: Adicionar Local Salvo

![Caso de Uso: Adicionar Local Salvo](http://i63.tinypic.com/10hkq4w.jpg)

## Descrição
Este caso de uso relata como um passageiro adiciona um local salvo no aplicativo da Uber.

## Atores
* **Passageiro –** O passageiro é o “cliente” da Uber, ele utiliza o aplicativo para ser levado de um local inicial até um destino final.
* **Uber –** Uber é a “plataforma” de negócio, através dela que as viagens são requisitadas e o pagamento é realizado.

## Pré-Condições
* Passageiro deseja salvar um local
* Passageiro possui conexão com a internet
* Passageiro está com o aplicativo aberto

## Fluxo Básico
1. Passageiro abre menu lateral
2. Passageiro abre menu de configurações
3. Passageiro seleciona “Adicionar Local Salvo”
4. Passageiro digita endereço do local que deseja salvar
5. Passageiro define nome que deseja dar ao local
6. Passageiro confirma local salvo

## Fluxo Alternativo
* **FA004- 4a-** Passageiro seleciona o local manualmente

## Fluxo de Exceção
* **FE007- 4a-** Passageiro digita um endereço inexistente
* **FE008- 5a-** Passageiro define nome de local repetido

## Pós-Condições
* Local salvo aparece na tela inicial do aplicativo
