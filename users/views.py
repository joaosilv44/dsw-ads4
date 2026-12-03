from django.shortcuts import render, redirect
from .forms import CadastroUsuarioForm


def cadastrar_usuario(request):
    if request.method == 'POST':
        form = CadastroUsuarioForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CadastroUsuarioForm()

    return render(
        request,
        'users/cadastro.html',
        {'form': form}
    )