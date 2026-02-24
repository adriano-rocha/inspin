# 📌 Inspin

Uma aplicação web inspirada no Pinterest, desenvolvida com Python e Flask.

## 🚀 Tecnologias Utilizadas

- Python 3
- Flask
- SQLAlchemy
- WTForms
- SQLite
- HTML5 & CSS3

## 📁 Estrutura do Projeto
```
Project_Clone_Pinterest/
├── inspin/
│   ├── static/
│   ├── templates/
│   ├── __init__.py
│   ├── forms.py
│   ├── models.py
│   └── routes.py
├── main.py
├── create_database.py
└── requirements.txt
```

## ⚙️ Como Executar

1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/inspin.git
cd inspin
```

2. Crie e ative o ambiente virtual
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

3. Instale as dependências
```bash
pip install -r requirements.txt
```

4. Crie o banco de dados
```bash
python create_database.py
```

5. Execute a aplicação
```bash
python main.py
```

## 🌐 Funcionalidades

- [x] Cadastro de usuário
- [x] Login e logout
- [x] Página de perfil
- [ ] Upload de pins
- [ ] Criação de boards
- [ ] Feed de pins
- [ ] Busca de conteúdo
- [ ] Seguir outros usuários

## 👤 Autor

Adriano Rocha
[GitHub](https://github.com/adriano-rocha/)