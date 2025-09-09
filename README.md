# A Delícia do Brigadeiro - Site com Flask

Site sobre receita de brigadeiro com formulário de contato integrado usando Flask.

## Funcionalidades

- 📖 Receita detalhada de brigadeiro
- 🖼️ Carrossel de imagens automático
- 💭 Curiosidades sobre brigadeiro (API Flask)
- 📧 Formulário de contato funcional
- 📊 Painel administrativo para visualizar contatos

## Tecnologias Utilizadas

- **Frontend**: HTML5, CSS3, JavaScript
- **Backend**: Flask (Python)
- **Email**: Flask-Mail

## Como Executar

### 1. Instalar Dependências

```bash
# O ambiente virtual já foi criado e configurado
# As dependências já foram instaladas automaticamente
```

### 2. Configurar Email (Opcional)

Edite o arquivo `app.py` e configure suas credenciais de email nas linhas:

```python
app.config['MAIL_USERNAME'] = 'seu_email@gmail.com'
app.config['MAIL_PASSWORD'] = 'sua_senha_app'
app.config['MAIL_DEFAULT_SENDER'] = 'seu_email@gmail.com'
```

**Nota**: Para Gmail, você precisa gerar uma "senha de app" nas configurações de segurança.

### 3. Executar o Servidor

```bash
# Ativar o ambiente virtual (se necessário)
source .venv/bin/activate

# Executar o servidor Flask
python app.py
```

### 4. Acessar o Site

- **Site principal**: http://localhost:5000
- **Painel de contatos**: http://localhost:5000/contatos

## Estrutura do Projeto

```
SiteDan/
├── app.py                 # Aplicação Flask principal
├── requirements.txt       # Dependências Python
├── templates/
│   ├── index.html        # Página principal
│   └── contatos.html     # Painel administrativo
├── static/
│   ├── style.css         # Estilos CSS
│   └── script.js         # JavaScript
└── .venv/                # Ambiente virtual Python
```

## APIs Disponíveis

- `GET /` - Página principal
- `POST /contato` - Envio de formulário de contato
- `GET /contatos` - Painel administrativo de contatos
- `GET /api/curiosidades` - API que retorna curiosidades aleatórias

## Funcionalidades do Formulário

✅ Validação de campos obrigatórios  
✅ Envio via AJAX (sem recarregar a página)  
✅ Feedback visual de sucesso/erro  
✅ Armazenamento de contatos  
✅ Envio de email (opcional)  
✅ Interface responsiva  

## Melhorias Futuras

- 🗄️ Integração com banco de dados (SQLite/PostgreSQL)
- 🔐 Sistema de autenticação para o painel administrativo
- 📱 Aplicativo mobile
- 🌟 Sistema de avaliações
- 📷 Upload de imagens de usuários
