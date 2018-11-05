|Data| Versão| Descrição| Autor |
|--- | ---   | ---      | ---   |
| 05/11/2018 | 1.0 | Adicionando perguntas | Renan Schadt e Rômulo Souza |
| 05/11/2018 | 1.1 | Adicionando tabelas com respostas | Renan Schadt e Rômulo Souza |
| 05/11/2018 | 1.2 | Adicionando tópico de metodologia | Renan Schadt e Rômulo Souza |
| 05/11/2018 | 1.3 | Adicionando análise final | Renan Schadt e Rômulo Souza |

# Verificação - Inspeção i*

## 1. Introdução
Este documento tem a finalidade de fazer a verificação dos i* feitos pelo grupo, utilizando a técnica de inspeção, que é uma das técnicas utilizadas na verificação de requisitos.

## 2. Objetivos
Os objetivos pretendidos com esta inspeção é verificar a qualidade dos artefatos produzidos pelo grupo e priorizar quais artefatos refatorar com base nos resultados obtidos.

## 3. Metodologia
<p>O modelo de verificação escolhido foi o de inspeção, é um modelo eficaz que verifica se os artefatos estão de acordo com a notação esperada. Para a aplicação do modelo foi seguido o processo de Fagan.</p>
<p>Foram elaboradas 9 perguntas baseadas no material disponibilizado pelos professores, as respostas das perguntas devem ser "sim" ou "não", onde "sim" resulta em um impacto positivo e o "não" resulta em um impacto negativo.</p>
<p>Os membros Renan Schadt e Rômulo Souza responderam as 9 perguntas para os 10 i* feitos pelo grupo, após cada um responder as perguntas individualmente, os dois compararam suas respostas, geraram uma única tabela e uma análise escrita com o que há de errado em cada um dos i*.</p>
<p>Com base na tabela e no número de critérios não cumpridos, os i* foram divididos em qualidades alta, média e baixa, sendo que os i* de qualidade baixa são os que precisam de refatoração urgente.</p>

## 4. Perguntas

**1** - O centro do modelo é uma meta?

**2** - As setas estão corretamente direcionadas?

**3** - As tarefas estão apresentadas por meio de verbos?

**4** - Existem ao menos 2 recursos/informações apresentados no modelo?

**5** - Existem ao menos 2 critérios de qualidade apresentados no modelo?

**6** - As metas são válidas e estão escritas corretamente?

**7** - Há clareza na ordem sequencial/cronológica dos artefatos?

**8** - Existe dependência externa ao SR?

**9** - As dependências no SD estão devidamente representadas (graficamente e semanticamente)?

## 5. Tabela de Avaliação
| i* | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| ---- | - | - | - | - | - | - | - | - | - |
| SR-Solicitar Viagem | &#10003; |  | &#10003; |  | &#10003; |  |  | &#10003; | - |
| SD-Passageiro faz reclamação | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; | - | &#10003; |
| SD-Cancelamento de Viagem | &#10003; |  &#10003; | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; | - | &#10003; |
| SR-Cancelamento de Viagem | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; |  | - |
| SR-Avaliação do Passageiro | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; | &#10003; |  | - |
| SR-Escolher Carro | &#10003; | &#10003; | &#10003; |  | &#10003; | &#10003; |  | &#10003; | - |
| SD-Motorista |  | &#10003; |  |  | &#10003; | &#10003; | &#10003; | - |  |
| SR-Motorista | &#10003; |  | &#10003; |  | &#10003; |  |  |  | - |
| SD-Realizar Pagamento |  | &#10003; | &#10003; | &#10003; |  |  | &#10003; | - | &#10003; |
| SR-Realizar Pagamento | &#10003; | &#10003; | &#10003; |  | &#10003; | &#10003; | &#10003; |  | - |

## 6. Qualidade do Modelo

### 6.1 Critérios de qualidade: 

* Reprovação em no máximo um critério - **Qualidade Alta**
* Reprovação em 2 ou 3 critérios - **Qualidade Média**
* Reprovação em mais de 3 critérios - **Qualidade Baixa**

## 7. Análise dos Modelos

### 7.1 Qualidade Baixa

* **SR-Solicitar Viagem:**
   * O modelo está confuso
   * As setas não estão direcionadas corretamente
   * Metas não descritas na maneira apropriada
   * Existem poucos recursos

* **SD-Motorista:**
   * Tarefas não estão descritas na maneira correta

* **SR-Motorista:**
   * Não possui dependência externa
   * Há metas utilizadas de forma incorreta
   * As setas não estão direcionadas corretamente
   * Existem poucos recursos

### 7.2 Qualidade Média

* **SD-Realizar Pagamento:**
   * Não possui metas

* **SR-Realizar Pagamento:**
   * Não possui recursos
   * Não possui dependência externa

* **SR-Escolha de Carro:**
   * Uso incorreto de ANDs


### 7.3 Qualidade Alta

* **SD-Passageiro faz Reclamação:**
   * Não foi detectado nenhum defeito de modelagem, com base no questionário aplicado

* **SD-Cancelamento de Viagem:**
   * Não foi detectado nenhum defeito de modelagem, com base no questionário aplicado

* **SR-Cancelamento de Viagem:**
   * Não possui dependência externa

* **SR-Avaliação do Passageiro:**
   * Não possui dependência externa



## 8. Conclusões
<p>Os resultados obtidos com a inspeção foram de que 3 modelos tem qualidade baixa, 3 tem qualidade média e 4 tem qualidade alta.</p> 
<p>O maior defeito geral dos SRs foi a falta de dependência externa. Os modelos com qualidade baixa estão confusos e em desacordo com a notação. A refatoração destes começará em breve.</p>
<p>A inspeção se mostrou extremamente útil apontando as inconsistências dos modelos feitos pelo grupo, ajudando a encontrar defeitos não tão visíveis e a priorizar quais modelos devem ser refatorados.</p>