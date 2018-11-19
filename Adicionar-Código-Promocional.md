## Cenário 018 - Adicionar Código Promocional - V1.0

### Objetivo:
* [Inserir um código promocional]((léxico)-adicionar-um-código-promocional)

### Contexto: 
* Após adquiri um cupom promocional usuário deseja utilizar.

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular, Corrida, Aplicativo, Conexão com a Internet.

### Episódios: 
* [Passageiro]((léxico)-passageiro) inicia o app da Uber.
* [Passageiro]((léxico)-passageiro) abre menu lateral.
* [Passageiro]((léxico)-passageiro) seleciona Pagamento.
* [Passageiro]((léxico)-passageiro) seleciona [adicionar código promocional]((léxico)-adicionar-um-código-promocional).
* [Passageiro]((léxico)-passageiro) aguarda verificação de código promocional.
* [Passageiro]((léxico)-passageiro) recebe resposta que o [Código Promocional foi aceito]((léxico)-código-promocional-aceito).

### Restrições:
* O [passageiro]((léxico)-passageiro) deve possuir um código promocional
* O código deve ser válido

### Exceções:
* Celular deixa de funcionar
* Travamento do aplicativo
* Falha na transmissão de informações para a central de processamento Uber
* Código inválido

### Fontes: 
* Aplicativo Uber.
* Uber Ajuda - https://help.uber.com/pt_BR/h/f9120b9c-e841-4077-b49d-ef30faf8c733
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY

## Cenário 018 - Adicionar Código Promocional - V1.1

### Objetivo:
* [Inserir um código promocional]((léxico)-adicionar-um-código-promocional)

### Contexto / Pré-Condições: 
* Após receber um cupom promocional, usuário deseja utilizá-lo
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Corrida](viagem), [Aplicativo](aplicativo), Conexão com internet

### Episódios: 
* [Passageiro]((léxico)-passageiro) inicia o app da [Uber][Uber]((léxico)-uber)
* [Passageiro]((léxico)-passageiro) abre [menu lateral]((léxico)-menu)
* [Passageiro]((léxico)-passageiro) seleciona Pagamento
* [Passageiro]((léxico)-passageiro) seleciona [adicionar código promocional]((léxico)-adicionar-um-código-promocional)

### Pós-Condições:
* [Passageiro]((léxico)-passageiro) aguarda verificação de código promocional
* [Passageiro]((léxico)-passageiro) recebe resposta que o [Código Promocional foi aceito]((léxico)-código-promocional-aceito)

### Restrições:
* O [passageiro]((léxico)-passageiro) deve possuir um código promocional
* O código deve ser válido

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* Código inválido

### Referências: 
* Aplicativo Uber
* Uber Ajuda - https://help.uber.com/pt_BR/h/f9120b9c-e841-4077-b49d-ef30faf8c733
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY