# TaskLevelling — Arquitetura Backend (FastAPI)

## 1. Stack Tecnológica
- **Linguagem:** Python 3.11+
- **Framework Web:** FastAPI (async, validação automática, geração nativa de OpenAPI/Swagger).
- **ORM / Validação:** SQLModel (une SQLAlchemy + Pydantic em modelos limpos) ou SQLAlchemy 2.0 + Pydantic v2.
- **Banco de Dados:** SQLite para desenvolvimento local/MVP (fácil backup em arquivo único) com migração simples para PostgreSQL se hospedado.
- **Migrações:** Alembic.
- **Agendamento (Cron/Reset Diário):** APScheduler ou verificação *lazy* (ao carregar o app no novo dia, o backend processa os dias pendentes desde o último acesso).

---

## 2. Estrutura de Pastas Sugerida
```text
backend/
├── app/
│   ├── main.py              # Ponto de entrada, CORS, inicialização
│   ├── core/
│   │   ├── config.py        # Variáveis de ambiente e constantes de balanceamento
│   │   └── database.py      # Conexão e sessão do banco
│   ├── models/              # Tabelas do banco (SQLModel / SQLAlchemy)
│   │   ├── player.py
│   │   ├── attribute.py
│   │   ├── quest.py
│   │   └── reward.py
│   ├── schemas/             # Contratos de entrada/saída (Pydantic)
│   ├── services/            # Regras de negócio puras (Game Engine)
│   │   ├── xp_calculator.py # Fórmulas de XP, Level Up e Multiplicadores
│   │   ├── decay_engine.py  # Cálculo de perda de atributos por inatividade
│   │   └── quest_service.py # Orquestração de conclusão de quests e Bosses
│   └── api/
│       └── routes/          # Endpoints HTTP organizados por domínio
├── tests/                   # Testes unitários das regras de XP e decaimento
└── pyproject.toml
```

---

## 3. Modelagem de Dados (Entidades Principais)

### `Player` (Perfil Único / Usuário)
- `id`: int (PK)
- `name`: str
- `level`: int (default: 1)
- `current_xp`: int (default: 0)
- `xp_to_next_level`: int (calculado via fórmula exponencial suave, ex: `100 * (level ** 1.5)`)
- `coins`: int (default: 0)
- `daily_streak`: int (default: 0)
- `last_reset_date`: date (controle para a virada do dia)

### `Attribute` (Atributos Dinâmicos)
- `id`: int (PK)
- `name`: str (ex: "Inteligência", "Força", "Agilidade")
- `icon`: str (identificador visual)
- `current_value`: float (ex: 10.0 — permite decaimento fracionado como `-0.2` por dia falho)
- `decay_rate_per_miss`: float (quanto perde se falhar na rotina ligada a ele)
- `last_trained_at`: datetime

### `Quest` (Missões)
- `id`: int (PK)
- `title`: str
- `description`: str | None
- `type`: Enum (`DAILY`, `EMERGENCY`, `SIDE`, `MAIN_BOSS`)
- `difficulty`: Enum (`EASY`, `MEDIUM`, `HARD`, `EPIC`)
- `status`: Enum (`PENDING`, `COMPLETED`, `FAILED`)
- `parent_quest_id`: int | None (FK para `Quest.id` — permite ligar Side Quests e Diárias a uma Main Quest)
- `attribute_id`: int (FK para `Attribute.id` — atributo principal treinado)
- `attribute_gain`: float (quanto soma no atributo ao concluir)
- `due_date`: datetime | None
- `completed_at`: datetime | None

### `Reward` (Loja) & `RewardLog` (Histórico)
- `Reward`: `id`, `title`, `description`, `cost_coins`, `is_repeatable`
- `ActivityLog`: `id`, `event_type` (`QUEST_DONE`, `LEVEL_UP`, `DECAY`, `REWARD_BOUGHT`), `description`, `xp_delta`, `coins_delta`, `created_at`

---

## 4. Regras de Negócio Críticas (Services)

### 4.1. Estratégia de "Virada do Dia" (Lazy Daily Reset)
Em vez de depender de um servidor rodando 24h com *cron job* complexo, o backend pode rodar a função `check_and_process_daily_reset()` sempre que o usuário abrir o app (`GET /player/status`) ou concluir uma tarefa:
1. Compara `player.last_reset_date` com a data atual (`today`).
2. Para cada dia passado entre `last_reset_date` e `today`:
   - Verifica se todas as `Quest(type=DAILY)` estavam `COMPLETED`.
   - Se **não** estavam: zera `daily_streak` e para cada diária não concluída, subtrai `attribute.decay_rate_per_miss` do atributo correspondente (garantindo mínimo de `1.0`). Registra um `ActivityLog` de decaimento.
   - Reseta o status das diárias para `PENDING`.
3. Atualiza `last_reset_date = today`.

### 4.2. Conclusão de Missões (`quest_service.complete_quest`)
- **Se `DAILY`:** Marca como `COMPLETED`. Checa se **todas** as `DAILY` do dia estão `COMPLETED`. Apenas se todas estiverem concluídas, libera o pacote de XP + Moedas do dia e incrementa `daily_streak`.
- **Se `EMERGENCY`:** Calcula recompensa base pela dificuldade × `1.5` (bônus de urgência). Credita XP Geral, Atributo e Moedas imediatamente.
- **Se `SIDE`:** Credita XP Geral, Atributo e Moedas pela dificuldade. Se tiver `parent_quest_id`, contabiliza progresso na Main Quest.
- **Se `MAIN_BOSS`:** Verifica se as missões filhas obrigatórias foram concluídas (opcional/configurável). Entrega recompensa massiva (ex: `3x` o valor de uma missão comum da mesma dificuldade) + bônus de conclusão de arco.