from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404

from .models import Prueba2


def usuarios_lista(request):
    usuarios = Prueba2.objects.all().order_by("id")

    paginador = Paginator(usuarios, 5)
    numero_pagina = request.GET.get("page")
    pagina = paginador.get_page(numero_pagina)

    return render(request, "pruebaqa/prueba2.html", {
        "pagina": pagina
    })


def usuario_detalle(request, id):
    usuario = get_object_or_404(Prueba2, id=id)

    return render(request, "pruebaqa/prueba2_details.html", {
        "usuario": usuario
    })