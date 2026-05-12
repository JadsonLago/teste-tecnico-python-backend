# 🚀 API Performance Log — Foco e Produtividade

> Entenda seu estado de **flow** e transforme sua produtividade com diagnósticos inteligentes.

Esta API foi criada para ajudar desenvolvedores e estudantes a **registrarem seu nível de foco** durante sessões de trabalho e, ao final, receberem um **diagnóstico personalizado** sobre seu desempenho. Em vez de apenas listar tarefas, o foco está em entender **como você trabalha**.

---

## ✨ Funcionalidades

- **📝 Registro de Sessões de Foco** — Registre blocos de trabalho com nível de foco, tempo, comentários e categoria.
- **📊 Diagnóstico Inteligente** — Receba feedback automático baseado na sua média de foco e tempo total dedicado.
- **🏷️ Categorias Personalizadas** — Organize suas sessões por tipo (coding, reunião, estudo, etc.).
- **🔍 Validação Robusta** — Garantia de que os dados inseridos seguem as regras de negócio (ex: nível de foco entre 1 e 5).

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Versão | Propósito |
|---|---|---|
| **Python** | 3.11+ | Linguagem base do projeto |
| **FastAPI** | — | Framework web moderno e performático |
| **Pydantic** | v2 | Validação de dados e schemas |
| **Pytest** | — | Testes automatizados |
| **Docker** | — | Containerização e deploy |
| **Uvicorn** | — | Servidor ASGI para execução |

---

## 📦 Como Executar

### 🔧 Pré-requisitos

- Python 3.11 ou superior instalado
- (Opcional) Docker instalado

### ▶️ Rodando Localmente com Uvicorn

```bash
# 1. Clone o repositório
git clone https://github.com/JadsonLago/teste-tecnico-python-backend.git
cd teste-tecnico-python-backend

# 2. Crie e ative um ambiente virtual
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
# source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Inicie o servidor
uvicorn app.main:app --reload
```

Acesse a API em **http://localhost:8000**.

### 🐳 Rodando com Docker

```bash
# 1. Clone o repositório
git clone https://github.com/JadsonLago/teste-tecnico-python-backend.git
cd teste-tecnico-python-backend

# 2. Construir a imagem
docker build -t api-performance-log .

# 3. Executar o container
docker run -d -p 8000:8000 --name api-performance-log api-performance-log
```

Acesse a API em **http://localhost:8000**.

### 🧪 Executando os Testes

```bash
# Com ambiente virtual ativado
pytest -v

# Com Docker (executa os testes dentro do container)
docker build -t api-performance-log --target test .
# ou diretamente:
docker run --rm api-performance-log pytest -v
```

---

## 📖 Documentação da API (Swagger)

Com o servidor rodando, acesse a documentação interativa em:

👉 **http://localhost:8000/docs**

Lá você pode testar todos os endpoints diretamente pelo navegador.

---

## 🛣️ Endpoints

### `POST /registro-foco`

Registra uma sessão de trabalho.

**Campos obrigatórios:**

| Campo | Tipo | Descrição |
|---|---|---|
| `nivel_foco` | `int` (1–5) | Nível de foco da sessão |
| `tempo_minutos` | `int` | Duração da sessão em minutos |
| `comentario` | `string` | Descrição do que foi feito |

**Campos opcionais:**

| Campo | Tipo | Descrição |
|---|---|---|
| `categoria` | `string` | Categoria da sessão (ex: `coding`, `reunião`, `estudo`) |

**Exemplo de requisição:**

```json
{
  "nivel_foco": 4,
  "tempo_minutos": 60,
  "comentario": "Implementei a lógica de diagnóstico",
  "categoria": "coding"
}
```

### `GET /diagnostico-produtividade`

Retorna um diagnóstico completo baseado em todos os registros armazenados.

**Exemplo de resposta:**

```json
{
  "total_registros": 5,
  "media_foco": 3.8,
  "total_minutos": 240,
  "categoria_mais_frequente": "coding",
  "diagnostico": "Seu nível de foco está dentro do esperado. Com pequenos ajustes na rotina, você pode alcançar um desempenho ainda melhor. Continue assim!"
}
```

---

## 🧠 Decisões de Engenharia

### ✅ Validação Estrita com Pydantic

O campo `nivel_foco` é validado com um **`field_validator`** personalizado que garante que o valor esteja **estritamente entre 1 e 5**. Qualquer valor fora desse range retorna automaticamente um erro `422 Unprocessable Entity` com uma mensagem clara. Isso evita que dados inconsistentes poluam a base e garante que os cálculos de diagnóstico sejam sempre precisos.

```python
@field_validator("nivel_foco")
@classmethod
def validar_nivel_foco(cls, v: int) -> int:
    if v < 1 or v > 5:
        raise ValueError("nivel_foco deve estar entre 1 e 5")
    return v
```

### 🧩 Modularização dos Serviços

A lógica de negócio foi separada em **módulos independentes** dentro de `app/services/`:

- **`diagnostico.py`** — Contém `calcular_media_foco()` e `gerar_feedback_diagnostico()`, funções puras e testáveis isoladamente.
- **`schemas/registro_foco.py`** — Define os modelos Pydantic com validações embutidas.

Essa separação permite:
- Testes unitários focados sem dependência do framework web.
- Reutilização das funções em outros contextos (CLI, scripts, etc.).
- Manutenção simplificada — cada módulo tem uma responsabilidade única.

### 🏷️ Campos Extras e Diagnósticos Inteligentes

Além dos campos obrigatórios, adicionamos:

- **`categoria`** — Permite ao usuário classificar suas sessões (coding, reunião, estudo), enriquecendo a análise.
- **`categoria_mais_frequente`** — O diagnóstico retorna qual categoria foi mais praticada, dando visibilidade sobre onde o tempo está sendo investido.
- **Feedback contextual em 3 níveis** — A mensagem de diagnóstico se adapta à média:
  - `Média < 3` → Sugestão de pausas e redução de notificações.
  - `3 ≤ Média ≤ 4` → Desempenho moderado com incentivo a pequenos ajustes.
  - `Média > 4` → Parabéns pelo alto nível de produtividade.

---

## 📁 Estrutura do Projeto

```
teste-tecnico-python-backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # Configuração FastAPI e rotas
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── registro_foco.py # Modelos Pydantic com validações
│   └── services/
│       ├── __init__.py
│       └── diagnostico.py   # Lógica de negócio (média e feedback)
├── tests/
│   ├── __init__.py
│   └── test_api.py          # Testes automatizados com pytest
├── Dockerfile               # Containerização da aplicação
├── requirements.txt         # Dependências do projeto
└── README.md                # Documentação (você está aqui)
```

---

## 📄 Licença

Projeto desenvolvido como parte de um desafio técnico. Sinta-se à vontade para explorar, usar e adaptar.
