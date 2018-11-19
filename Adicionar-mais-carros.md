## Cenário 024 - Adicionar Mais Carros - V1.0

### Objetivo: 

* Informar a opção de cadastrar um ou mais [carros]((léxico)-carro)

### Contexto: 
* [Motorista]((léxico)-motorista) cadastrar mais [carro]((léxico)-carro).
* Para adição de mais veículos o usuário deve entrar no [Aplicativo do Motorista]((léxico)-aplicativo-motorista) ou [site]((léxico)-site) e logar em seu perfil.

### Atores: 
* [Carro]((léxico)-carro), [Motorista]((léxico)-motorista)

### Recursos: 
* [Smartphone](smartphone)/[Computador]((léxico)-site), [Aplicativo do Motorista]((léxico)-aplicativo-motorista), Conexão com a Internet

### Episódios: 

* O [Motorista]((léxico)-motorista) pode adicionar mais de um [carro]((léxico)-carro) via [Telefone](smartphone) ou [Site]((léxico)-site).
* O [Motorista]((léxico)-motorista) informa seu e-mail ou telefone e senha.
* O [Motorista]((léxico)-motorista) informa as principais informações do novo [carro]((léxico)-carro) a ser [cadastrado](cadastrar-carro-de-motorista): fabricante, o modelo, o ano, a placa do veículo e sua cor exterior.

### Restrições: 
* O [Motorista]((léxico)-motorista) deve ter um [perfil](criar-perfil-de-motoristas) para adicionar o [carro]((léxico)-carro).
* O [Motorista]((léxico)-motorista) deve ter conexão com a internet.

### Exceções: 
* [Site]((léxico)-site) está fora do Ar.
* [Celular deixar de funcionar](problemas-com-o-smartphone).
* [Aplicativo travar](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [UBER]((léxico)-uber).
* [Motorista]((léxico)-motorista) cadastrar alguma informação incorreta.

## Cenário 024 - Adicionar Mais Carros - V1.1

### Objetivo: 

* Informar a opção de cadastrar um ou mais [carros]((léxico)-carro)

### Contexto / Pré-Condições: 
* [Motorista]((léxico)-motorista) cadastrar mais [carro]((léxico)-carro)
* Para adição de mais veículos o usuário deve entrar no [Aplicativo do Motorista]((léxico)-aplicativo-motorista) ou [site]((léxico)-site) e logar em seu perfil
* [C022 - Fazer Login (Motorista)](fazer-login-motorista)

### Atores: 
* [Motorista]((léxico)-motorista)

### Recursos: 
* [Smartphone](smartphone)/[Computador]((léxico)-site), [Aplicativo do Motorista]((léxico)-aplicativo-motorista), Conexão com a Internet

### Episódios: 

* O [Motorista]((léxico)-motorista) pode adicionar mais de um [carro]((léxico)-carro) via [Telefone](smartphone) ou [Site]((léxico)-site)
* O [Motorista]((léxico)-motorista) informa seu e-mail ou telefone e senha
* O [Motorista]((léxico)-motorista) informa as principais informações do novo [carro]((léxico)-carro) a ser [cadastrado](cadastrar-carro-de-motorista): fabricante, o modelo, o ano, a placa do veículo e sua cor exterior

### Pós-Condições:
* [Carro]((léxico)-carro) é avaliado pela [Uber]((léxico)-uber)

### Restrições: 
* O [Motorista]((léxico)-motorista) deve ter um [perfil](criar-perfil-de-motoristas) para adicionar o [carro]((léxico)-carro)
* O [Motorista]((léxico)-motorista) deve ter conexão com a internet

### Exceções: 
* [Site]((léxico)-site) está fora do ar
* [Celular deixar de funcionar](problemas-com-o-smartphone)
* [Aplicativo travar](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* [Motorista]((léxico)-motorista) cadastrar alguma informação incorreta
