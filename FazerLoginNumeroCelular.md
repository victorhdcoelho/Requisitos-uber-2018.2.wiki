# Fazer Login Número Celular - Passageiro
![](https://github.com/victorhdcoelho/Requisitos-uber-2018.2/blob/26_Formas_de_Pagamento_Casos_de_Uso/docs/Casos_de_uso/casos_de_uso.png)

## Descrição
O usuário quer fazer o login no aplicativo a partir do número de celular que ele cadastrou anteriormente.
## Atores
* **Usuário –** O passageiro é o “cliente” da Uber, ele utiliza o aplicativo para ser levado de um local inicial até um destino final.

## Pré-Condições
* O usuário deve estar conectado a internet;
* O usuário deve possuir um cadastro no aplicativo.

## Fluxo Básico
1. O caso se inicia quando o usuário escolhe fazer o login pelo número do celular.
2. O usuário deve preencher o campo destinado ao seu número e sua senha.
3. O usuário faz o login no aplicativo com sucesso.
4. O caso de uso termina.
## Fluxo Alternativo
## Fluxo de exceção
* **FE001** Número digitado incorretamente
Se no passo 2 o usuário preenche o campo de número e/ou senha de forma incorreta, então
1. O usuário rebe uma mensagem informando o erro.
2. O caso de uso volta a repetir o passo 2.

## Pós-Condições
* O usuário deve ter acesso às outras funcionalidades do aplicativo.