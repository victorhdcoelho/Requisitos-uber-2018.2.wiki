## Cenário 033 - Editar conta no Aplicativo de Passageiros - V1.0

### Objetivo: 
* Descrever as etapas para configurar a conta no [aplicativo](aplicativo) de passageiros

### Contexto: 
* [Passageiro]((Léxico)-Passageiro) deseja editar suas configurações
* [Passageiro]((Léxico)-Passageiro) está com o aplicativo aberto na tela inicial

### Atores: 
* [Passageiro]((Léxico)-Passageiro)

### Recursos: 
* Celular, [aplicativo](aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) abre [menu]((Léxico)-Menu) lateral
* [Passageiro]((Léxico)-Passageiro) abre menu de configurações
* [Passageiro]((Léxico)-Passageiro) seleciona bloco com sua foto, seu nome e seu número
* [Passageiro]((Léxico)-Passageiro) vê os campos com seus dados na tela
* [Passageiro]((Léxico)-Passageiro) altera os dados que ele desejar
* [Passageiro]((Léxico)-Passageiro) salva as alterações feitas
* Alterações ficam salvas pelo [aplicativo](aplicativo) (pós-condição)

### Restrições: 
* O [Passageiro]((Léxico)-Passageiro) deve digitar as novas alterações corretamente

### Exceções: 
* Celular deixa de funcionar
* [aplicativo](aplicativo) trava
* Falha na transmissão de informações para a central de processamento Uber

## Cenário 033 - Editar conta no Aplicativo de Passageiros - V1.1

### Objetivo: 
* Descrever as etapas para editar a conta no [aplicativo](aplicativo) de [passageiros]((Léxico)-Passageiro)

### Contexto: 
* [Passageiro]((Léxico)-Passageiro) deseja editar suas configurações
* [Passageiro]((Léxico)-Passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)

### Atores: 
* [Passageiro]((Léxico)-Passageiro)

### Recursos: 
* [Celular](smartphone), [aplicativo](aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) abre [menu lateral]((Léxico)-Menu)
* [Passageiro]((Léxico)-Passageiro) abre aba de configurações
* [Passageiro]((Léxico)-Passageiro) seleciona bloco com sua foto, seu nome e seu número
* [Passageiro]((Léxico)-Passageiro) vê os campos com seus dados na tela
* [Passageiro]((Léxico)-Passageiro) altera os dados que ele desejar
* [Passageiro]((Léxico)-Passageiro) salva as alterações feitas

### Pós-Condições:
* Alterações ficam salvas pelo [aplicativo](aplicativo)

### Restrições: 
* O [Passageiro]((Léxico)-Passageiro) deve digitar as novas alterações corretamente

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)