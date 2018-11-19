## Cenário 031 - Fazer login no Aplicativo de Passageiros - V1.0

### Objetivo: 
* Mostrar o processo de login no [aplicativo](aplicativo) de [passageiros](Passageiro)

### Contexto: 
* [Passageiro]((Léxico)-Passageiro) deseja entrar no aplicativo sendo que já está cadastrado
* [Passageiro]((Léxico)-Passageiro) está com o aplicativo aberto na tela de login

### Atores: 
* [Passageiros]((léxico)-Passageiro)

### Recursos: 
* [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((léxico)-Passageiro) [escolhe]((léxico)escolher) se deseja logar com número de celular ou com rede social
* Se desejar entrar com rede social, o [passageiro]((léxico)-Passageiro) deve escolher uma [conta](conta) já existente em uma das redes sociais disponíveis
* Se desejar entrar pelo número de telefone, o [passageiro]((léxico)Passageiro) deve inserir seu número de telefone anteriormente cadastrado.
* O [passageiro]((léxico)-Passageiro) deve digitar sua senha anteriormente cadastrada

### Restrições: 
* O [passageiro]((léxico)-Passageiro) deve digitar um número existente, caso ele queira entrar com o número do [telefone](Smartphone)
* O [passageiro]((léxico)-Passageiro) deve ter conexão com a internet


### Exceções: 
* [Celular](Smartphone) deixa de funcionar
* [Aplicativo](Aplicativo) trava
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-Passageiro) seleciona uma rede social na qual ele não tem conta
* [Passageiro]((léxico)-Passageiro) digita a senha incorretamente

## Cenário 031 - Fazer Login no Aplicativo de Passageiros - V1.1

### Objetivo: 
* Mostrar o processo de login no [aplicativo](aplicativo) de [passageiros](Passageiro)

### Contexto / Pré-Condições: 
* [C046 - Realizar Cadastro](realizar-cadastro)
* [Passageiro]((Léxico)-Passageiro) está com o [aplicativo](aplicativo) aberto na tela de login

### Atores: 
* [Passageiro]((léxico)-Passageiro)

### Recursos: 
* [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((léxico)-Passageiro) escolhe se deseja logar com número de celular ou com rede social
* Se desejar entrar com rede social, o [passageiro]((léxico)-Passageiro) deve escolher uma conta já existente em uma das redes sociais disponíveis
* Se desejar entrar pelo número de telefone, o [passageiro]((léxico)Passageiro) deve inserir seu número de telefone anteriormente cadastrado
* O [passageiro]((léxico)-Passageiro) deve digitar sua senha anteriormente cadastrada

### Pós-Condições:
* Efetuar login
* [Passageiro]((léxico)-Passageiro) é direcionado a tela inicial do [aplicativo](aplicativo)

### Restrições: 
* O [passageiro]((léxico)-Passageiro) deve ter conexão com a internet

### Exceções: 
* [Celular](Smartphone) deixa de funcionar
* [Aplicativo](Aplicativo) trava
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* [Passageiro]((léxico)-Passageiro) insere um número de telefone não cadastrado na [Uber]((léxico)-uber)
* [Passageiro]((léxico)-Passageiro) seleciona uma rede social na qual ele não tem conta
* [Passageiro]((léxico)-Passageiro) digita a senha incorretamente