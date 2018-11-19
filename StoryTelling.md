# StoryTelling
 1. [Introdução](#Introdução)
 2. [Objetivo](#Objetivo)
 3. [Metodologia](#Metodologia)
 4. [Conclusão](#Conclusão)
 5. [Referências](#Referências)
 6. [ST1](#ST1)
# Instrodução
Em requisitos são vistos muitos métodos de elicitação como questionário, protocolo e etc. Porém, há um desses métodos que é utilizado por ser simples e rápido de fazer, e se bem feito, esse método acaba retirando muitos requisitos relacionados a experiências de usuários que já utilizaram o app em questão. Então, utilizamos nessa parte do modulo o Story Telling para ,de uma forma parecida com a introspecção, retirar requisitos relacionados a experiência de usuário do uber.

# Objetivo
O objetivo desse método e escrever um história mais próxima possível da experiência que o convidado passou em sua primeira viagem de uber. Para assim conseguir retirar requisitos dessas histórias.

# Metodologia
Para o story telling foi convidado uma pessoa, que preferiu não se indentificar, para sentar em uma sala onde ele iria contar como foi sua experiência para um dos membros do grupo, que escreveria a história tentando tirar o máximo de informação do convidada de uma maneira parecida com a elicitação de protocolo. Para que mudessemos assim conseguir retirar o máximo de requisitos da sua história com foco em identificar o que foi essencial para ele completar sua primeira corrida de uber.

# Conclusão
Apesar de ser um método bem subestimado o storytelling mostra que se bem feito se pode tirar informações de conteúdo sensível ao problema de forma e enriquecer ainda mais os requisitos já retirados de outros métodos. Além disso, também se mostrou muito parecido com a instrospecção por ambas trabalharem com experiências de usuário que utiliza ou já utilizou o app.

# Referências
Alves. Vinicius Cunha, Storytelling – O que é e como criar uma boa história para a sua empresa, Disponível em: < 
 [https://migreseunegocio.com.br/storytelling/](https://migreseunegocio.com.br/storytelling/) >   
Burzon. Rafael, Storytelling – Estórias aplicadas no Scrum, Disponível em: < [http://blog.kudoos.com.br/scrum/storytelling-estorias-aplicadas-no-scrum/](http://blog.kudoos.com.br/scrum/storytelling-estorias-aplicadas-no-scrum/ ) >   
Gonçalves. João Carlos de Almeida Rodrigues, Story Mining: Elicitação de Processos de Negócio a partir de Group
Storytelling e Técnicas de Mineração de Texto, Disponível em: <
[http://www2.uniriotec.br/ppgi/banco-de-dissertacoes-ppgi-unirio/ano-2010/story-mining-elicitacao-de-processos-de-negocio-a-partir-de-group-storytelling-e-tecnicas-de-mineracao-de-texto-1/view ](http://www2.uniriotec.br/ppgi/banco-de-dissertacoes-ppgi-unirio/ano-2010/story-mining-elicitacao-de-processos-de-negocio-a-partir-de-group-storytelling-e-tecnicas-de-mineracao-de-texto-1/view) >    

# ST1   
|**ID**	| **Requisito**	| **Prioridade**| **Rastro** |
|--- |--- |--- |--- |   
|RF001|Empacotar a aplicação e disponibilizar em repositórios confiáveis como AppleStore e PlayStore.|Must|Story Telling
|RF002|O usuário tem que fazer um cadastro para entrar no App.|Must|Story Telling
|RF003|A aplicação tem que permitir o usuário entrar nela apenas se efetuar o login.|Must|Story Telling
|RF004|A aplicação tem que permitir o usuário entrar nela apenas se efetuar o cadastro.|Must|Story Telling
|RF005|A aplicação tem que guardar as informações do cadastro e login do usuário.|Must|Story Telling
|RF006|A aplicação tem que efetuar o cadastro pelo facebook.|Could|Story Telling
|RF007|A aplicação tem que efetuar o cadastro pelo google+.|Could|Story Telling
|RF008|A aplicação tem que efetuar o login pelo facebook.|Could|Story Telling
|RF009|A aplicação tem que efetuar o login pelo google+.|Could|Story Telling
|RF010|A	aplicação tem que solicitar que o usuário permita ela pegar as informações pessoais do facebook.|Should|Story Telling
|RF011|A aplicação tem que solicitar que o usuário permita ela pegar as informações pessoais do google+.|Should|Story Telling
|RF012|A aplicação tem que validar as informações do facebook.|Must|Story Telling
|RF013|A aplicação tem que validar as informações do google+|Must|Story Telling
|RF014|O usuário tem que conseguir verificar o trajeto para o destino desejado.|Must|Story Telling
|RF015|A aplicação tem que solicitar ao usuário que ele digite o trajeto do destino.|Must|Story Telling
|RF016|A aplicação tem que solicitar ao usuário um ponto de partida da corrida.|Must|Story Telling
|RF017|A aplicação tem que validar se o endereço do usuário existe|Must|Story Telling
|RF018|A aplicação tem que avaliar endereços com o nome ou posição próximos ao que ele digitou e mostrar ao usuário.|Should|Story Telling
|RF019|O usuário tem que receber dicas de lugares para que ele possa ir caso tenha digitado metade do endereço ou o endereço errado.|Won't|Story Telling
|RF020|A aplicação tem que solicitar ao usuário que ele possa pedir a viagem ou não.|Must|Story Telling
|RF021|O usuário tem que ser capaz antes de confirmar a viagem ver o preço por tipo de carro.|Must|Story Telling
|RF022|A aplicação tem que calcular a trajetória do usuário para cada tipo de carro disponível. E mostrar o preço ao usuário.|Must|Story Telling
|RF023|A aplicação tem que calcular a trajetória do usuário para cada tipo de carro disponível. E mostrar o tempo ao usuário.|Must|Story Telling
|RF024|O usuário tem que ser capaz de solicitar o carro desejado apertando na opção que lhe agradar.|Must|Story Telling
|RF025|A aplicação tem que solicitar a forma de pagamento antes da confirmação da viagem.|Must|Story Telling
|RF026|A aplicação tem que mostra as formas de pagamento para o usuário.|Must|Story Telling
|RF027|O usuário tem que escolher a forma de pagamento que mais lhe agrada.|Must|Story Telling
|RF028|A aplicação tem que solicitar dados do cartão caso a opção seja de cartão de crédito ou débito.|Must|Story Telling
|RF029|A aplicação tem que solicitar as informações necessárias da conta PayPal caso seja escolhida.|Must|Story Telling
|RF030|A aplicação tem que redirecionar para a página de aguardo de carros para caso o usuário escolha a opção dinheiro.|Must|Story Telling
|RF031|Caso a opção seja dinheiro o motorista será notificado e terá que ficar com conta dele a questão do troco.|Must|Story Telling
|RF032|A aplicação tem que validar os dados de cartão de crédito .|Must|Story Telling
|RF033|A aplicação tem que validar os dados da conta PayPal .|Must|Story Telling
|RF034|A aplicação tem que notificar o motorista caso a opção seja dinheiro.|Must|Story Telling
|RF035|A aplicação tem que notificar o motorista caso a opção seja cartão ou conta PayPal.|Must|Story Telling
|RF036|A aplicação tem que solicitar o motorista para a corrida especificada.|Must|Story Telling
|RF037|A aplicação tem que notificar os motoristas próximos da corrida solicitada.|Must|Story Telling
|RF038|A aplicação tem que solicitar para os motoristas que confirmem a corrida ou não.|Must|Story Telling
|RF039|A aplicação tem que pegar as informações do motorista que está aceitou a corrida e mostrar ao usuário.|Should|Story Telling
|RF040|O usuário tem que se capaz de solicitar o cancelamento da corrida.|Must|Story Telling
|RF041|O motorista tem que se capaz de solicitar o cancelamento da corrida.|Must|Story Telling
|RF042|A aplicação tem que processar o cancelamento e passar ao usuário ou ao motorista.|Must|Story Telling
|RF043|A aplicação tem que validar se o motivo do cancelamento é valido ou não para devolver ou não o dinheiro|Should|Story Telling
|RF044|A aplicação ao final do trajeto traçado tem que perguntar a avaliação de 0 a 5 estrelas ao usuário sobre a viagem.|Must|Story Telling
|RF045|A aplicação ao final do trajeto traçado tem que perguntar a avaliação de 0 a 5 estrelas ao motorista sobre o passageiro.|Must|Story Telling
|RF046|O usuário tem que ser capaz de avaliar o motorista.|Must|Story Telling
|RF047|O motorista tem que ser capaz de avaliar o usuário.|Must|Story Telling
|RF048|A aplicação tem que fazer a média das avaliações gerais e salvar no perfil do usuário.|Must|Story Telling
|RF049|A aplicação tem que fazer a média das avaliações gerais e salvar no perfil do motorista.|Must|Story Telling
|RF050|O usuário tem que solicitar mudanças no perfil dele.|Should|Story Telling
|RF051|O motorista tem que ser capaz de mudar suas configurações de perfil.|Should|Story Telling
|RF052|O motorista e o usuário tem que conseguir fazer as solicitações de mudanças de configurações gerais do app.|Must|Story Telling
|RF053|O usuário e o motorista tem que solicitar histórico de viagens.|Must|Story Telling
|RF054|A aplicação tem que conseguir guardar o histórico de viagens.|Must|Story Telling
|RF056|O motorista tem ser capaz de colocar seu plano de carreira dentro do app.|Should|Story Telling
|RF057|A aplicação tem que ser capaz de calcular o plano de carreira do motorista a cada corrida.|Should|Story Telling
|RF058|O usuário tem que se capaz de adicionar mais formas de pagamento.|Must|Story Telling
|RF059|A aplicação tem que solicitar ao usuário caso queira para se tornar um motorista uber.|Must|Story Telling
|RF060|A aplicação tem que dar ao usuário a opção de resgatar cupom de desconto para outras corridas .|Should|Story Telling
|RF061|A aplicação tem que ser capaz de ver se o cupom está válido e se pode utilizá-lo para corridas.|Must|Story Telling
|RF062|A aplicação tem que fazer a solicitação dos dados do motorista para cadastro na uber.|Must|Story Telling
|RF063|A aplicação tem que validar as informações do motorista para ver se ele tá apto ou não a participar da empresa.|Must|Story Telling
|RF064|O futuro motorista ou não tem que saber o feedback da sua requisição para motorista.|Should|Story Telling
|RF186|O usuário tem que ser capaz de dar justificativa para que o dinheiro da corrida seja devolvido.|Must|Story Telling
|RF187|A aplicação tem que solicitar ao usuário que ele dê uma justificativa para o cancelamento|Could|Story Telling

Disponível em : [ST1](https://github.com/victorhdcoelho/Requisitos-uber-2018.2/blob/master/docs/StoryTelling/storytelling_1.odt)

