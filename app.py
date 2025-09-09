from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_mail import Mail, Message
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui'  # Mude para uma chave mais segura em produção

# Configurações do banco de dados SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///contatos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Configurações do Flask-Mail (configure com suas credenciais)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'seu_email@gmail.com'  # Configure com seu email
app.config['MAIL_PASSWORD'] = 'sua_senha_app'        # Configure com sua senha de app
app.config['MAIL_DEFAULT_SENDER'] = 'seu_email@gmail.com'

# Inicializar extensões
db = SQLAlchemy(app)
mail = Mail(app)

# Modelo do banco de dados para contatos
class Contato(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    mensagem = db.Column(db.Text, nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Contato {self.nome}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'email': self.email,
            'mensagem': self.mensagem,
            'data': self.data_criacao.strftime('%d/%m/%Y %H:%M:%S')
        }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/contato', methods=['POST'])
def contato():
    try:
        nome = request.form.get('nome')
        email = request.form.get('email')
        mensagem = request.form.get('mensagem')
        
        if not nome or not email or not mensagem:
            return jsonify({'status': 'erro', 'mensagem': 'Todos os campos são obrigatórios!'})
        
        # Criar novo contato no banco de dados
        novo_contato = Contato(
            nome=nome,
            email=email,
            mensagem=mensagem
        )
        
        # Salvar no banco de dados
        db.session.add(novo_contato)
        db.session.commit()
        
        # Enviar email (opcional - configure as credenciais acima)
        try:
            msg = Message(
                subject=f'Novo contato de {nome}',
                recipients=['seu_email@gmail.com'],  # Configure com seu email
                body=f"""
Novo contato recebido:

Nome: {nome}
Email: {email}
Mensagem: {mensagem}
Data: {novo_contato.data_criacao.strftime('%d/%m/%Y %H:%M:%S')}
                """
            )
            mail.send(msg)
        except Exception as e:
            print(f"Erro ao enviar email: {e}")
        
        return jsonify({'status': 'sucesso', 'mensagem': 'Mensagem enviada com sucesso!'})
    
    except Exception as e:
        db.session.rollback()
        print(f"Erro ao salvar contato: {e}")
        return jsonify({'status': 'erro', 'mensagem': 'Erro interno do servidor'})

@app.route('/contatos')
def listar_contatos():
    """Rota para visualizar todos os contatos"""
    contatos = Contato.query.order_by(Contato.data_criacao.desc()).all()
    contatos_dict = [contato.to_dict() for contato in contatos]
    return render_template('contatos.html', contatos=contatos_dict)

@app.route('/api/curiosidades')
def api_curiosidades():
    """API para retornar curiosidades (migração do JavaScript)"""
    import random
    
    curiosidades = [
        "O nome 'brigadeiro' é uma homenagem ao Brigadeiro Eduardo Gomes, um político brasileiro.",
        "Em outros países, o brigadeiro é conhecido como 'trufa de chocolate brasileira'.",
        "A receita original do brigadeiro não levava chocolate em pó, mas sim uma mistura de leite e ovos.",
        "Existe um Guinness World Record para o maior brigadeiro do mundo, com mais de uma tonelada!",
        "O brigadeiro foi criado na década de 1940 durante a campanha política de Eduardo Gomes.",
        "No exterior, o brigadeiro é considerado uma das sobremesas mais representativas do Brasil.",
        "A textura cremosa do brigadeiro vem do cozimento lento e constante do leite condensado."
    ]
    
    return jsonify({'curiosidade': random.choice(curiosidades)})

@app.route('/api/estatisticas')
def api_estatisticas():
    """API para retornar estatísticas dos contatos"""
    total_contatos = Contato.query.count()
    contatos_hoje = Contato.query.filter(
        db.func.date(Contato.data_criacao) == datetime.utcnow().date()
    ).count()
    
    return jsonify({
        'total_contatos': total_contatos,
        'contatos_hoje': contatos_hoje
    })

# Criar tabelas do banco de dados
def create_tables():
    """Criar tabelas do banco de dados se não existirem"""
    with app.app_context():
        db.create_all()
        print("Tabelas do banco de dados criadas com sucesso!")

if __name__ == '__main__':
    # Criar tabelas do banco de dados
    create_tables()
    app.run(debug=True, host='0.0.0.0', port=5000)
