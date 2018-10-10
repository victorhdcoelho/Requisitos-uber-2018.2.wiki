# Seleção de Carros
![](http://i66.tinypic.com/ilj486.png)

## descrição
Esse caso de uso relata a forma como é a escolha de categoria de carro tanto do passageiro quanto do motorista.

## Atores
 __Passageiro__ - O passageiro é o “cliente” da Uber, ele utiliza o aplicativo para ser levado de um local inicial até um destino final.
 __Motorista__  -  Motorista é o “funcionário” da Uber, só através dele que as viagens dos passageiros são possíveis.

## Pré-condições
1. O passageiro e o motorista tem que está cadastrado no aplicativo uber das suas respectivas áreas.
2. O passageiro já sabe o local que irá ir.
3. O passageiro deve escolher um carro.
4. O motorista deve ter um carro que segue os parametros da categoria.

## Fluxo Básico
1. O passageiro escolhe o destino que irá ir.
2. O passageiro solicita o carro pela categoria e confirma.
3. O motorista que possui o carro na categoria cadastrada aceita a viagem.

## Fluxo excepção

* FE001-2a - O passageiro não escolhe o carro e fica com o carro padrão que é o Uber X.
* FE002-2a - O passageiro não encontra nenhuma categoria de carro que lhe agrade.

## Pós condição
* O passageiro obter uma preferencia de categoria.