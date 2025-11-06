#Importa as funções do Flask
from flask import Flask, render_template, request, redirect, url_for

#Import a biblioteca Mysql
import mysql.connector

#Cria a aplicação Flask
app = Flask(__name__)

#Rota para a página inicial
def get_connection():
  return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="senai",
        database="bdprodutos"
    )

@app.route('/produtos/cadastrar', methods=['GET', 'POST'])
def cadastrarProdutos():
    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        preco = request.form["preco"]
        quantidade = request.form["quantidade"]
        fabricante = request.form["fabricante"]

        try:
            conn = get_connection()
            cursor = conn.cursor()

            sql = """
                INSERT INTO tbprodutos (Nome, Descricao, Preco, Quantidade, Fabricante)
                VALUES (%s, %s, %s, %s, %s)
            """
            valores = (nome, descricao, preco, quantidade, fabricante)

            cursor.execute(sql, valores)
            conn.commit()
            cursor.close()

            return """
                <script>
                    alert("Produto cadastrado com sucesso!");
                    window.location.href = "/produtos/cadastrar";
                </script>
            """
        except Exception as e:

            return f"""
                <script>
                    alert("Erro ao cadastrar o produto: {e}");
                    window.history.back();
                </script>
            """
    else:
        return render_template("produtos/cadastrar.html")
    
if __name__ == "__main__":
   app.run(debug=True)