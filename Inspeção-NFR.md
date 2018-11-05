# Verificação - Inspeção NFR

|Data| Versão| Descrição| Autor |
|--- | ---   | ---      | ---   |
| 04/11/2018 | 1.0 | Adicionando perguntas | Renan Schadt e Rômulo Souza |
| 04/11/2018 | 1.1 | Adicionando tabelas com respostas | Renan Schadt e Rômulo Souza |
| 04/11/2018 | 1.2 | Adicionando tópico de metodologia | Renan Schadt e Rômulo Souza |
| 04/11/2018 | 1.3 | Adicionando análise final | Renan Schadt e Rômulo Souza |


## 1. Introdução
Este documento tem a finalidade de fazer a verificação dos NFRs feitos pelo grupo, utilizando a técnica de inspeção, que é uma das técnicas utilizadas na verificação de requisitos.


## 2. Objetivos
Os objetivos pretendidos com esta inspeção é verificar a qualidade dos artefatos produzidos pelo grupo e priorizar quais artefatos refatorar com base nos resultados obtidos.

## 3. Metodologia
<p>O modelo de verificação escolhido foi o de inspeção, é um modelo eficaz que verifica se os artefatos estão de acordo com a notação esperada. Para a aplicação do modelo foi seguido o processo de Fagan.</p>
<p>Foram elaboradas 7 perguntas baseadas no material disponibilizado pelos professores, as respostas das perguntas devem ser "sim" ou "não", onde "sim" resulta em um impacto positivo e o "não" resulta em um impacto negativo. Foi dado um "contexto" a cada uma das perguntas, como uma forma de justificá-la.</p>
<p>Os membros Renan Schadt e Rômulo Souza responderam as 7 perguntas para os 9 NFRs feitos pelo grupo, após cada um responder as perguntas individualmente, os dois compararam suas respostas, geraram uma única tabela e uma análise escrita com o que há de errado em cada um dos NFRs.</p>
<p>Com base na tabela e no número de critérios não cumpridos, os NFRs foram divididos em qualidades alta, média e baixa. Onde os NFRs de qualidade baixa são os que precisam de refatoração urgente.</p>

## 4. Perguntas

**1** - O foco do modelo é demonstrar como um NFR Softgoal é cumprido?

**2** - Os Operationalizing Softgoal constituem funcionalidades escritas com o uso de verbos?

**3** - Os NFR Softgoal constituem critérios de qualidade / Requisitos Não Funcionais?

**4** - O NFR contém mais que três níveis de contribuições?

**5** - As labels de cumprimento dos NFR Softgoal e Operationalizing Softgoal foram feitas?

**6** - O modelo contém Claim Softgoal?

**7** - Há separação no uso de contribuições OR e AND e contruibuições make, help, hurt e break?

### 4.1 Contexto Perguntas

**1** - "O NFR Framework trata-se de um framework conceitual para condução da Engenharia de Requisitos orientada aos requisitos não funcionais, com uma extensão que apoia suposições para avaliação de satisfação das metas-flexíveis." (Requisitos Aula 19 - NFR Framework - Milene Serrano e Maurício Serrano)

**2** - "Operationalizing Softgoal – forma concreta de viabilizar ou não as características abstratas. Aqui, no fundo, são funcionalidades!" (Requisitos Aula 19 - NFR Framework - Milene Serrano e Maurício Serrano)

**3** - "NFR Softgoal – Característica abstrata, a qual se deseja considerar na análise, visando saber se a mesma será cumprida ou não cumprida, ou seja, escolhida ou não escolhida para ser implementada. Aqui, no fundo, são requisitos não funcionais, vistos como critérios/atributos de qualidade." (Requisitos Aula 19 - NFR Framework - Milene Serrano e Maurício Serrano)

**4** - Critério arbitrário definido pelo grupo para garantir que o modelo tenha um alto nível de detalhamento e mostre como os Softgoals são cumpridos.

**5** - "As labels de cumprimento são Satisficed (Softgoal pode ser cumprido segundo a análise, portanto, escolhido para ser implementado), Weakly Satisficed (Existem indicadores positivos para o cumprimento do softgoal), Undecided (Realização do softgoal nem pode ser confirmada nem negada), Weakly Denied (Existem indicadores contras para o pleno cumprimento do softgoal), Denied (Softgoal não pode ser cumprido segundo a análise, portanto, não escolhido para ser implementado) e Conflict (Existem  conflitos de interesse para o cumprimento do softgoal, alguns indicadores positivos outros negativos)." (Requisitos Aula 19 - NFR Framework - Milene Serrano e Maurício Serrano)

**6** - "Claim Softgoal (Argumentation) – Anotação que pode ser acrescentada ao modelo, argumentando algo sobre um ponto específico da modelagem. Escrita em linguagem natural." (Requisitos Aula 19 - NFR Framework - Milene Serrano e Maurício Serrano)

**7** - <p>Contribuição AND: “Pai” é satisfeito se_somente_se todos os “filhos” forem  satisfeitos sob a perspectiva dos envolvidos.</p>
<p>Contribuição OR: “Pai” é satisfeito se_somente_se um dos “filhos” é satisfeito sob a perspectiva dos envolvidos.</p>
<p>Contribuição make: FILHO com contribuição tão positiva a ponto de satisfazero PAI sob a perspectiva dos envolvidos.</p> 
<p>Contribuição help: FILHO com contribuição positiva parcial, que sozinho  não chega a satisfazer o PAI sob a perspectiva dos envolvidos.</p>
(Requisitos Aula 19 - NFR Framework - Milene Serrano e Maurício Serrano)

## 5. Tabela de Avaliação

| NFRs | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| ---- | - | - | - | - | - | - | - |
| Pagamento Seguro | &#10003; |  |  | &#10003; |  |  | &#10003; |
| Usabilidade | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; |  | &#10003; |
| Cancelamento de Viagem |  |  | &#10003; |  |  |  | &#10003; |
| Passageiro |  |  | &#10003; |  | &#10003; |  |  |
| Motorista |  |  |  |  | &#10003; |  |  |
| Suporte | &#10003; | &#10003; |  |  |  |  | &#10003; |
| Facilidade de Uso | &#10003; |  | &#10003; | &#10003; |  | &#10003; |  |
| Manutenção | &#10003; | &#10003; |  |  | &#10003; |  |  |
| Privacidade | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; |  | &#10003; |

## 6. Qualidade do Modelo

### 6.1 Critérios de qualidade: 

* Reprovação em no máximo um critério - **Qualidade Alta**
* Reprovação em 2 ou 3 critérios - **Qualidade Média**
* Reprovação em mais de 3 critérios - **Qualidade Baixa**

## 7. Análise dos Modelos

### 7.1 Qualidade Baixa

* **Pagamento:**
   * O modelo confunde funcionalidades com critérios de qualidade
   * Não faz uso de Claim Softgoal
   * As labels de cumprimento abrangem apenas funcionalidades

* **Cancelamento de Viagem:**
   * Modelo confuso
   * Não faz uso do Claim Softgoal
   * As labels de cumprimento abrangem apenas funcionalidades
   * Possui poucos níveis de detalhamento

* **Passageiro:**
   * Não possui contruibuições OR e AND
   * Modelo não é objetivo, seu foco não está claro
   * Não faz uso do Claim Softgoal
   * Funcionalidades não são descritas com verbo

* **Motorista:**
   * Modelo não é objetivo, seu foco não está claro
   * Não faz uso do Claim Softgoal
   * Modelo confunde contribuições AND e OR com contribuições make, help, hurt e break
   * Uso incorreto de critérios de qualidade
   * Funcionalidades não são descritas com verbo

* **Suporte:**
   * Uso incorreto de critérios de qualidade
   * Possui poucos níveis de detalhamento
   * Não faz uso do Claim Softgoal
   * Modelo não contém labels de cumprimento

* **Manutenção:**
   * Modelo confunde contribuições AND e OR com contribuições make, help, hurt e break
   * Possui poucos níveis de detalhamento
   * Não faz uso do Claim Softgoal
   * Uso incorreto de critérios de qualidade

### 7.2 Qualidade Média

* **Facilidade de Uso:**

   * As labels de cumprimento abrangem apenas funcionalidades
   * Não são descritos os impactos para todas as contribuições

### 7.3 Qualidade Alta

* **Usabilidade:**
   * Não faz uso de Claim Softgoal

* **Privacidade:**
   * Não faz uso de Claim Softgoal

## 8. Conclusões
<p>Os resultados obtidos com a inspeção foram de que 6 modelos tem qualidade baixa, 1 tem qualidade média e 2 tem qualidade alta.</p> 
<p>O maior defeito geral nos modelos foi a falta de Claim Softgoal. Os modelos com qualidade baixa estão em completo desacordo com a notação ou estão demasiadamente simplificados. A refatoração destes começará em breve.</p>
<p>A inspeção se mostrou extremamente útil apontando as inconsistências dos modelos feitos pelo grupo, ajudando a encontrar defeitos não tão visíveis e a priorizar quais modelos devem ser refatorados.</p>