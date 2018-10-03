# Aplicativo - Passageiro
![](https://github.com/victorhdcoelho/Requisitos-uber-2018.2/blob/24-fazer-casos-de-uso-aplicativo-passageiro/docs/Casos_de_uso/casos_de_uso.png)

## Descrição
O usuário deseja fazer o login o aplicativo com uma conta já cadastrada anteriormente.
## Atores
* **Usuário –** O passageiro é o “cliente” da Uber, ele utiliza o aplicativo para ser levado de um local inicial até um destino final.

## Pré-Condições
* O usuário deve estar conectado a internet;
* O usuário deve possuir um cadastro no aplicativo.

## Fluxo Básico
1. O caso se inicia quando o usuário inicia o aplicativo estando deslogado.
2. O usuário deve escolher entre fazer o login com o número do celular ou por alguma rede social.
3. O usuário escolhe fazer o login com o número de celular. Aciona caso de uso “UC002 – Fazer o login pelo número de celular.”
4. O usuário faz o login no aplicativo com sucesso.
5. O caso de uso termina.
## Fluxo Alternativo
* **FA001** Login por rede social
Se no passo 2 o usuário escolhe fazer o login por alguma rede social, então
1. O usuário escolhe fazer o login por rede social. Aciona caso de uso “UC003 – Fazer o login por rede social.”
2. O caso de uso continua a partir do passo 4.

## Fluxo de Exceção

## Pós-Condições
* O usuário deve ter acesso às outras funcionalidades do aplicativo.