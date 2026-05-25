# 🐷 Pulo do Porco - Jogo Web

Um jogo de pixel art estilo "Dino Game" do Chrome, mas com um porquinho que pula sobre cercas de fazenda! Desenvolvido em Django + HTML5 Canvas + SQLite.

## 🎮 Visão Geral do Jogo

**Pulo do Porco** é um jogo web de rolagem horizontal minimalista onde você controla um porquinho pixelado que deve desviar de cercas de madeira. O jogo aumenta de dificuldade progressivamente conforme você sobrevive. Suas pontuações são salvas automaticamente em um banco de dados e exibidas em um leaderboard.

### Mecânicas Principais
- **Controles**: Pressione **Espaço** ou **Seta para Cima** para pular
- **Obstáculos**: Cercas de fazenda em aglomerados variados (único, duplo, triplo)
- **Dificuldade Progressiva**: Velocidade aumenta a cada ponto de pontuação
- **Detecção de Colisão**: Game Over ao tocar em uma cerca
- **Placar Persistente**: Top 10 de pontuações salvas em banco de dados SQLite

## 📁 Estrutura do Projeto

```
pulo-do-porco/
├── manage.py                          # Gerenciador Django
├── db.sqlite3                         # Banco de dados
├── requirements.txt                   # Dependências Python
├── pulo_dino/                         # Configuração do projeto Django
│   ├── __init__.py
│   ├── settings.py                   # Configurações Django
│   ├── urls.py                       # Rotas principais do projeto
│   ├── asgi.py
│   └── wsgi.py
└── game/                              # App principal do jogo
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py                      # Modelo Score para leaderboard
    ├── views.py                       # Views index e save_score
    ├── urls.py                        # Rotas do jogo
    ├── migrations/                    # Migrações de banco de dados
    └── templates/
        └── game/
            └── index.html             # Template principal (Canvas + JS)
```

## 🚀 Instalação e Execução

### 1. Pré-requisitos
- Python 3.8+
- pip (gerenciador de pacotes Python)

### 2. Clonar/Preparar o Repositório
```bash
cd /workspaces/Pulo-do-porco-
```

### 3. Criar Ambiente Virtual (opcional mas recomendado)
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

### 4. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 5. Aplicar Migrações ao Banco de Dados
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Iniciar o Servidor
```bash
python manage.py runserver
```

### 7. Abrir no Navegador
Acesse: **http://localhost:8000/**

## 📊 Modelos de Dados

### Score (HighScore)
Armazena as pontuações dos jogadores:
```python
class Score(models.Model):
    user = models.CharField('Usuário', max_length=150, blank=True, default='Jogador')
    score = models.IntegerField('Pontuação')
    date_achieved = models.DateTimeField('Data', auto_now_add=True)
```

## 🔌 API e Endpoints

### GET /
Renderiza a página principal com o jogo e exibe o Top 10 de recordes.

### POST /save-score/
Endpoint AJAX para salvar uma pontuação ao final do jogo.

**Payload (JSON):**
```json
{
    "score": 1250,
    "user": "João"
}
```

**Resposta:**
```json
{
    "success": true,
    "score": 1250
}
```

## 🎨 Estética e Assets Visuais

- **Porquinho**: Pixel art rosa (#ff69b4) com animação de corrida
- **Cercas**: Madeira pixelada (#8b6914) em aglomerados aleatórios
- **Fundo**: Céu gradiente com grama e elementos de fazenda
- **Estilo**: Minimalista monocromático (com toques de cor rosa)

## 🎯 Histórico de Alterações

- **Commit 1**: Template com porquinho pixelado e cercas de fazenda
  - Substituir dinossauro por porquinho (pink) com animação
  - Substituir cactos por cercas de madeira pixeladas
  - Adicionar elementos de fazenda (celeiro distante)

- **Commit 2**: Views com Top 10 recordes
  - Alterar exibição de Top 5 para Top 10
  - Melhorar documentação dos comentários

## 🛠️ Tecnologias Utilizadas

- **Backend**: Django 3.2+
- **Frontend**: HTML5 Canvas + JavaScript Vanilla
- **Banco de Dados**: SQLite
- **Estilo**: CSS3

## 📝 Notas de Desenvolvimento

### Como o Jogo Funciona (Frontend)
1. Canvas renderiza porquinho e cercas a cada frame
2. Detecção de colisão usando caixas delimitadoras (AABB)
3. Física de gravidade e pulo com aceleração
4. Score aumenta continuamente enquanto vivo
5. Ao Game Over, JSON POST é enviado ao backend para salvar

### Como as Pontuações são Salvas (Backend)
1. Frontend faz fetch POST para `/save-score/`
2. Django recebe JSON com score e nome
3. Salva novo registro em banco via ORM
4. Retorna JSON com confirmação de sucesso
5. Próxima vez que página carrega, Top 10 atualizado

## 🐛 Troubleshooting

**Erro: "django.core.exceptions.ImproperlyConfigured"**
- Verifique se o app `game` está em `INSTALLED_APPS` em settings.py

**Scores não salvam**
- Verifique o console do navegador (F12) para erros de fetch
- Verifique se o banco de dados foi migrado: `python manage.py migrate`

**Canvas branco/não renderiza**
- Atualize o navegador (Ctrl+F5)
- Verifique compatibilidade do navegador (Chrome, Firefox, Edge recomendados)

## 🚀 Próximos Passos (Ideias)

- [ ] Adicionar power-ups (escudo, velocidade reduzida)
- [ ] Sistema de checkpoint/níveis
- [ ] Efeitos sonoros e música de fundo
- [ ] Multiplayer local
- [ ] Modo hardcore/infinito

---

**Versão**: 1.0  
**Última atualização**: 2026-05-25  
**Desenvolvedor**: Nando Peixoto
