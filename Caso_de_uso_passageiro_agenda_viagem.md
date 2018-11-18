# Passageiro agenda viagem

## Versão 1.0

![](https://github.com/victorhdcoelho/Requisitos-uber-2018.2/blob/25-passageiro-solicita-viagem/docs/CasoDeUso/passageiro_solicitar_carro.png)

## Versão 2.0

![](https://image.ibb.co/gq87Zf/US2.png)

## Descrição
Esse caso de uso relata a forma como é agendado a viagem por parte do passageiro da uber.

## Atores
 Passageiro, motorista.

## Pré-condições
1. O passageiro e o motorista tem que está cadastrado no aplicativo Uber das suas respectivas áreas.
2. O passageiro já sabe o local que irá ir.
3. O motorista tem que aceitar a corrida para que seja seguido o fluxo.
4. O passageiro tem que reservar 15 minutos antes de pegar a viagem.

## Fluxo Básico
1. O passageiro escolhe o destino que irá ir.
2. O passageiro solicita o carro pelo preço e confirma.
3. A viagem fica agendada para o local determinado.
4. Na hora que chegar a hora da corrida o motorista é notificado e o passageiro também.
5. O motorista vai em direção ao passageiro para que possa dar a carona.
6. O motorista e o passageiro são notificados pelo aplicativo da chegada do carro ao local.
7. O passageiro é pego pelo motorista e levado ao destino.

## Fluxo alternativo
* O motorista cancela a viagem durante o percurso.
* Passageiro cancela a viagem com antecedência.
* O passageiro cancela a viagem na hora de escolher o tipo de carro e o preço.

## Fluxo excepção

* O aplicativo apresenta mal funcionamento.
* A internet está instável e não envia a notificação.
* Cancelamento requerido mas não feito.
* O agendamento é feito mas o motorista não responde.

## Pós condição
* A viagem ser tranquila e o passageiro está satisfeito.
* O passageiro já pode agendar e pedir novas viagens.
* O motorista pode atender novos pedidos.
