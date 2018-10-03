# Caso de Uso Aplicativo do Motorista
![](https://image.ibb.co/jrhWPK/Casos_de_Uso_Motorista.png)

# UC001 – Fazer login
# Descrição
 * O Motorista deseja fazer login no aplicativo de Motoristas com uma conta já cadastrada.
# Atores
* Motorista
# Pré-condição
 * O motorista deve ter conexão à internet;
 * O motorista deve ter realizado uma conta de motorista previamente.
# Fluxo Básico de Eventos
 1) O caso se inicia quando o motorista inicia o aplicativo estando deslogado.
 2) O motorista deve escolher entre fazer o login com o número do telefone ou e-mail.
 3) O motorista escolhe fazer o login com o número de celular. Aciona caso de uso “UC002 – Fazer login usando número de telefone”
 4) O motorista faz o login no aplicativo com sucesso.
 5) O caso de uso termina.
# Fluxos alternativos
 * Login por e-mail

Se no passo 2 o usuário escolhe fazer o login por alguma rede social, então
 1) O motorista escolhe fazer o login por e-mail.  Aciona caso de uso “UC003 – Fazer usando número de e-mail”
 2) O caso de uso continua a partir do passo 4.

# Pós-condição
 * O motorista terá acesso às outras funcionalidades do aplicativo.
