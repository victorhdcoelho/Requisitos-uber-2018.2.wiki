|Data|Versão|Descrição|Autor|
|----|------|---------|-----|
| 10/10/2018 | 1.0 |Criação do Documento| Luciano dos Santos|
| 10/10/2018 | 1.1 |Atualização dos critérios de aceitação| Luciano dos Santos|
| 10/10/2018 | 1.2 |Adição de critérios de aceitação| João Pedro |
| 18/11/2018 | 1.1 |Correção de critérios de aceitação| João Pedro |
| 19/11/2018 | 1.6 |Atualização e correção dos critérios de aceitação| João Pedro | 
| 19/11/2018 | 2.0 |Adição de introdução| João Pedro|
***

# Sumário
[1. Introdução](#1-Introdução)

[2. Objetivo](#2-Objetivo)

[3. Metodologia](#3-Metodologia)

[4. Product Backlog](#4-Product-Backlog)

[5. Conclusão](#5-Conclusão)

[6. Referências](#6-Referências)

## 1. Introdução
Este documento tem como objetivo apresentar os critérios de aceitação para as histórias dos usuários 
presentes no product backlog do uber com foco em modelagem de requisitos para metodologia ágil.

## 2. Objetivo
Aplicar a modelagem de requisitos para o levantamento dos critérios de aceitação, que consistem em uma lista de critérios que precisam ser alcançados para que a User Story (USX) atenda os requisitos do usuário e seja aceita pelo Product Owner. Os critérios de aceitação contém informações adicionais que não foram inseridas nas users stories para não poluir o corpo principal do texto.

## 3. Metodologia
Cada integrante do grupo ficou responsável por uma parte das funcionalidades já levantadas anteriormente com a utilização da metodologia de priorização MoScoW, junto à modelagem por Cenários e Casos de Uso. A escolha das funcionalidades chaves para implementação na primeira sprint, se deu pelas necessidades básicas já notadas para a execução do aplicativo.
***

## US001 - Visualizar mapa da minha redondeza
- [ ] O mapa deve utilizar a API do serviço de mapa do Google.
- [ ] Mapa deve mostrar as vias principais.
- [ ] Mapa deve mostrar os carros na redondeza.
- [ ] Mapa deve mostrar os nomes das vias, bairros e grandes estabelecimentos.
- [ ] O mapa deve ser a tela inicial do aplicativo.
- [ ] Para que o mapa seja visualizado o sistema de localização do celular do usuário deve estar ligado.
- [ ] Movimento de pinça faz o mapa ampliar e o movimento contrário faz o mapa diminuir.

## US002 - Re-centralizar meu mapa
- [ ] O botão para re-centralizar o mapa deve se localizar na lateral direita na parte inferior da tela.
- [ ] Deve executar uma animação ao clicar no botão de re-centralizar.
- [ ] A opção deve estar disponível a partir do momento que o usuário amplia ou reduz o mapa.

## US003 - Inserir o meu local de destino
- [ ] O campo para escrever o local de destino deve se localizar na parte superior da tela.
- [ ] O aplicativo deve sugerir locais conforme o usuário digita baseado na API do Google.
- [ ] O aplicativo deve retornar resultados próximos ao que o usuário digitou.
- [ ] Devem ser mostrados os locais salvos do usuário.
- [ ] Deve haver a opção de adicionar destinos de paradas para a viagem.
- [ ] Deve ser possível definir o destino direto no mapa.
- [ ] Deve haver a opção de inserir o destino depois da solicitação da viagem.

## US004 - Visualizar meu histórico de destinos
- [ ] O histórico deve aparecer abaixo do campo de digitar endereço.
- [ ] Cada destino do histórico deve ser clicável.
- [ ] Ao selecionar um destino do histórico, deve ser mostrado o caminho da localização do usuário até esse destino.

## US005 - Ser informado sobre o valor da corrida
- [ ] O valor mostrado deve ser em reais.
- [ ] O valor estimado deve ser calculado com base na distância, horário e quantia de motoristas nas redondezas.
- [ ] Deve ser mostrado o valor da mesma corrida para os outros tipos de veículo.

## US006 - Ser informado sobre o tempo estimado da corrida
- [ ] O tempo estimado deve ser mostrado no formato "Tempo estimado da viagem é de 40 minutos".
- [ ] O tempo estimado deve ser calculado com base na distância do motorista até o passageiro, distância do passageiro até seu destino final e o trânsito que incide sobre o caminho.
- [ ] Deve ser mostrado o tempo de chegada do motorista até a localização do passageiro.

## US007 - Ser informado sobre meu método de pagamento padrão.
- [ ] O método de pagamento padrão deve aparecer na parte inferior esquerda da tela.
- [ ] Deve haver a opção de selecionar outro método de pagamento.
- [ ] O formato para cartões a ser utilizado deve ser (****9999) contendo os últimos 4 dígitos do cartão.
- [ ] Um ícone deve aparecer ilustrando o método de pagamento.

## US008 - Receber avisos de valores de corrida diferentes do normal
- [ ] A mensagem deve ser exibida na parte central da tela, acima da tela de seleção de carros.
- [ ] Deve ser enviada uma notificação ao celular quando a tarifa do embarque mais recente diminuir.
- [ ] A mensagem deve conter a tarifa a alterar o valor da viagem no momento em que é exibida.

## US009 - Visualizar meu histórico de viagens
- [ ] Histórico pode ser acessado através do menu, na opção "Suas viagens".
- [ ] Na opção "Minhas viagens" deve ser mostrado o trajeto percorrido, a data, o carro usado, a avaliação dada ao motorista e o valor da corrida.
- [ ] Devem ser mostradas as opções de reclamação sobre a viagem e recibo. 

## US010 - Avaliar o motorista
- [ ] Quando há corridas não avaliadas, um pop-up de avaliação deve aparecer na tela inicial do aplicativo
- [ ] Uma corrida pode não conter uma avaliação, mas uma avaliação necessariamente contém uma corrida
- [ ] A opção só está disponível no aplicativo do passageiro
- [ ] O passageiro tem que ter acesso as informações da corrida e na mesma tela poder avaliar de 1 a 5 estrelas o rendimento do motorista naquela corrida.
- [ ] As informações devem ser mostradas na tela respeitando o seu limite (sem a opção de scroll).
- [ ] As informações devem ser de fácil entendimento e de fácil leitura.
- [ ] A informações não podem constrastar muito com a paleta de cores do app.
- [ ] Caso a corrida tenha tido uma avaliação muito baixa, deve ser mostrada uma tela para que o passageiro possa explicar o motivo. 

## US011 - Avaliar o passageiro
- [ ] O motorista tem que ter acesso as informações da corrida após seu término, bem como uma barra de 1 a 5 estrelas para avaliar o rendimento do passageiro no seu carro durante a corrida.
- [ ] O motorista tem que ver as infromações na tela de forma de fácil compreensão sem que haja a necessidade de links ou scroll na página para acessar essas informações.
- [ ] As informações devem ser de fácil entendimento e leitura.
- [ ] A informações não podem constrastar muito com a paleta de cores do app.
- [ ] Caso a corrida tenha tido uma avaliação muito baixa, deve ser mostrada uma tela para que o motorista posssa explicar o motivo.

## US012 - Visualizar minha avaliação média (Passageiro)
- [ ] A avaliação média pode ser visualizada no topo do menu
- [ ] A avaliação média deve conter duas casas decimais de precisão
- [ ] A avaliação média deve ser escrita no formato (9,99)
- [ ] A avaliação média deve estar no intervalo de 0,00 a 5,00.

## US013 - Visualizar minha avaliação média (Motorista)
- [ ] A avaliação média pode ser visualizada no topo do menu
- [ ] A avaliação média deve conter duas casas decimais de precisão
- [ ] A avaliação média deve ser escrita no formato (9,99)
- [ ] A avaliação média deve estar no intervalo de 0,00 a 5,00.

## US014 - Receber avisos e notícias da Uber
- [ ] Os avisos devem ser enviados durante a execução do aplicativo.
- [ ] Os avisos devem ser enviados através de notificações push fora do aplicativo.

## US015 - Ter um atalho para ativar o serviço de localização do celular
- [ ] Deve haver um ícone no topo do aplicativo para ativação do serviço.
- [ ] A opção deve redirecionar o usuário para as configurações do GPS do celular.
- [ ] Após a confirmação, deve-se retornar ao funcionamento normal do aplicativo.

## US016 - Ter um menu de acesso rápido as principais funcões do aplicativo
- [ ] O menu deve estar no lado esquerdo da tela do aplicativo
- [ ] A opção de visualizar o perfil deve estar disponível no topo do menu
- [ ] A opção "Suas viagens" deve estar disponível
- [ ] A opção "Ajuda" deve estar disponível
- [ ] A opção "Pagamento" deve estar disponível
- [ ] A opção "Configurações" deve estar disponível

## US017 - Exibir aos passageiros propagandas de outros serviços Uber
- [ ] As propagandas devem ser exibidas no menu lateral do aplicativo
- [ ] As propagandas devem ser exibidas através de notificações push fora do aplicativo

## US018 – Visualizar meu perfil / Motorista
- [ ] Deve ser possível visualizar elogios feitos por passageiros.
- [ ] Devem ser mostrados os comentários feitos pelos passageiros.
- [ ] Devem ser mostradas as conquistas alcançadas pelo motorista.

## US019 – Interagir com o sistema de conquistas / Motorista
- [ ] O usuário deve receber uma conquista quando o requisito para cumpri-la for terminado.
- [ ] O usuário pode visualizar suas conquistas no seu perfil.
- [ ] As conquistas devem estar dispoíveis para visualização dos passageiros.

## US020 - Confirmar minha identidade por foto / Motorista
- [ ] Deve ser pedido ao motorista uma foto de perfil ao se cadastrar no aplicativo.
- [ ] Deve ser uma foto apenas do motorista, sem nenhuma outra pessoa no enquadramento, bem iluminada, com foco e boa resolução.

## US021 – Realizar login pelo número de telefone / Passageiro
- [ ] O sistema deve validar o número e a senha inseridos pelo usuário.
- [ ] O sistema deve enviar um SMS com o código de verificação a ser inserido no momento do cadastro.
- [ ] Deve haver a opção de receber o código de verificação através de ligação telefônica (sem custos).
- [ ] O sistema deve mandar uma mensagem de erro caso o número ou a senha estejam incorretos.

## US022 – Realizar login por rede social / Passageiro
- [ ] O sistema deve validar o login na rede social e a senha inseridos pelo usuário.
- [ ] O sistema deve mandar uma mensagem de erro caso o login da rede social ou a senha estejam incorretos.

## US023 – Receber Ajuda / Passageiro
- [ ] A opção "Ajuda" deve estar no menu lateral do aplicativo. 
- [ ] Deve ser mostrada a última viagem realizada.
- [ ] Deve mostrar a opção de revisão do valor de viagens
- [ ] Deve mostrar a opção de dúvidas sobre a conta e pagamento.
- [ ] Deve mostrar a opção de acessibilidade.
- [ ] Deve mostrar o guia do aplicativo, com tutoriais.
- [ ] Deve mostrar a opção de visualizar o histórico de mensagens do suporte.

## US024 – Alterar configurações de privacidade / Passageiro
- [ ] A opção deve estar disponivel em "Configurações".
- [ ] Deve ser possível editar as preferências de acesso aos dados de localização.
- [ ] Deve ser possível editar as preferências de acesso aos contatos.
- [ ] Deve ser possível editar as mensagens a serem recebidas da Uber.
- [ ] Deve ser possível definir as configurações da sincronização do calendário do celular.

## US025 – Editar minha conta
- [ ] O usuário pode mudar seu nome.
- [ ] O usuário pode mudar seu sobrenome.
- [ ] O usuário pode mudar seu telefone.
- [ ] O usuário pode mudar seu e-mail.
- [ ] O usuário pode mudar sua senha.
- [ ] O usuário pode mudar sua foto de perfil

## US026 – Realizar logout / Passageiro
- [ ] O usuário vai ser direcionado para a tela de login após realizar o logout.
- [ ] A opção deve estar disponível em "Configurações", no menu lateral do aplicativo.

## US027 - Portabilizar o app para android e IOS
- [ ] O aplicativo tem que estar disponível para Android.
- [ ] O aplicativo tem que estar disponível para IOS.
- [ ] O aplicativo tem que estar nas lojas oficiais (Play Store e App Store).

## US028 - Validar se as informações dos endereços realmente existem
- [ ] O aplicativo deve validar a existência do endereço no momento em que este for pesquisado.
- [ ] Deve ser apresentada uma mensagem de erro caso o endereço não seja encontrado ou seja inexistente.

## US029 - Mostrar endereços e pontos de paradas próximos ao local escolhido
- [ ] Ao pesquisar o local de destino, o mapa deve apresentar todos os estabelecimentos que sejam perto daquele escolhido.
- [ ] Os pontos próximos devem estar destacados no mapa do aplicativo.
- [ ] Devem ser mostrados os locais de parada mais utilizados e estes devem estar destacados.

## US030 - Solicitar um uber e fazer a viagem
- [ ] O passageiro, ao pesquisar um endereço, tem que conseguir solicitar um tipo de uber para leva-lo ao destino.
- [ ] O usuário deve poder selecionar o tipo de carro para a viagem.
- [ ] O aplicativo deve mostrar no mapa os carros, correspondentes ao tipo selecionado, próximos à localização da origem da viagem.
- [ ] O aplicativo deve mostrar uma mensagem caso a solicitação seja feita com sucesso.
- [ ] O aplicativo deve mostrar uma mensagem de erro caso a solicitação não tenha sido completada.

## US031 - Cancelar viagem solicitada
- [ ] O motorista tem que ter a opção de cancelar uma viagem que tenha sido solicitada na sua área naquele momento.
- [ ] O motorista tem que ser notificado caso a viagem tenha sido cancelada com sucesso.
- [ ] O motorista tem que ser notifcado caso tenha tido algum erro na hora do cancelamento.
- [ ] O passageiro deve ter a opção de cancelar a viagem a qualquer momento após solicitada. 
- [ ] O passageiro tem que receber a notifacação que o motorista cancelou a viagem na qual ele solicitou.
- [ ] O motorista tem que ter acesso aos dados de cancelamento logo após ele cancelar a viagem, bem como a porcentagem de cancelamentos disponíveis.

## US032 - Notificar motorista da forma de pagamento escolhida pelo passageiro
- [ ] O aplicativo tem que notifcar o motorista da forma de pagamento que foi usada para solicitar a viagem.
- [ ] O motorista deve ser capaz de trasferir o valor do troco via aplicativo caso não tenha troco físico no ato do pagamento.
- [ ] O motorista deve ser capaz de notificar o passageiro acerca do valor de troco necessário para que não ocorram desavenças no ato do pagamento.
- [ ] O passageiro tem que notificar, via app, a cédula(R$100,00; R$50,00 ; R$20,00; ...) que ele levará, caso a opção de pagamento selecionada seja dinheiro.

## US033 - Ver informações do motorista que aceitou a viagem
- [ ] O passageiro deve ter acesso ao perfil do motorista antes do início da viagem
- [ ] As informações devem estar coesas na tela.
- [ ] As informações devem ser apresentadas na tela respeitando o limite da tela do celular (sem opção de scroll). 
- [ ] Todas as informações devem estar em uma forma confortavél com a leitura, com pouco contraste com o restante das cores da tela.

## US034 - Criar um perfil familiar
- [ ] O usuário deve poder escolher uma forma de pagamento padrão.
- [ ] Deve ser mostrada a lista de contatos do usuário. 
- [ ] O usuário deve poder convidar seus familiares que possuem uma conta no aplicativo.
- [ ] O perfil familiar pode suportar até 5 usuários.
- [ ] Os familiares convidados devem receber um e-mail e uma notificação push ou SMS.
- [ ] A opção "criar um perfil familiar" deve estar em "Configurações".

## US035 - Salvar local
- [ ] A opção deve estar disponível quando o usuário for selecionar o endereço de partida e destino.
- [ ] A opção deve estar disponível após finalizar uma viagem.
- [ ] Deve haver um campo para o usuário escolher um nome para o endereço a ser salvo.

## US036 - Justificar o motivo do cancelamento
- [ ] A opção deve estar disponível em "Suas viagens".
- [ ] Devem haver opções usuais/frequentes sobre o motivo do cancelamento.

## US037 - Colocar plano de trabalho

## US038 - Adicionar mais formas de pagamento
- [ ] A opção deve ser exibida no botão "Pagamento", no menu lateral do aplicativo.
- [ ] A opção deve ser exibida ao selecionar uma forma de pagamento para a viagem.
- [ ] Deve ser exibida uma tela com opções de formas de pagamento.
- [ ] O usuário deve poder selecionar uma das formas apresentadas.

## US039 - Adicionar código promocional
- [ ] O usuário deve clicar em "adicionar código promocional".
- [ ] Deve ser exibida uma tela de adicionar código promocional.
- [ ] Dever ser apresentado ao usuário um campo para o usuário inserir o código promocional.
- [ ] O sistema deve validar o código promocional.
- [ ] O sistema deve retornar mensagem do status da operação ao usuário.

## US040 - Visualizar o local do meu passageiro 
- [ ] A localização do passageiro deve ser mostrada no mapa no momento em que a viagem for oferecida ao motorista.
- [ ] Deve ser mostrado no mapa o trajeto até o passageiro.
- [ ] Deve ser exibido o endereço referente à localização do passageiro.

## US041 - Visualizar o melhor trajeto
- [ ] O trajeto deve ser exibido no mapa.
- [ ] Deve ser exibido o tempo estimado para finalização da viagem
- [ ] O trajeto deve conter as paradas escolhidas, caso haja alguma. 

## US042 - Cadastrar Veículo
- [ ] Cadastrar o veículo do Motorista preenchendo os critérios: Fabricante, Modelo, Ano, Placa, Cor
- [ ] Todos os critérios devem ser preenchidos para realização do cadastro

## US043 - Cadastrar mais veículos
### Cadastrar mais veículos do Motorista preenchendo os critérios:
- [ ] Fabricante
- [ ] Modelo
- [ ] Ano
- [ ] Placa
- [ ] Cor
- [ ] Todos os critérios devem ser preenchidos para realização do cadastro

## US044 - Visualizar o número de viagens semanais
- [ ] Através do Menu Principal, deve-se ter um atalho que possa demostrar o número de viagens semanais do motorista.

## US045 - Visualizar os destaques dos melhores motoristas
### Deve-se visualizar quais foram os melhores motoristas destacando por:
- [ ] Semana
- [ ] Mês
- [ ] Geral
- [ ] Por cidade

## US046 - Cadastrar um conta da UBER como Motorista
### Deve-se cadastrar o motorista via uma conta do UBER com os critérios:
- [ ] E-mail
- [ ] Senha
- [ ] Confirmar senha
- [ ] Número de telefone
- [ ] Todos os campos devem ser preenchidos.

## US047 - Fazer login a uma conta da UBER como Motorista
### Para login, deve-se fazer o login pelo celular ou computador
- [ ] Preencher corretamente o campo de e-mail ou telefone
- [ ] Preencher corretamente o campo de senha

## US048 - Realizar pagamento com dinheiro
- [ ]  O usuário deve solicitar viagem.
- [ ]  Deve ser exibida tela com a seleção dos tipos de carros e formas de pagamento.
- [ ]  Usuário deve selecionar a forma de pagamento como dinheiro, se não deve clicar em adicionar forma de pagamento e selecionar dinheiro.
- [ ]  Usuário deve clicar em confirmar uber.

## US049 - Realizar pagamento com crédito/débito
- [ ] O usuário deve solicitar viagem.
- [ ] Deve ser exibida tela com a seleção dos tipos de carros e formas de pagamento.
- [ ] Usuário deve selecionar a forma de pagamento como crédito/débito caso já tenha adicionado essa forma de pagamento, se não deve clicar em adicionar forma de pagamento crédito/débito.
- [ ] Usuário deve clicar em confirmar uber.

## US050 - Realizar pagamento com PayPal
- [ ] O usuário deve solicitar viagem.
- [ ] Deve ser exibida tela com a seleção dos tipos de carros e formas de pagamento.
- [ ] Usuário deve selecionar a forma de pagamento como crédito/débito caso já tenha adicionado essa forma de pagamento, se não deve clicar em adicionar forma de pagamento PayPal.
- [ ] Usuário deve clicar em confirmar uber.

## US051 - Realizar pagamento com uber pré- pago
- [ ] O usuário deve solicitar viagem.
- [ ] Deve ser exibida tela com a seleção dos tipos de carros e formas de pagamento.
- [ ] Usuário deve selecionar a forma de pagamento como uber pré- pago caso já tenha adicionado essa forma de pagamento, se não deve clicar em adicionar forma de pagamento uber pré- pago.
- [ ] Usuário deve clicar em confirmar uber.

## US052 - Excluir conta
- [ ] A opção deve estar disponível em "Configurações".
- [ ] Deve ser exibido um campo para o usuário confirmar sua senha para excluir sua conta.
- [ ] Deve ser exibido uma mensagem para o usuário confirmar a ação.

## US053 - Escolher tipo de carro
- [ ] As opções de carro devem ser exibidas após o usuário escolher a origem e o destino da viagem.
- [ ] Devem ser exibidas as opções de carro disponíveis na sua região.
- [ ] Cada tipo de carro deve possuir um ícone o caracterizando.
- [ ] Deve ser exibido o preço de cada tipo de carro abaixo do ícone.

## US054 - Me cadastrar com meu número de celular
- [ ] O usuário deve inserir um número de celular.
- [ ] Deve ser enviada uma mensagem de confirmação ao número de celular informado.
- [ ] Usuário deve inserir email válido.
- [ ] Usuário deve inserir um nome.
- [ ] Usuário deve inserir um sobrenome.

## US055 - Relatar um acidente
- [ ] O usuário deve poder inserir detalhes sobre data, local, envolvidos e detalhes adicionais.
- [ ] Deve ser exibido um campo para o usuário inserir uma foto do acidente.

## US056 - Solicitar revisão de valores ou taxas
- [ ] Deve ser exibida a opção para o usuário solicitar revisão do valor da viagem.
- [ ] O usuário deve receber uma mensagem informando se houve revisão após o pedido.

## US057 - Agendar viagem
- [ ] Devem ser exibidos os tipos de carro para seleção do usuário.
- [ ] Deve ser possível escolher o horário de início da viagem (para chegada do motorista).
- [ ] Deve ser possível escolher a origem e o destino da viagem.


## 5. Conclusão
Dessa forma tornou-se possível realizar o levantamento das principais funcionalidades que podem ser implementadas na primeira sprint, que são funcionalidades relacionadas ao funcionamento básico do aplicativo, como pagamento, cadastro do motorista/passageiro, cadastro de automóveis e viagem no geral.

## 6. Referências
SERRANO, Maurício; SERRANO, Milene. Requisitos - Aula 20. 2º/2018. Material apresentado para a disciplina de Requisitos de Software no curso de Engenharia de Software da UnB, FGA.

