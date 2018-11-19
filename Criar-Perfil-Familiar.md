## Cenário 005 - Criar Perfil Familiar - V1.0

### Objetivo: 
* Descrever as etapas para configurar um [perfil familiar]((léxico)-perfil-familiar) no [aplicativo da Uber](aplicativo).

### Contexto: 
* [Passageiro]((léxico)-passageiro) deseja configurar um [perfil familiar]((léxico)-perfil-familiar)
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial

### Atores: 
* [Passageiros]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((léxico)-passageiro) abre [menu lateral]((léxico)-menu)
* [Passageiro]((léxico)-passageiro) abre menu de configurações
* [Passageiro]((léxico)-passageiro) seleciona “Configure seu Perfil Familiar”
* [Passageiro]((léxico)-passageiro) recebe informações acerca do funcionamento do [perfil familiar]((léxico)-perfil-familiar)
* [Passageiro]((léxico)-passageiro) escolhe entre os contatos salvos no celular
* [Passageiro]((léxico)-passageiro) aceita os termos de serviço
* Convite é enviado para os membros chamados (pós-condição)
* [Perfil familiar]((léxico)-perfil-familiar) é formado após ao menos um convite ser aceito (pós-condição)

### Restrições: 
* [Passageiro]((léxico)-passageiro) pode selecionar até quatro contatos para formar um [perfil familiar]((léxico)-perfil-familiar) (Episódio 5)
* O [passageiro]((léxico)-passageiro) deve ter conexão com a internet


### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-passageiro) seleciona os contatos errados

### Fonte:
https://help.uber.com/pt_BR/h/eb8c3d1b-a604-41df-a0dc-2f45d8a2d5e9

---

## Cenário 005 - Criar Perfil Familiar - V1.1

### Objetivo: 
* Descrever as etapas para configurar um [perfil familiar]((léxico)-perfil-familiar) no [aplicativo da Uber](aplicativo)

### Contexto / Pré-Condições: 
* [Passageiro]((léxico)-passageiro) deseja configurar um [perfil familiar]((léxico)-perfil-familiar)
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial
* [C031 - Fazer login](fazer-login-no-aplicativo-de-passageiros)

### Atores: 
* [Passageiros]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((léxico)-passageiro) abre [menu lateral]((léxico)-menu)
* [Passageiro]((léxico)-passageiro) abre menu de configurações
* [Passageiro]((léxico)-passageiro) seleciona “Configure seu Perfil Familiar”
* [Passageiro]((léxico)-passageiro) recebe informações acerca do funcionamento do [perfil familiar]((léxico)-perfil-familiar)
* [Passageiro]((léxico)-passageiro) escolhe entre os contatos salvos no celular
* [Passageiro]((léxico)-passageiro) aceita os termos de serviço


### Pós-Condições:
* Convite é enviado para os membros chamados
* [Perfil familiar]((léxico)-perfil-familiar) é formado após ao menos um convite ser aceito

### Restrições: 
* [Passageiro]((léxico)-passageiro) pode selecionar até quatro contatos para formar um [perfil familiar]((léxico)-perfil-familiar)
* O [passageiro]((léxico)-passageiro) deve ter conexão com a internet

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* [Passageiro]((léxico)-passageiro) seleciona os contatos errados

### Referências:
https://help.uber.com/pt_BR/h/eb8c3d1b-a604-41df-a0dc-2f45d8a2d5e9