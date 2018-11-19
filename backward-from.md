|Data|Versão|Descrição|Autor|
|----|------|---------|-----|
|18/11/2018|1.0|Transferência da tabela do Drive para a Wiki|João Vítor|
|19/11/2018|1.1|Linkagem dos RichPictures|João Vítor|
|19/11/2018|1.2|Linkagem das Técnicas de Elicitação|João Vítor|
|19/11/2018|1.3|Linkagem dos Cenários e Léxicos|João Vítor|
|19/11/2018|1.4|Linkagem do Backlog de Produto|João Vítor|
|19/11/2018|1.5|Linkagem dos NFR Softgoal|João Vítor|
|19/11/2018|1.6|Linkagem dos IStar|João Vítor|
|19/11/2018|1.8|Linkagem dos Casos de Uso|João Lucas|
|19/11/2018|1.9|Arrumando as linkagens de Richpictures|João Lucas|
|19/11/2018|1.10|Arrumando as linkagens de Cenários|João Lucas|
|19/11/2018|1.11|Arrumando as linkagens de Léxicos|João Lucas|
|19/11/2018|2.0|Dividindo a tabela em duas para melhor visualização|João Lucas|

## Backward-From: Requisitos Funcionais

|  **ID** | **Requisitos** | **Rich Picture** | **Técnicas de Elicitação** | **Cenários** | **Léxicos** |
|  :------: | :------: | :------: | :------: | :------: | :------: | 
|  **RF001** | **Realizar cadastro** | [RP007](Versao1-0)<br/>[RP015](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao) | [C021](Criar-Perfil-de-Motoristas)<br/> | [L016]((Léxico)-Conta)<br/>[L026]((Léxico)-Motorista)<br/>[L033]((Léxico)-Passageiro) | [UC13](Caso_de_uso_login) | [US046](Backlog-de-produto)<br/> | [NFR02](NFR-Softgoal)<br/>[NFR05](NFR-Softgoal) |  |
|  **RF002** | **Efetuar login** | [RP006](Versao1-0) | [ST1](StoryTelling)<br/>[OBS1](Observacao) | [C022](Fazer-Login-Motorista) | [L016]((Léxico)-Conta) | [UC08](FazerLogin)<br/>[UC09](FazerLoginNumeroCelular)<br/>[UC10](FazerLogin-Motorista)<br/>[UC13](Caso_de_uso_login) | [US047](Backlog-de-produto) | [NFR05](NFR-Softgoal) |  |
|  **RF003** | **Editar o perfil de usuário** |  | [ST1](StoryTelling)<br/>[OBS1](Observacao) |  | [L026]((Léxico)-Motorista)<br/>[L033]((Léxico)-Passageiro) | [UC08](FazerLogin)<br/>[UC14](Aplicativo-Motorista)<br/>[UC15](AbrirConfig) | [US025](Backlog-de-produto) |  |  |
|  **RF004** | **Exluir a conta do usuário** |  | [INT3](Introspecção) |  |  |  | [US054](Backlog-de-produto) |  |  |
|  **RF005** | **Inserir local de partida** | [RP005](Versao1-0)<br/>[RP006](Versao1-0)<br/>[RP011](Versao1-1) | [ST1](StoryTelling)<br/> [OBS1](Observacao)<br/>[INT3](Introspecção) | [C010](Solicitar-Viagem) | [L024]((Léxico)-Local-de-Partida) | [UC01](Caso_de_uso_passageiro_solicita_viagem) | [US001](Backlog-de-produto)<br/>[US002](Backlog-de-produto) | [NFR01](NFR-Softgoal) | [I*01](istar) |
|  **RF006** | **Inserir destino** | [RP007](Versao1-0)<br/>[RP011](Versao1-1) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT3](Introspecção) | [C034](Selecionar-Destino-da-Viagem) | [L018]((Léxico)-Destino-Final) | [UC01](Caso_de_uso_passageiro_solicita_viagem) | [US003](Backlog-de-produto) |  | [I*01](istar)<br/>[I*03](istar) |
|  **RF007** | **Salvar locais recentes** |  | [OBS1](Observacao)<br/>[INT3](Introspecção) | [C004](Adicionar-Local-Salvo) |  | [UC06](AdicionarLocalSalvoUC) | [US054](Backlog-de-produto) | [NFR02](NFR-Softgoal) |  |
|  **RF008** | **Exibir valor do trajeto para outros tipos de carro** | [RP009](Versao1-1)<br/>[RP013](Versao1-2)<br/>[RP014](Versao1-2)<br/>[RP016](Versao1-2)<br/>[RP017](Versao1-2)<br/>[RP019](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao) | [C038](Escolher-forma-de-pagamento) |  |  | [US005](Backlog-de-produto) |  |  |
|  **RF009** | **Exibir tempo estimado do trajeto** |  | [OBS1](Observacao)<br/> |  |  |  | [US041](Backlog-de-produto) |  |  |
|  **RF010** | **Selecionar tipo de carro** | [RP013](Versao1-2)<br/>[RP014](Versao1-2)<br/>[RP016](Versao1-2)<br/>[RP017](Versao1-2) | [ST1](StoryTelling)<br/> | [C035](Escolher-o-Tipo-de-Carro) | [L011]((Léxico)-carro) | [UC12](SelecaoCarros) | [US055](Backlog-de-produto) |  |  |
|  **RF011** | **Escolher entre formas de pagamento** | [RP019](Versao1-2) | [QST1.2](Questionário)<br/>[ST1](StoryTelling) | [C038](Escolher-forma-de-pagamento) | [L022]((Léxico)-Forma-de-pagamento-definida) | [UC03](Caso_de_uso_formas_pagamento) | [US049](Backlog-de-produto)<br/>[US050](Backlog-de-produto)<br/>[US051](Backlog-de-produto)<br/>[US052](Backlog-de-produto) |  | [I*09](istar)<br/>[I*10](istar) |
|  **RF012** | **Exibir valor do trajeto** | [RP015](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT3](Introspecção) | [C010](Solicitar-Viagem) | [L039](Léxicos) | [UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC) | [US005](Backlog-de-produto) |  |  |
|  **RF013** | **Notificar motorista da forma de pagamento utilizada** |  | [INT3](Introspecção) | [C026](Motorista-Aceita-Corrida) | [L027]((Léxico)-notificar) |  | [US032](Backlog-de-produto) |  |  |
|  **RF014** | **Notificar motoristas próximos sobre uma nova corrida** | [RP013](Versao1-2)          [RP014](Versao1-2)              [RP015](Versao1-2)           [RP016](Versao1-2)           [RP017](Versao1-2)  | [OBS1](Observacao)<br/> | [C010](Solicitar-Viagem) | [L013]((Léxico)-Chamar-um-Uber) | [UC02](Caso_de_uso_passageiro_agenda_viagem)               | [US030](Backlog-de-produto) |  |  |
|  **RF015** | **Confirmar corrida** | [RP013](Versao1-2)          [RP014](Versao1-2)              [RP015](Versao1-2)           [RP016](Versao1-2)           [RP017](Versao1-2)  | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT3](Introspecção) | [C026](Motorista-Aceita-Corrida) | [L015](Léxicos) |  | [US030](Backlog-de-produto) |  | [I*01](istar) |
|  **RF016** | **Exibir dados do motorista** | [RP013](Versao1-2)          [RP014](Versao1-2)              [RP015](Versao1-2)           [RP016](Versao1-2)           [RP017](Versao1-2)  | [INT3](Introspecção) |  |  |  | [US033](Backlog-de-produto) |  |  |
|  **RF017** | **Cancelar corrida antes do motorista chegar ao local de partida** | [RP022](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT3](Introspecção) | [C001](Cancelar-Viagem-Passageiro)<br/>[C002](Cancelar-Viagem-Motorista) | [L012](cancelar-viagem) | [UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC) | [US031](Backlog-de-produto) | [NFR03](NFR-Softgoal) | [I*03](istar)<br/>[I*04](istar) |
|  **RF018** | **Mostrar opções de embarque em locais de muito movimento** |  | [OBS1](Observacao) |  |  |  |  |  |  |
|  **RF019** | **Cancelar corrida em andamento** |  | [OBS1](Observacao) | [C003](Cancelar-Viagem-Andamento) | [L012](cancelar-viagem)                [L048](Léxicos) | [UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC) | [US031](Backlog-de-produto) | [NFR03](NFR-Softgoal) | [I*03](istar)<br/>[I*04](istar) |
|  **RF020** | **Notificar cancelamento** | [RP022](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT3](Introspecção) | [C001](Cancelar-Viagem-Passageiro)<br/>[C002](Cancelar-Viagem-Motorista)<br/>[C003](Cancelar-Viagem-Andamento) | [L027]((Léxico)-notificar) | [UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC)| [US031](Backlog-de-produto) | [NFR03](NFR-Softgoal) | [I*03](istar)<br/>[I*04](istar) |
|  **RF021** | **Exibir taxa de cancelamento** | [RP022](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT3](Introspecção) | [C001](Cancelar-Viagem-Passageiro)              [C002](Cancelar-Viagem-Motorista)               [C003](Cancelar-Viagem-Andamento) | [L045](Léxicos) |  | [US031](Backlog-de-produto) |  |  |
|  **RF022** | **Reembolsar taxa de cancelamento** | [RP022](Versao1-2) | [ST1](StoryTelling) | [C001](Cancelar-Viagem-Passageiro)<br/>[C002](Cancelar-Viagem-Motorista)<br/>[C003](Cancelar-Viagem-Andamento) | [L012](cancelar-viagem)                            [L041](Léxicos)                       [L045](Léxicos) | [UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC) | [US031](Backlog-de-produto)<br/>[US033](Backlog-de-produto) | [NFR03](NFR-Softgoal) | [I*03](istar)<br/>[I*04](istar) |
|  **RF023** | **Avaliar através de estrelas** | [RP001](Versao1-0)<br/>[RP007](Versao1-0) <br/>[RP010](Versao1-1)<br/>[RP011](Versao1-1)<br/>[RP012](Versao1-1)<br/>[RP013](Versao1-2)<br/>[RP014](Versao1-2)<br/>[RP015](Versao1-2)<br/>[RP016](Versao1-2)<br/>[RP017](Versao1-2)<br/>[RP018](Versao1-2)<br/>[RP020](Versao1-2)<br/>[RP021](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT3](Introspecção)<br/> | [C006](Avaliação-dos-Passageiros)<br/>[C007](Avaliação-dos-Motoristas)<br/>[C026](Motorista-Aceita-Corrida)<br/>[C027](Motorista-Não-Aceita-Corrida)<br/>[C028](passageiro-suv-e-bag-pega-carona)<br/>[C029](passageiro-uber-pegar-carona)<br/>[C030](passageiro-uber-pool-peg-carona) | [L010]((Léxico)-Avaliar) | [UC07](AvalicaoUC) | [US010](Backlog-de-produto)<br/>[US011](Backlog-de-produto) | [NFR04](NFR-Softgoal)<br/>[NFR05](NFR-Softgoal) | [I*01](istar)<br/>[I*07](istar)<br/>[I*08](istar)<br/> |
|  **RF024** | **Salvar localizações específicas** |  | [OBS1](Observacao)<br/>[INT3](Introspecção)<br/> | [C004](Adicionar-Local-Salvo) | [L024]((Léxico)-Local-de-Partida) | [UC06](AdicionarLocalSalvoUC) | [US029](Backlog-de-produto)<br/>[US054](Backlog-de-produto) |  |  |
|  **RF025** | **Recalcular média de avaliações** | [RP006](Versao1-0)<br/>[RP010](Versao1-1)<br/>[RP011](Versao1-1)<br/>[RP012](Versao1-1) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT2](Introspecção)<br/>[INT3](Introspecção)<br/><br/> | [C006](Avaliação-dos-Passageiros)<br/>[C007](Avaliação-dos-Motoristas)<br/>[C026](Motorista-Aceita-Corrida)<br/>[C027](Motorista-Não-Aceita-Corrida)<br/>[C028](passageiro-suv-e-bag-pega-carona)<br/>[C029](passageiro-uber-pegar-carona)<br/>[C030](passageiro-uber-pool-pega-carona) | [L010]((Léxico)-Avaliar) | [UC07](AvalicaoUC) | <br/>[US012](Backlog-de-produto)<br/>[US013](Backlog-de-produto) | [NFR04](NFR-Softgoal)<br/>[NFR05](NFR-Softgoal) | [I*01](istar)<br/>[I*07](istar)<br/>[I*08](istar) |
|  **RF026** | **Adicionar contatos de segurança** |  | [OBS1](Observacao)<br/>[INT3](Introspecção) |  |  |  |  |  |  |
|  **RF027** | **Editar perfil do passageiro** | [RP018](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT2](Introspecção)<br/>[INT3](Introspecção)<br/><br/> | [C033](Editar-Conta-no-Aplicativo-de-Passageiros) | [L016]((Léxico)-Conta) | [UC08](FazerLogin)<br/>[UC14](Aplicativo-Motorista)<br/>[UC15](AbrirConfig) | [US034](Backlog-de-produto)<br/>[US025](Backlog-de-produto) |  |  |
|  **RF028** | **Editar perfil do motorista** | [RP018](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT2](Introspecção)<br/>[INT3](Introspecção)<br/><br/> |  | [L016]((Léxico)-Conta) | [UC08](FazerLogin)<br/>[UC14](Aplicativo-Motorista)<br/>[UC15](AbrirConfig) | [US034](Backlog-de-produto)<br/>[US025](Backlog-de-produto) |  |  |
|  **RF029** | **Visualizar histórico de viagens** | [RP018](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT2](Introspecção)<br/>[INT3](Introspecção)<br/> |  | [L044](Léxicos) |  | [US004](Backlog-de-produto)<br/>[US009](Backlog-de-produto)<br/>[US034](Backlog-de-produto) |  |  |
|  **RF030** | **Inserir plano de carreira** | [RP006](Versao1-0)<br/>[RP010](Versao1-1)<br/> | [ST1](StoryTelling)<br/>[ENT01](Entrevista) | [C025](Planejamento-do-Motorista) |  |  | [US037](Backlog-de-produto) |  |  |
|  **RF031** | **Recalcular plano de carreira a cada corrida** | [RP006](Versao1-0)<br/>[RP010](Versao1-1)<br/> | [ST1](StoryTelling)<br/>[ENT01](Entrevista) | [C025](Planejamento-do-Motorista) |  |  | [US037](Backlog-de-produto) |  |  |
|  **RF032** | **Resgatar cupom de desconto** |  | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT1](Introspecção)<br/>[INT3](Introspecção) | [C018](Adicionar-Código-Promocional) |  |  | [US056](Backlog-de-produto)<br/>[US039](Backlog-de-produto) |  | [I*09](istar)<br/>[I*10](istar) |
|  **RF033** | **Validar cupom de desconto** |  | [ST1](StoryTelling) | [C018](Adicionar-Código-Promocional) | [L014]((Léxico)-Código-promocional-aceito) |  | [US039](Backlog-de-produto) |  | [I*10](istar) |
|  **RF034** | **Validar as informações do motorista** |  | [ST1](StoryTelling)<br/>[OBS1](Observacao) |  |  |  | [US020](Backlog-de-produto) | [NFR05](NFR-Softgoal) |  |
|  **RF035** | **Agendar viagem** | [RP018](Versao1-2) | [ST1](StoryTelling)<br/>[INT3](Introspecção) |  |  | [UC02](Caso_de_uso_passageiro_agenda_viagem) | [US056](Backlog-de-produto)<br/> |  |  |
|  **RF036** | **Exibir localização atual** | [RP013](Versao1-2)<br/>[RP014](Versao1-2)<br/>[RP016](Versao1-2)<br/>[RP017](Versao1-2) | [OBS1](Observacao)<br/>[INT3](Introspecção) |  |  |  | [US002](Backlog-de-produto) |  |  |
|  **RF037** | **Exibir carros da Uber disponíveis nas redondezas** | [RP018](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao) |  |  |  | [US001](Backlog-de-produto) |  |  |
|  **RF038** | **Exibir a flutuação de preços** | [RP019](Versao1-2) | [OBS1](Observacao)<br/> |  |  |  | [US008](Backlog-de-produto) |  |  |
|  **RF039** | **Exibir descrição do tipo de carro selecionado** | [RP018](Versao1-2) | [OBS1](Observacao) | [C035](Escolher-o-Tipo-de-Carro) |  | [UC12](SelecaoCarros) | [US055](Backlog-de-produto) |  |  |
|  **RF040** | **Visualizar a média das avaliações** | [RP020](Versao1-2)<br/>[RP021](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT3](Introspecção) | [C006](Avaliação-dos-Passageiros)<br/>[C007](Avaliação-dos-Motoristas) | [L008](Avaliação-do-Motorista)<br/> [L009](Avaliação-do-Passageiro) |  | [US012](Backlog-de-produto)<br/>[US013](Backlog-de-produto) |  |  |
|  **RF041** | **Exibir tela de mensagens** |  | [OBS1](Observacao) |  |  |  |  | [NFR02](NFR-Softgoal) |  |
|  **RF042** | **Compartilhar código promocional** |  | [OBS1](Observacao) |  |  |  |  |  |  |
|  **RF043** | **Exibir menu lateral** | [RP018](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT3](Introspecção) | [C032](Abrir-Menu-do-Aplicativo-de-Passageiros) | [L025]((Léxico)-Menu) | [UC11](AbrirMenu) | [US016](Backlog-de-produto) |  |  |
|  **RF044** | **Exibir propagandas de outros serviços Uber** | [RP003](Versao1-0) | [OBS1](Observacao)<br/>[INT3](Introspecção) |  |  |  | [US017](Backlog-de-produto) |  |  |
|  **RF045** | **Exibir recibo da viagem** |  | [OBS1](Observacao) |  |  |  | [US057](Backlog-de-produto) |  |  |
|  **RF046** | **Reportar acidente** | [RP010](Versao1-1)            [RP011](Versao1-1) | [OBS1](Observacao) | [C037](Relatar-um-Acidente) |  | [UC16](Diagrama-de-caso-de-uso-Passageiro-envolvido-em-acidente) | [US023](Backlog-de-produto) | [NFR06](NFR-Softgoal) |  |
|  **RF047** | **Revisar valores** | [RP022](Versao1-2) | [OBS1](Observacao) | [C003](Cancelar-Viagem-Andamento) | [L041](Léxicos) |  | [US023](Backlog-de-produto) | [NFR06](NFR-Softgoal) |  |
|  **RF048** | **Reportar item perdido** |  | [OBS1](Observacao) | [C045](Reportar-Item-Perdido) | [L023]((Léxico)-Itens-perdidos) |  | [US023](Backlog-de-produto) | [NFR06](NFR-Softgoal) |  |
|  **RF049** | **Adicionar um novo perfil de usuário** |  | [OBS1](Observacao)<br/>[INT3](Introspecção) | [C005](Criar-Perfil-Familiar) |  |  | [US034](Backlog-de-produto) | [NFR02](NFR-Softgoal) |  |
|  **RF050** | **Exibir promoções da Uber com parceiras** |  | [OBS1](Observacao)<br/>[INT3](Introspecção) |  |  |  | [US014](Backlog-de-produto) |  |  |
|  **RF051** | **Gerenciar contatos de confiança** |  | [OBS1](Observacao)<br/>[INT3](Introspecção) |  |  |  |  |  |  |
|  **RF052** | **Criar perfil familiar** |  | [OBS1](Observacao)<br/>[INT3](Introspecção) | [C005](Criar-Perfil-Familiar) |  |  | [US034](Backlog-de-produto) | [NFR02](NFR-Softgoal) |  |
|  **RF053** | **Gerenciar perfil familiar** |  | [OBS1](Observacao)<br/>[INT3](Introspecção) | [C005](Criar-Perfil-Familiar) |  |  | [US034](Backlog-de-produto) | [NFR02](NFR-Softgoal) |  |
|  **RF054** | **Gerenciar configurações de privacidade** | [RP018](Versao1-2) | [OBS1](Observacao)<br/>[INT3](Introspecção) |  |  |  | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |
|  **RF055** | **Realizar logout** | [RP018](Versao1-2) | [OBS1](Observacao)<br/>[INT3](Introspecção) |  |  | [UC17](Sair-Aplicativo) | [US026](Backlog-de-produto) |  |  |
|  **RF056** | **Reportar bug** |  | [INT2](Introspecção) |  | [L007](Aplicativo-não-Funciona)                [L035](Léxicos) |  |  |  |  |
|  **RF057** | **Remover forma de pagamento** |  | [INT2](Introspecção) |  |  |  |  |  |  |
|  **RF058** | **Exibir dicas e tutoriais do aplicativo** |  | [INT2](Introspecção)<br/>[INT3](Introspecção) |  |  |  | [US014](Backlog-de-produto) | [NFR02](NFR-Softgoal) |  |
|  **RF059** | **Navegar pelo mapa** | [RP018](Versao1-2) | [INT3](Introspecção) |  |  |  | [US001](Backlog-de-produto) |  |  |
|  **RF060** | **Adicionar nova forma de pagamento** | [RP002](Versao1-0)                   [RP009](Versao1-1)                    [RP019](RichPicture) | [OBS1](Observacao)<br/>[INT2](Introspecção) |  |  |  | [US038](Backlog-de-produto) |  | [I*09](istar)                    [I*10](istar) |
|  **RF061** | **Retornar para minha localização atual** |  | [INT3](Introspecção) |  |  |  | [US002](Backlog-de-produto) |  |  |
|  **RF062** | **Solicitar viagem** | [RP007](Versao1-0)                   [RP013](Versao1-2)               [RP014](Versao1-2)            [RP015](Versao1-2)              [RP016](Versao1-2)              [RP017](Versao1-2)              [RP018](Versao1-2) | [ST1](StoryTelling)<br/>[OBS1](Observacao)<br/>[INT3](Introspecção) | [C010](Solicitar-Viagem)               [C026](Motorista-Aceita-Corrida)              [C027](Motorista-Não-Aceita-Corrida) |  | [UC01](Caso_de_uso_passageiro_solicita_viagem)<br/>[UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC) | [US030](Backlog-de-produto) |  | [I*01](istar)                   [I*06](istar) |
|  **RF063** | **Ver os dados do motorista e do carro solicitado pelo aplicativo** | [RP013](Versao1-2)          [RP014](Versao1-2)              [RP015](Versao1-2)           [RP016](Versao1-2)           [RP017](Versao1-2)  | [OBS1](Observacao) | [C010](Solicitar-Viagem)               [C026](Motorista-Aceita-Corrida)              [C027](Motorista-Não-Aceita-Corrida) |  |  | [US033](Backlog-de-produto) |  |  |
|  **RF064** | **Falar com o motorista pelo aplicativo** | [RP011](Versao1-1) | [INT3](Introspecção) | [C043](Realizar-Viagem) |  |  |  |  |  |
|  **RF065** | **Ver a localização do carro do motorista em tempo real** |  | [INT3](Introspecção) | [C043](Realizar-Viagem) |  |  | [US030](Backlog-de-produto) |  |  |
|  **RF066** | **Dar feedback** | [RP020](Versao1-2) | [INT3](Introspecção) | [C042](Dar-Feedback) |  |  | [US010](Backlog-de-produto) |  |  |
|  **RF067** | **Fazer um elogio** | [RP020](Versao1-2) | [INT3](Introspecção) | [C041](Fazer-Elogio) |  |  | [US010](Backlog-de-produto) |  |  |
|  **RF068** | **Dar gorjeta** | [RP020](Versao1-2) | [INT3](Introspecção) | [C008](Gorjeta-do-Motorista-em-Dinheiro)                     [C009](Gorjeta-do-Motorista-pelo-Aplicativo) |  |  | [US010](Backlog-de-produto) |  |  |
|  **RF069** | **Verificar trajeto** |  | [ST1](StoryTelling) | [C043](Realizar-Viagem) |  |  | [US001](Backlog-de-produto) |  |  |
|  **RF070** | **Visualizar foto de perfil** | [RP018](Versao1-2) | [INT3](Introspecção) |  |  |  | [US018](Backlog-de-produto) |  |  |
|  **RF071** | **Visualizar informações legais do aplicativo** |  | [INT3](Introspecção) |  |  |  |  |  |  |
|  **RF072** | **Visualizar detalhes da viagem** | [RP018](Versao1-2) | [OBS1](Observacao)<br/>[INT3](Introspecção) | [C044](Visualizar-Historico-de-Viagens) |  |  | [US057](Backlog-de-produto) |  |  |
|  **RF073** | **Visualizar viagens agendadas** | [RP018](Versao1-2) | [INT3](Introspecção) |  |  | [UC02](Caso_de_uso_passageiro_agenda_viagem) | [US056](Backlog-de-produto) |  |  |
|  **RF074** | **Sincronizar o calendário do celular com o aplicativo** |  | [INT3](Introspecção) |  |  |  | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |
|  **RF075** | **Alterar preferências das notificações** |  | [INT3](Introspecção) |  |  |  | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |
|  **RF076** | **Compartilhar localização com a Uber** |  | [INT3](Introspecção) |  |  |  | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |
|  **RF077** | **Compartilhar localização em tempo real com o motorista** |  | [INT3](Introspecção) |  |  |  | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |
|  **RF078** | **Permitir sincronização dos contatos do telefone com o aplicativo** |  | [INT3](Introspecção) |  |  |  | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |


|  **ID** | **Requisitos** | **Casos de Uso** | **Backlog de Produto** | **NFR Softgoal** | **IStar** |
|  :------: | :------: | :------: | :------: | :------: | :------: | 
|  **RF001** | **Realizar cadastro** | [UC13](Caso_de_uso_login) | [US046](Backlog-de-produto)<br/> | [NFR02](NFR-Softgoal)<br/>[NFR05](NFR-Softgoal) |  |
|  **RF002** | **Efetuar login** |[UC08](FazerLogin)<br/>[UC09](FazerLoginNumeroCelular)<br/>[UC10](FazerLogin-Motorista)<br/>[UC13](Caso_de_uso_login) | [US047](Backlog-de-produto) | [NFR05](NFR-Softgoal) |  |
|  **RF003** | **Editar o perfil de usuário** | [UC08](FazerLogin)<br/>[UC14](Aplicativo-Motorista)<br/>[UC15](AbrirConfig) | [US025](Backlog-de-produto) |  |  |
|  **RF004** | **Exluir a conta do usuário** |  | [US054](Backlog-de-produto) |  |  |
|  **RF005** | **Inserir local de partida** | [UC01](Caso_de_uso_passageiro_solicita_viagem) | [US001](Backlog-de-produto)<br/>[US002](Backlog-de-produto) | [NFR01](NFR-Softgoal) | [I*01](istar) |
|  **RF006** | **Inserir destino** | [UC01](Caso_de_uso_passageiro_solicita_viagem) | [US003](Backlog-de-produto) |  | [I*01](istar)<br/>[I*03](istar) |
|  **RF007** | **Salvar locais recentes** | [UC06](AdicionarLocalSalvoUC) | [US054](Backlog-de-produto) | [NFR02](NFR-Softgoal) |  |
|  **RF008** | **Exibir valor do trajeto para outros tipos de carro** |  | [US005](Backlog-de-produto) |  |  |
|  **RF009** | **Exibir tempo estimado do trajeto** |  | [US041](Backlog-de-produto) |  |  |
|  **RF010** | **Selecionar tipo de carro** | [UC12](SelecaoCarros) | [US055](Backlog-de-produto) |  |  |
|  **RF011** | **Escolher entre formas de pagamento** | [UC03](Caso_de_uso_formas_pagamento) | [US049](Backlog-de-produto)<br/>[US050](Backlog-de-produto)<br/>[US051](Backlog-de-produto)<br/>[US052](Backlog-de-produto) |  | [I*09](istar)<br/>[I*10](istar) |
|  **RF012** | **Exibir valor do trajeto** | [UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC) | [US005](Backlog-de-produto) |  |  |
|  **RF013** | **Notificar motorista da forma de pagamento utilizada** |  | [US032](Backlog-de-produto) |  |  |
|  **RF014** | **Notificar motoristas próximos sobre uma nova corrida** | [UC02](Caso_de_uso_passageiro_agenda_viagem)| [US030](Backlog-de-produto) |  |  |
|  **RF015** | **Confirmar corrida** |  | [US030](Backlog-de-produto) |  | [I*01](istar) |
|  **RF016** | **Exibir dados do motorista** |  | [US033](Backlog-de-produto) |  |  |
|  **RF017** | **Cancelar corrida antes do motorista chegar ao local de partida** | [UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC) | [US031](Backlog-de-produto) | [NFR03](NFR-Softgoal) | [I*03](istar)<br/>[I*04](istar) |
|  **RF018** | **Mostrar opções de embarque em locais de muito movimento** |  |  |  |  |
|  **RF019** | **Cancelar corrida em andamento** | [UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC) | [US031](Backlog-de-produto) | [NFR03](NFR-Softgoal) | [I*03](istar)<br/>[I*04](istar) |
|  **RF020** | **Notificar cancelamento** | [UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC)| [US031](Backlog-de-produto) | [NFR03](NFR-Softgoal) | [I*03](istar)<br/>[I*04](istar) |
|  **RF021** | **Exibir taxa de cancelamento** |  | [US031](Backlog-de-produto) |  |  |
|  **RF022** | **Reembolsar taxa de cancelamento** |[UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC) | [US031](Backlog-de-produto)<br/>[US033](Backlog-de-produto) | [NFR03](NFR-Softgoal) | [I*03](istar)<br/>[I*04](istar) |
|  **RF023** | **Avaliar através de estrelas** | [UC07](AvalicaoUC) | [US010](Backlog-de-produto)<br/>[US011](Backlog-de-produto) | [NFR04](NFR-Softgoal)<br/>[NFR05](NFR-Softgoal) | [I*01](istar)<br/>[I*07](istar)<br/>[I*08](istar)<br/> |
|  **RF024** | **Salvar localizações específicas** |[UC06](AdicionarLocalSalvoUC) | [US029](Backlog-de-produto)<br/>[US054](Backlog-de-produto) |  |  |
|  **RF025** | **Recalcular média de avaliações** | [UC07](AvalicaoUC) | <br/>[US012](Backlog-de-produto)<br/>[US013](Backlog-de-produto) | [NFR04](NFR-Softgoal)<br/>[NFR05](NFR-Softgoal) | [I*01](istar)<br/>[I*07](istar)<br/>[I*08](istar) |
|  **RF026** | **Adicionar contatos de segurança** |  |  |  |  |
|  **RF027** | **Editar perfil do passageiro** |[UC08](FazerLogin)<br/>[UC14](Aplicativo-Motorista)<br/>[UC15](AbrirConfig) | [US034](Backlog-de-produto)<br/>[US025](Backlog-de-produto) |  |  |
|  **RF028** | **Editar perfil do motorista** | [UC08](FazerLogin)<br/>[UC14](Aplicativo-Motorista)<br/>[UC15](AbrirConfig) | [US034](Backlog-de-produto)<br/>[US025](Backlog-de-produto) |  |  |
|  **RF029** | **Visualizar histórico de viagens** | | [US004](Backlog-de-produto)<br/>[US009](Backlog-de-produto)<br/>[US034](Backlog-de-produto) |  |  |
|  **RF030** | **Inserir plano de carreira** |  | [US037](Backlog-de-produto) |  |  |
|  **RF031** | **Recalcular plano de carreira a cada corrida** |  | [US037](Backlog-de-produto) |  |  |
|  **RF032** | **Resgatar cupom de desconto** |  | [US056](Backlog-de-produto)<br/>[US039](Backlog-de-produto) |  | [I*09](istar)<br/>[I*10](istar) |
|  **RF033** | **Validar cupom de desconto** |  | [US039](Backlog-de-produto) |  | [I*10](istar) |
|  **RF034** | **Validar as informações do motorista** | | [US020](Backlog-de-produto) | [NFR05](NFR-Softgoal) |  |
|  **RF035** | **Agendar viagem** | [UC02](Caso_de_uso_passageiro_agenda_viagem) | [US056](Backlog-de-produto)<br/> |  |  |
|  **RF036** | **Exibir localização atual** | | [US002](Backlog-de-produto) |  |  |
|  **RF037** | **Exibir carros da Uber disponíveis nas redondezas** |  | [US001](Backlog-de-produto) |  |  |
|  **RF038** | **Exibir a flutuação de preços** | | [US008](Backlog-de-produto) |  |  |
|  **RF039** | **Exibir descrição do tipo de carro selecionado** | [UC12](SelecaoCarros) | [US055](Backlog-de-produto) |  |  |
|  **RF040** | **Visualizar a média das avaliações** |  | [US012](Backlog-de-produto)<br/>[US013](Backlog-de-produto) |  |  |
|  **RF041** | **Exibir tela de mensagens** |  |  | [NFR02](NFR-Softgoal) |  |
|  **RF042** | **Compartilhar código promocional** |  |  |  |  |
|  **RF043** | **Exibir menu lateral** | [UC11](AbrirMenu) | [US016](Backlog-de-produto) |  |  |
|  **RF044** | **Exibir propagandas de outros serviços Uber** |  | [US017](Backlog-de-produto) |  |  |
|  **RF045** | **Exibir recibo da viagem** |  | [US057](Backlog-de-produto) |  |  |
|  **RF046** | **Reportar acidente** |  [UC16](Diagrama-de-caso-de-uso-Passageiro-envolvido-em-acidente) | [US023](Backlog-de-produto) | [NFR06](NFR-Softgoal) |  |
|  **RF047** | **Revisar valores** | | [US023](Backlog-de-produto) | [NFR06](NFR-Softgoal) |  |
|  **RF048** | **Reportar item perdido** |  | [US023](Backlog-de-produto) | [NFR06](NFR-Softgoal) |  |
|  **RF049** | **Adicionar um novo perfil de usuário** |  | [US034](Backlog-de-produto) | [NFR02](NFR-Softgoal) |  |
|  **RF050** | **Exibir promoções da Uber com parceiras** | | [US014](Backlog-de-produto) |  |  |
|  **RF051** | **Gerenciar contatos de confiança** |  |  |  |  |
|  **RF052** | **Criar perfil familiar** |  | [US034](Backlog-de-produto) | [NFR02](NFR-Softgoal) |  |
|  **RF053** | **Gerenciar perfil familiar** |  | [US034](Backlog-de-produto) | [NFR02](NFR-Softgoal) |  |
|  **RF054** | **Gerenciar configurações de privacidade** |  | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |
|  **RF055** | **Realizar logout** |[UC17](Sair-Aplicativo) | [US026](Backlog-de-produto) |  |  |
|  **RF056** | **Reportar bug** |  |  |  |  |
|  **RF057** | **Remover forma de pagamento** |  |  |  |  |
|  **RF058** | **Exibir dicas e tutoriais do aplicativo** | | [US014](Backlog-de-produto) | [NFR02](NFR-Softgoal) |  |
|  **RF059** | **Navegar pelo mapa** | | [US001](Backlog-de-produto) |  |  |
|  **RF060** | **Adicionar nova forma de pagamento** |  | [US038](Backlog-de-produto) |  | [I*09](istar)                    [I*10](istar) |
|  **RF061** | **Retornar para minha localização atual** |  | [US002](Backlog-de-produto) |  |  |
|  **RF062** | **Solicitar viagem** | [UC01](Caso_de_uso_passageiro_solicita_viagem)<br/>[UC04](CancelamentoPassageiroUC) <br/>[UC05](CancelamentoMotoristaUC) | [US030](Backlog-de-produto) |  | [I*01](istar)                   [I*06](istar) |
|  **RF063** | **Ver os dados do motorista e do carro solicitado pelo aplicativo** |  | [US033](Backlog-de-produto) |  |  |
|  **RF064** | **Falar com o motorista pelo aplicativo** |  |  |  |  |
|  **RF065** | **Ver a localização do carro do motorista em tempo real** |  | [US030](Backlog-de-produto) |  |  |
|  **RF066** | **Dar feedback** | | [US010](Backlog-de-produto) |  |  |
|  **RF067** | **Fazer um elogio** | | [US010](Backlog-de-produto) |  |  |
|  **RF068** | **Dar gorjeta** |  | [US010](Backlog-de-produto) |  |  |
|  **RF069** | **Verificar trajeto** |  | [US001](Backlog-de-produto) |  |  |
|  **RF070** | **Visualizar foto de perfil** |  | [US018](Backlog-de-produto) |  |  |
|  **RF071** | **Visualizar informações legais do aplicativo** |  |  |  |  |
|  **RF072** | **Visualizar detalhes da viagem** | | [US057](Backlog-de-produto) |  |  |
|  **RF073** | **Visualizar viagens agendadas** | [UC02](Caso_de_uso_passageiro_agenda_viagem) | [US056](Backlog-de-produto) |  |  |
|  **RF074** | **Sincronizar o calendário do celular com o aplicativo** | | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |
|  **RF075** | **Alterar preferências das notificações** |  | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |
|  **RF076** | **Compartilhar localização com a Uber** |  | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |
|  **RF077** | **Compartilhar localização em tempo real com o motorista** | | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |
|  **RF078** | **Permitir sincronização dos contatos do telefone com o aplicativo** |  | [US024](Backlog-de-produto) | [NFR09](NFR-Softgoal) |  |