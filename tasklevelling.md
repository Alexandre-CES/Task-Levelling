# TaskLevelling — Documento Base (GDD & Escopo)

## 1. Visão Geral
- **Plataforma:** App Web (Navegador).
- **Conceito:** RPG de produtividade pessoal onde concluir metas reais gera XP Geral (evolução de nível), XP de Atributos (estado atual do personagem) e Moedas (resgate de recompensas pessoais na loja).
- **Filosofia:** Recompensar o esforço real de forma proporcional, incentivar a disciplina diária e refletir a realidade onde a falta de prática causa perda de habilidades (decaimento de atributos).

---

## 2. Mecânicas Principais (Regras do Jogo)

### 2.1. Tipos de Missões (Quests)
1. **Tarefas Diárias (Obrigação / Rotina):**
   - Definidas pelo usuário como deveres rotineiros (ex: estudar, treinar, ler).
   - **Regra Tudo ou Nada:** Não dão recompensa individual ao serem marcadas. O usuário só recebe o pacote de XP e Moedas se concluir **100% das diárias** do dia.
   - **Penalidade por Falha:** Se o dia virar sem que todas tenham sido concluídas, o usuário não ganha a recompensa, zera sua ofensiva (*streak*) e sofre **decaimento nos atributos** vinculados às tarefas não feitas.
2. **Missões de Emergência (Urgência):**
   - Imprevistos inevitáveis de última hora (ex: resolver um problema urgente, consertar algo).
   - **Recompensa:** Baseada na dificuldade escolhida, multiplicada por um **Bônus de Urgência** (ex: `1.5x`).
3. **Missões Secundárias (Side Quests):**
   - Pequenos objetivos pontuais que não exigem grande preparação (ex: organizar uma pasta, fazer um simulado rápido).
   - Podem ser avulsas ou vinculadas a uma Missão Principal.
4. **Missões Principais (Main Quests / Campanhas):**
   - Grandes objetivos de médio/longo prazo (ex: passar em uma prova importante, entregar um projeto grande).
   - **Estrutura:** Composta por etapas preparatórias (pode vincular diárias e secundárias) e culmina em um **Boss Final** (o evento decisivo).
   - **Recompensa Massiva:** Derrotar o Boss entrega uma quantidade altíssima de XP e Moedas, permitindo que o usuário compre recompensas caras na loja e descanse por dias fazendo apenas as diárias obrigatórias.

### 2.2. Nível Geral vs. Atributos (Sistema de Decaimento)
- **Nível Geral (XP Permanente):** Representa a experiência acumulada de vida do usuário. **Nunca diminui**, mesmo se o usuário falhar.
- **Atributos (Estado Atual):** Representam a forma atual do personagem (ex: **Força**, **Inteligência**, **Agilidade**, **Disciplina**, **Carisma**).
  - Toda missão é vinculada a 1 ou mais atributos. Ao concluir, o atributo ganha pontos/XP específico.
  - **Decaimento Realista:** Assim como na vida real (parar de treinar faz perder massa/força; parar de estudar faz esquecer conteúdos), se o usuário negligenciar tarefas de um atributo por um período (ex: falhar em diárias vinculadas a `Força` ou ficar X dias sem treinar), o atributo sofre **perda gradual de pontos** até que o hábito seja retomado.

### 2.3. Dificuldade e Economia
- **Dificuldades:** `Fácil` (1x) | `Média` (1.5x) | `Difícil` (2.5x) | `Épica` (4x).
- **Loja de Recompensas:** O usuário cadastra seus próprios prêmios e define o preço em Moedas (ex: *1h de jogo = 50 moedas*, *Sair para comer = 200 moedas*, *Dia livre de side quests = 500 moedas*).

---

## 3. Matriz de Escopo (O que fazer e o que evitar)

### ✅ O que PRECISA ser implementado (MVP)
- Cadastro e gerenciamento de Atributos personalizados (com valores iniciais).
- CRUD dos 4 tipos de missões (Diárias, Emergência, Secundárias, Principais com Boss).
- Lógica de fechamento diário (*Reset*): verificar se 100% das diárias foram feitas, entregar bônus ou aplicar decaimento de atributos.
- Cálculo automático de XP Geral, XP de Atributo, Level Up e Moedas.
- CRUD da Loja de Recompensas e fluxo de compra/resgate.
- Histórico de transações e log de evolução/decaimento.

### 🌟 O que SERIA LEGAL ser implementado (V2)
- Gráfico de radar (teia de aranha) mostrando o equilíbrio dos atributos atuais.
- Sistema de *Streak* (dias seguidos completando 100% das diárias) com pequenos bônus acumulativos.
- Barra de HP do Boss nas Missões Principais (cada sub-quest concluída tira vida do Boss antes do confronto final).
- Relatório semanal de desempenho ("Resumo da Semana do Aventureiro").

### ✨ O que é DESNECESSÁRIO, mas legal (Perfumaria / Futuro)
- Efeitos sonoros de RPG ao concluir missão, subir de nível ou derrotar um Boss.
- Sistema de Títulos desbloqueáveis baseados no atributo mais alto (ex: *"Sábio"* para Inteligência alta, *"Titã"* para Força).
- Avatar dinâmico que muda de aparência conforme o nível ou estado dos atributos.
- Temas visuais (Medieval, Cyberpunk, Minimalista Dark).

### 🚫 O que DEVE SER EVITADO (Anti-Escopo)
- **Multiplayer / Rankings sociais:** O foco é evolução pessoal realista; comparar atributos com outras pessoas gera ansiedade e incentivo para trapacear nas tarefas.
- **Farm infinito de XP:** Não permitir ganhar XP marcando e desmarcando tarefas repetidamente ou criando micro-tarefas banais sem limite.
- **Notificações agressivas:** O app deve ser um painel de controle pessoal, não uma fonte de spam.
- **Complexidade excessiva de RPG de mesa:** Evitar inventário de 50 equipamentos, árvores de talentos gigantes ou fórmulas matemáticas impossíveis de balancear.

---

## 4. Mapa Conceitual de Rotas (API)

| Método | Rota | Responsabilidade na Regra de Negócio |
| :--- | :--- | :--- |
| `GET` | `/player/status` | Retorna Nível, XP Geral, Moedas, Streak e os valores atuais de cada Atributo. |
| `POST` | `/attributes` | Cria um novo atributo (ex: Força, Inteligência) e define sua taxa de decaimento. |
| `GET` | `/quests` | Lista missões ativas agrupadas por tipo (Diárias, Emergência, Secundárias, Principais). |
| `POST` | `/quests` | Cria uma nova missão, vinculando dificuldade, atributos impactados e (se aplicável) a Main Quest pai. |
| `POST` | `/quests/{id}/complete` | Marca missão como concluída. Se for Emergência/Secundária/Boss, entrega XP e Moedas na hora. Se for Diária, apenas marca como feita e verifica se completou 100% do dia. |
| `POST` | `/system/daily-reset` | Processa a virada do dia: avalia diárias não feitas, aplica decaimento de atributos e reseta as diárias para o novo dia. |
| `GET` | `/shop/rewards` | Lista as recompensas disponíveis na loja do usuário. |
| `POST` | `/shop/rewards/{id}/buy` | Verifica saldo de moedas, desconta o valor e registra o resgate no histórico. |