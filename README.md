### Passos para instalação

1. **Clone o repositório**

```bash
git clone https://github.com/JefersonQueiroga/matricula.git
```

2. **Entre na pasta do projeto**

```bash
cd matricula
```

3. **Crie um ambiente virtual**

```bash
python -m venv venv
```

4. **Ative o ambiente virtual**

```bash
venv\Scripts\activate
```

5. **Instale as dependências do projeto**

```bash
pip install -r requirements.txt
```

6. **Execute as migrações**

```bash
python manage.py makemigrations
python manage.py migrate
```

7. **Carregue os dados iniciais de cidades e cursos**

```bash
python manage.py loaddata dados_iniciais.json
```

8. **Inicie o servidor**

```bash
python manage.py runserver
```

Agora, o sistema estará disponível em `http://localhost:8000`.
# Trabalho-de-desenvolvimento-de-CRUD
