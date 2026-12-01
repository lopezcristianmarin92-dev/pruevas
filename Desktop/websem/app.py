from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "clave_secreta_sem_montessori"

# Usuarios de prueba
USUARIOS = {
    "admin@montessori.edu": {"password": "123", "nombre": "Administrador", "rol": "admin"},
    "editor@montessori.edu": {"password": "123", "nombre": "Editor", "rol": "editor"},
}


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        flash(f"¡Gracias, {nombre}! Hemos recibido tu pregunta o memoria.")
        return redirect(url_for("index"))

    return render_template(
        "index.html",
        rol=session.get("rol"),
        usuario_nombre=session.get("usuario_nombre"),
    )


@app.route("/historia")
def historia():
    return render_template(
        "historia.html",
        rol=session.get("rol"),
        usuario_nombre=session.get("usuario_nombre"),
    )


@app.route("/novedades")
def novedades():
    return render_template(
        "novedades.html",
        rol=session.get("rol"),
        usuario_nombre=session.get("usuario_nombre"),
    )


@app.route("/obras")
def obras():
    return render_template(
        "obras.html",
        rol=session.get("rol"),
        usuario_nombre=session.get("usuario_nombre"),
    )


@app.route("/recuerdos")
def recuerdos():
    return render_template(
        "recuerdos.html",
        rol=session.get("rol"),
        usuario_nombre=session.get("usuario_nombre"),
    )


@app.route("/control")
def control():
    if session.get("rol") not in ["admin", "editor"]:
        flash("Acceso restringido.")
        return redirect(url_for("index"))
    return "<h1>Panel de Control</h1><a href='/'>Volver</a>"


@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    next_url = request.form.get("next") or url_for("index")

    usuario = USUARIOS.get(email)
    if usuario and usuario["password"] == password:
        session["rol"] = usuario["rol"]
        session["usuario_nombre"] = usuario["nombre"]
        flash(f"Bienvenido, {usuario['nombre']}.")
    else:
        flash("Correo o contraseña incorrectos.")

    return redirect(next_url)


@app.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada correctamente.")
    next_url = request.args.get("next") or url_for("index")
    return redirect(next_url)


if __name__ == "__main__":
    app.run(debug=True)