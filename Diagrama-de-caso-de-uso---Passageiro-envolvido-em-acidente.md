![](https://image.ibb.co/gtgKBz/Passageiro_acidente_CS.png)
# Especificação de caso de uso: Passageiro envolvido em acidente

## Descrição
Este caso de uso relata como o passageiro informa sobre um acidente no qual ele se envolveu durante uma viagem.
## Atores
* **Passageiro –** O passageiro é o “cliente” da Uber, ele utiliza o aplicativo para ser levado de um local inicial até um destino final.

* **Uber –** Uber é a “plataforma” de negócio, através dela que as viagens são requisitadas e o pagamento é realizado.

## Pré-Condições
* Passageiro realizou a viagem
* Acidente ocorrido durante a execução da viagem
* Passageiro foi prejudicado com o acidente (ferimentos/atraso na viagem)

## Fluxo Básico
1. Passageiro abre o aplicativo
2. Passageiro clica na seção "Suas viagens"
3. Passageiro seleciona a viagem na qual ocorreu o acidente.
4. Passageiro seleciona a opção "Eu me envolvi em um acidente"
5. Passageiro insere as informações sobre o acidente
6. Passageiro envia o relato.
7. Suporte da Uber recebe as informações

## Fluxo de Exceção
* **FE001- 1a-** Passageiro não possui conexão de internet no celular 
* **FE002- 5a-** Passageiro insere informações inválidas nos campos
* **FE003- 6a-** Conexão interrompida durante o envio
* **FE007- 7a-** Suporte da Uber não recebe as informações 

## Pós-Condições
* Passageiro consegue realizar o relato do acidente
* Suporte da Uber ressarce o passageiro prejudicado