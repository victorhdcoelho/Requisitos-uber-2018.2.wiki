## C046 - Realizar Cadastro - V1.0

### Objetivo:
* Mostrar o processo de cadastro no [aplicativo](aplicativo) de [passageiros](Passageiro)

### Contexto / Pré-Condições: 
* [Passageiro]((Léxico)-Passageiro) não tem uma conta Uber
* [Passageiro]((Léxico)-Passageiro) deseja utilizar os serviços providos pela Uber

### Atores:
* [Passageiro]((léxico)-Passageiro)

### Recursos: 
* [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((léxico)-Passageiro) entra na loja de aplicativos disponível para seu sistema operacional
* [Passageiro]((léxico)-Passageiro) baixa o aplicativo da Uber
* [Passageiro]((léxico)-Passageiro) entra no aplicativo da Uber
* [Passageiro]((léxico)-Passageiro) insere nome e sobrenome
* [Passageiro]((léxico)-Passageiro) insere um número de telefone válido
* [Passageiro]((léxico)-Passageiro) insere um email válido
* [Passageiro]((léxico)-Passageiro) insere uma senha válida
* [Passageiro]((léxico)-Passageiro) concorda com Termos de Uso e Declaração de Privacidade

### Pós-Condições:
* Os dados inseridos pelo [passageiro]((léxico)-Passageiro) são criptografados e salvos em um banco de dados da Uber
* [Passageiro]((léxico)-Passageiro) está apto a realizar o login para ter acesso as funcionalidades da Uber

### Restrições: 
* O [passageiro]((léxico)-Passageiro) deve ter conexão com a internet

### Exceções: 
* [Celular](Smartphone) deixa de funcionar
* [Aplicativo](Aplicativo) trava
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-Passageiro) insere alguma informação inválida
* [Passageiro]((léxico)-Passageiro) não concorda com Termos de Uso ou Declaração de Privacidade

### Referências:
https://help.uber.com/pt-BR/riders/article/como-crio-uma-conta-uber?nodeId=fdfc0273-f67e-4545-9885-f89d0ca0aacf