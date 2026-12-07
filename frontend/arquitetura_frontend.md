# TaskLevelling — Arquitetura Frontend (Vue 3 + TypeScript)

## 1. Stack Tecnológica
- **Framework:** Vue 3 (Composition API com `<script setup lang="ts">`).
- **Build Tool:** Vite.
- **Linguagem:** TypeScript (strict mode).
- **Gerenciamento de Estado Global:** Pinia (para estado reativo do Jogador, Atributos, Quests e Loja).
- **Estilização & UI:** Tailwind CSS + Shadcn-vue (componentes acessíveis e customizáveis) + Lucide Icons.
- **Integração com API:** Axios ou Fetch nativo + **`openapi-typescript`** (gera automaticamente todas as interfaces TS direto do `/openapi.json` do FastAPI).
- **Visualização de Dados:** Chart.js / Vue-Chartjs (para o gráfico de radar dos atributos).

---

## 2. Estrutura de Pastas Sugerida
```text
frontend/
├── src/
│   ├── api/
│   │   ├── schema.d.ts       # Gerado automaticamente pelo FastAPI (OpenAPI)
│   │   ├── client.ts         # Instância HTTP configurada
│   │   └── endpoints.ts      # Funções tipadas (getQuests, completeQuest, etc.)
│   ├── stores/               # Estado global (Pinia)
│   │   ├── playerStore.ts    # Nível, XP, Moedas, Atributos e Streak
│   │   ├── questStore.ts     # Listas de Diárias, Emergência, Side e Main Quests
│   │   └── shopStore.ts      # Recompensas e histórico de resgates
│   ├── components/
│   │   ├── hud/              # Barra superior de XP, Moedas, Nível e Streak
│   │   ├── attributes/       # Cards de atributos com alerta visual de decaimento
│   │   ├── quests/           # QuestCard, BossCard, ModalNovaQuest
│   │   └── shop/             # RewardCard e confirmação de resgate
│   ├── views/                # Páginas principais
│   │   ├── DashboardView.vue # Visão geral: Diárias, Emergências e Status do Dia
│   │   ├── CampaignsView.vue # Missões Principais (Main Quests + Bosses)
│   │   ├── CharacterView.vue # Detalhes dos Atributos, Decaimento e Logs
│   │   └── ShopView.vue      # Loja de Recompensas
│   ├── router/
│   │   └── index.ts
│   └── App.vue
├── package.json
└── tsconfig.json
```

---

## 3. Telas e Experiência do Usuário (UX)

### 3.1. HUD Persistente (Topo / Lateral)
Sempre visível para dar sensação de jogo:
- Nível atual + Barra de progresso de XP até o próximo nível.
- Saldo de Moedas em destaque.
- Contador de Ofensiva (*Streak* de dias perfeitos nas diárias).

### 3.2. Dashboard (Foco no Hoje)
- **Bloco de Tarefas Diárias (Tudo ou Nada):**
  - Barra de progresso mostrando `X / Y diárias concluídas`.
  - Indicador claro da recompensa bloqueada que será liberada ao atingir `100%`.
- **Missões de Emergência:** Botão de criação rápida ("Surgiu uma emergência") com destaque visual (cor âmbar/vermelha) mostrando o bônus de urgência.
- **Missões Secundárias:** Lista limpa filtrável por atributo ou dificuldade.

### 3.3. Tela de Campanhas (Main Quests & Bosses)
- Visualização em formato de "Árvore" ou "Card de Campanha":
  - Mostra o **Boss Final** no topo (com dificuldade e recompensa massiva).
  - Abaixo dele, as **Missões Secundárias e Diárias vinculadas** que preparam o jogador para enfrentar o Boss.

### 3.4. Ficha do Personagem (Atributos e Decaimento)
- Lista os atributos (Força, Inteligência, etc.) com barras de progresso e indicadores de estado:
  - *Em ascensão* (treinado recentemente).
  - *Estável*.
  - *Em risco de decaimento* (alerta visual caso o usuário esteja negligenciando tarefas daquele atributo).
- Feed de **Log de Atividades** (mostrando ganhos de XP, compras na loja e eventuais perdas por decaimento).

---

## 4. Fluxo de Desenvolvimento Recomendado (Front + Back)
1. Subir o backend FastAPI e validar as rotas no `http://localhost:8000/docs`.
2. Rodar o script `npx openapi-typescript http://localhost:8000/openapi.json -o src/api/schema.d.ts` no frontend sempre que alterar um modelo no Python.
3. Construir as *Stores* do Pinia primeiro para garantir que concluir uma quest atualize automaticamente a barra de XP, os atributos e o saldo de moedas na tela sem precisar recarregar a página.