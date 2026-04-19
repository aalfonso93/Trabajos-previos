from flask import Flask, jsonify
import usuario

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///usuarios.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

usuario.db.init_app(app)

@app.before_first_request
def before_first_request_func():
    usuario.db.drop_all()
    usuario.db.create_all()
    usuario.fill()
    print("Base de datos generada")

@app.route("/user/<int:id>/titles")
def titles_by_user(id):
    count = usuario.title_completed_count(id)
    return f"El usuario {id} completó {count} títulos."

@app.route("/user/titles")
def titles_json():
    usuarios = usuario.Usuario.query.all()
    result = {}

    for u in usuarios:
        if u.userId not in result:
            result[u.userId] = usuario.title_completed_count(u.userId)

    return jsonify(result)

@app.route("/user/graph")
def user_graph():
    import matplotlib.pyplot as plt

    usuarios = usuario.Usuario.query.all()
    data = {}

    for u in usuarios:
        if u.userId not in data:
            data[u.userId] = usuario.title_completed_count(u.userId)

    plt.bar(data.keys(), data.values())
    plt.xlabel("Usuarios")
    plt.ylabel("Títulos completados")
    plt.title("Títulos completados por usuario")
    plt.show()

    return "Gráfico generado"

if __name__ == "__main__":
    app.run(debug=True)
