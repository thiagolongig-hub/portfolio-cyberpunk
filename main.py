
# Importar o Flask e suas ferramentas
from flask import Flask, render_template, request

app = Flask(__name__)


# Página inicial
@app.route('/')
def index():
    return render_template('index.html')


# Habilidades dinâmicas e formulário de feedback
@app.route('/', methods=['POST'])
def process_form():

    # Identificar qual botão de habilidade foi clicado
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_html = request.form.get('button_html')
    button_db = request.form.get('button_db')

    # Receber os dados do formulário de feedback
    email = request.form.get('email')
    text = request.form.get('text')

    # Verificar se o visitante enviou um feedback
    feedback_enviado = False

    if email and text:
        feedback_enviado = True
        print("Novo feedback recebido!")
        print("E-mail:", email)
        print("Comentário:", text)

    # Enviar as informações para o HTML
    return render_template(
        'index.html',
        button_python=button_python,
        button_discord=button_discord,
        button_html=button_html,
        button_db=button_db,
        feedback_enviado=feedback_enviado
    )


if __name__ == "__main__":
    app.run(debug=True)
