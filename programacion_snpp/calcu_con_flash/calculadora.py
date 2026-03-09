from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/calcular", methods=["GET", "POST"])
def calcular():
    if request.method == "POST":
        numero1 = float(request.form["num1"])
        numero2 = float(request.form["num2"])
        operacion = request.form["op"]

        if operacion == "+":
            resultado = numero1 + numero2
        elif operacion == "-":
            resultado = numero1 - numero2
        elif operacion == "*":
            resultado = numero1 * numero2
        elif operacion == "/":
            if numero2 != 0:
                resultado = numero1 / numero2
            else:
                resultado = "Error: división por cero"
        else:
            resultado = "Operación no válida"

        return render_template("index.html", result=resultado)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)