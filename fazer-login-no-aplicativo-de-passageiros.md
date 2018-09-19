# Cenário 031 - Fazer login no Aplicativo de Passageiros

### Objetivo: 
* Mostrar o processo de login no [aplicativo](aplicativo) de [passageiros](Passageiro)

### Contexto: 
* [Passageiro](Passageiro) deseja entrar no aplicativo sendo que já está cadastrado
* [Passageiro](Passageiro) está com o aplicativo aberto na tela de login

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
* [Aplicativo]((léxico)-Passageiro) trava
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-Passageiro) seleciona uma rede social na qual ele não tem conta
* [Passageiro]((léxico)-Passageiro) digita a senha incorretamente