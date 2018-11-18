# Caso de Uso Aplicativo do Motorista

## Versão 1.0 

![](https://image.ibb.co/jrhWPK/Casos_de_Uso_Motorista.png)

## Versão 2.0

![](https://image.ibb.co/nudNjf/Casos-de-Uso-Login-Motorista-V-1-0.png)

# UC001 – Fazer login

## Descrição
 * O Motorista deseja fazer login no aplicativo de Motoristas com uma conta já cadastrada.

## Atores
* Motorista

## Pré-condição
 * O motorista deve ter conexão à internet;
 * O motorista deve ter realizado uma conta de motorista previamente.

## Fluxo Básico de Eventos
 1) O caso se inicia quando o motorista inicia o aplicativo estando deslogado.
 2) O motorista deve escolher entre fazer o login com o número do telefone ou e-mail.
 3) O motorista escolhe fazer o login com o número de celular. Aciona caso de uso “UC002 – Fazer login usando número de telefone”
 4) O motorista faz o login no aplicativo com sucesso.
 5) O caso de uso termina.

## Fluxos alternativos
 * Login por e-mail
 * Se no passo 2 o usuário escolhe fazer o login por alguma rede social, então
    1) O motorista escolhe fazer o login por e-mail.  Aciona caso de uso “UC003 – Fazer usando número de e-mail”
    2) O caso de uso continua a partir do passo 4.

## Pós-condição
 * O motorista terá acesso às outras funcionalidades do aplicativo.

# UC002 – Fazer login usando número de telefone

## Breve descrição

* O Motorista deseja fazer login no aplicativo de Motoristas utilizando o número de
telefone cadastrado.

## Breve Descrição 
* Motorista

## Pré-condição
* O motorista deve ter conexão à internet;
* O motorista deve ter realizado uma conta de motorista previamente.

## Fluxo Básico

1. O caso se inicia quando o motorista inicia o aplicativo estando deslogado.
2. O motorista faz o login preenchendo corretamente o número do telefone e
senha.
3. O motorista faz o login no aplicativo com sucesso.
4. O caso de uso termina.

## Fluxos de Exerção
* Número de telefone ou senha digitados incorretamente.
* Se no passo 2 o motorista digitar senha ou número de telefone incorreto no login então:
    1. O motorista recebe a mensagem de dados incorretos.
    2. O caso de uso repete no passo 2.

## Pós-condição
* O motorista terá acesso às outras funcionalidades do aplicativo.

# UC003 – Fazer login usando e-mail

## Breve descrição
* O Motorista deseja fazer login no aplicativo de Motoristas utilizando e-mail cadastrado.

## Breve descrição dos atores
* Motorista

## Pré-condição
* O motorista deve ter conexão à internet;
* O motorista deve ter realizado uma conta de motorista previamente.

## Fluxo Básico
1. O caso se inicia quando o motorista inicia o aplicativo estando deslogado.
2. O motorista faz o login preenchendo corretamente o e-mail e senha.3. O motorista faz o login no aplicativo com sucesso.
4. O caso de uso termina.

## Fluxos de Exerção
* e-mail ou senha digitados incorretamente.
* Se no passo 2 o motorista digitar senha ou e-mail incorretos no login então:
    1. O motorista recebe a mensagem de dados incorretos.
    2. O caso de uso repete no passo 2.

## Pós-condição
* O motorista terá acesso às outras funcionalidades do aplicativo.
