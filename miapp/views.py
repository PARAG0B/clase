from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Practica

# ---------- HOME / DEMO ----------
def saludo(request):
    return HttpResponse("Hola Mundo")

def vista(request):
    return render(request, "anime.html")

def lala(request):
    return render(request, "index.html")


# ---------- REGISTRO ----------
def formulario(request):
    if request.method == "POST":
        usern = request.POST.get("username", "").strip()
        passw1 = request.POST.get("password1", "")
        passw2 = request.POST.get("password2", "")
        image_url = request.POST.get("image_url", "").strip()

        if not usern or not passw1 or not passw2 or not image_url:
            return render(request, "formulario.html", {
                "infosms": "Todos los campos son obligatorios."
            })

        if Practica.objects.filter(username=usern).exists():
            return render(request, "formulario.html", {
                "infosms": "El nombre de usuario ya existe",
                "infosms2": "Intenta con otro diferente."
            })

        if passw1 != passw2:
            return render(request, "formulario.html", {
                "infosms": "Las contraseñas no coinciden."
            })

        Practica.objects.create(
            username=usern,
            password=passw2,
            image_url=image_url
        )

        return redirect("login")

    return render(request, "formulario.html")


# ---------- LOGIN ----------
def login_view(request):
    if request.method == "POST":
        usern = request.POST.get("username", "").strip()
        passw = request.POST.get("password", "")

        try:
            user = Practica.objects.get(username=usern, password=passw)
            request.session["user_id"] = user.id
            request.session["username"] = user.username
            return redirect("usuarios")
        except Practica.DoesNotExist:
            return render(request, "login.html", {
                "infosms": "Usuario o contraseña incorrectos."
            })

    return render(request, "login.html")


def logout_view(request):
    request.session.flush()
    return redirect("login")


# ---------- LISTAR USUARIOS (después de login) ----------
def usuarios_view(request):
    if not request.session.get("user_id"):
        return redirect("login")

    usuarios = Practica.objects.all().order_by("id")
    return render(request, "usuarios.html", {"usuarios": usuarios})


# ---------- ELIMINAR ----------
def eliminar_usuario(request, user_id):
    if not request.session.get("user_id"):
        return redirect("login")

    user = get_object_or_404(Practica, id=user_id)

    # opcional: evitar que se borre a sí mismo
    if user.id == request.session.get("user_id"):
        return redirect("usuarios")

    user.delete()
    return redirect("usuarios")


# ---------- ACTUALIZAR ----------
def actualizar_usuario(request, user_id):
    if not request.session.get("user_id"):
        return redirect("login")

    user = get_object_or_404(Practica, id=user_id)

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        image_url = request.POST.get("image_url", "").strip()
        password1 = request.POST.get("password1", "")
        password2 = request.POST.get("password2", "")

        # Validar username único
        if Practica.objects.filter(username=username).exclude(id=user.id).exists():
            return render(request, "actualizar.html", {
                "user": user,
                "infosms": "Ese nombre de usuario ya está en uso."
            })

        if password1 or password2:
            if password1 != password2:
                return render(request, "actualizar.html", {
                    "user": user,
                    "infosms": "Las contraseñas no coinciden."
                })
            user.password = password2

        user.username = username
        user.image_url = image_url
        user.save()

        return redirect("usuarios")

    return render(request, "actualizar.html", {"user": user})
