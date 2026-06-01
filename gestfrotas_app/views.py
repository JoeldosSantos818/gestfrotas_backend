from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login as auth_login
from .models import User, Motorista, Veiculo, Rota, Manutencao, Abastecimento, EmpresaManutencao


def index(request):
    return render(request, 'gestfrotas_app/index.html')

##requisições para as páginas##
@login_required(login_url='login')
def dashboard(request):
    return render(request, 'gestfrotas_app/dashboard.html')

#login de acesso para o dashboard##
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('home')
        else:
            return render(request, 'gestfrotas_app/login.html', {'error': 'Credenciais inválidas'})
    else:
        return render(request, 'gestfrotas_app/login.html')

#crud para usuários
def criar_usuario(request):
    if request.method == 'GET':
        user = User.objects.all()
        return render(request, 'gestfrotas_app/criar_usuario.html', {'users': user})
    elif request.method == 'POST':
        user = User.objects.create(
            username=request.POST['username'],
            email=request.POST['email'],
            telefone=request.POST['telefone'],
            gabinete=request.POST['gabinete'],
            morada=request.POST['morada'],
            rota_id=request.POST['rota_id'],
            password=request.POST['password'],
        )
        return render(request, 'gestfrotas_app/criar_usuario.html', {'users': User.objects.all()})

def deletar_usuario(request, id):
    user = get_object_or_404(User, id=id)
    user.delete()
    return render(request, 'gestfrotas_app/criar_usuario.html', {'users': User.objects.all()})

def editar_usuario(request, id):
    user = get_object_or_404(User, id=id)
    if request.method == 'GET':
        return render(request, 'gestfrotas_app/editar_usuario.html', {'user': user})
    elif request.method == 'POST':
        user.username = request.POST['username']
        user.email = request.POST['email']
        user.telefone = request.POST['telefone']
        user.morada = request.POST['morada']
        user.gabinete = request.POST['gabinete']
        user.rota_id = request.POST['rota_id']
        user.password = request.POST['password']
        user.save()
        return render(request, 'gestfrotas_app/criar_usuario.html', {'users': User.objects.all()})
    

##Crud para motoristas##
def criar_motorista(request):
    if request.method == 'GET':
        motorista = Motorista.objects.all()
        return render(request, 'gestfrotas_app/criar_motorista.html', {'motoristas': motorista})
    elif request.method == 'POST':
        motorista = Motorista.objects.create(
            user_id=request.POST['user_id'],
            nun_carta_conducao=request.POST['nun_carta_conducao'],
            categoria_carta=request.POST['categoria_carta'],

        )
        return render(request, 'gestfrotas_app/criar_motorista.html', {'motoristas': Motorista.objects.all()})  
    
def deletar_motorista(request, id):
    motorista = get_object_or_404(Motorista, id=id)
    motorista.delete()
    return render(request, 'gestfrotas_app/criar_motorista.html', {'motoristas': Motorista.objects.all()})

def editar_motorista(request, id):
    motorista = get_object_or_404(Motorista, id=id)
    if request.method == 'GET':
        return render(request, 'gestfrotas_app/editar_motorista.html', {'motorista': motorista})
    elif request.method == 'POST':
        motorista.user_id = request.POST['user_id']
        motorista.nun_carta_conducao = request.POST['nun_carta_conducao']
        motorista.categoria_carta = request.POST['categoria_carta']
        motorista.save()
        return render(request, 'gestfrotas_app/criar_motorista.html', {'motoristas': Motorista.objects.all()})
    
##Crud para veículos##
def criar_veiculo(request):
    if request.method == 'GET':
        veiculo = Veiculo.objects.all()
        return render(request, 'gestfrotas_app/criar_veiculo.html', {'veiculos': veiculo})
    elif request.method == 'POST':
        veiculo = Veiculo.objects.create(
            matricula=request.POST['matricula'],
            marca=request.POST['marca'],
            modelo=request.POST['modelo'],
            ano=request.POST['ano'],
            data_aquisicao=request.POST['data_aquisicao'],
            quilometragem=request.POST['quilometragem'],
            chassi=request.POST['chassi'],
            numero_motor=request.POST['numero_motor'],
            categoria=request.POST['categoria'],
            combustivel=request.POST['combustivel'],
            rota_id=request.POST['rota_id'],
            motorista_id=request.POST['motorista_id'],
        )
        return render(request, 'gestfrotas_app/criar_veiculo.html', {'veiculos': Veiculo.objects.all()})

def deletar_veiculo(request, id):
    veiculo = get_object_or_404(Veiculo, id=id)
    veiculo.delete()
    return render(request, 'gestfrotas_app/criar_veiculo.html', {'veiculos': Veiculo.objects.all()})

def editar_veiculo(request, id):
    veiculo = get_object_or_404(Veiculo, id=id)
    if request.method == 'GET':
        return render(request, 'gestfrotas_app/editar_veiculo.html', {'veiculo': veiculo})
    elif request.method == 'POST':
        veiculo.matricula = request.POST['matricula']
        veiculo.marca = request.POST['marca']
        veiculo.modelo = request.POST['modelo']
        veiculo.ano = request.POST['ano']
        veiculo.data_aquisicao = request.POST['data_aquisicao']
        veiculo.quilometragem = request.POST['quilometragem']
        veiculo.chassi = request.POST['chassi']
        veiculo.numero_motor = request.POST['numero_motor']
        veiculo.categoria = request.POST['categoria']
        veiculo.combustivel = request.POST['combustivel']
        veiculo.rota_id = request.POST['rota_id']
        veiculo.motorista_id = request.POST['motorista_id']
        veiculo.save()
        return render(request, 'gestfrotas_app/criar_veiculo.html', {'veiculos': Veiculo.objects.all()})

##Crud para rotas##
def criar_rota(request):
    if request.method == 'GET':
        rota = Rota.objects.all()
        return render(request, 'gestfrotas_app/criar_rota.html', {'rotas': rota})
    elif request.method == 'POST':
        rota = Rota.objects.create(
            origem=request.POST['origem'],
            destino=request.POST['destino'],
            distancia_km=request.POST['distancia'],
            tempo_estimado=request.POST['duracao'],
        )
        return render(request, 'gestfrotas_app/criar_rota.html', {'rotas': Rota.objects.all()})

def deletar_rota(request, id):
    rota = get_object_or_404(Rota, id=id)
    rota.delete()
    return render(request, 'gestfrotas_app/criar_rota.html', {'rotas': Rota.objects.all()})

def editar_rota(request, id):
    rota = get_object_or_404(Rota, id=id)
    if request.method == 'GET':
        return render(request, 'gestfrotas_app/editar_rota.html', {'rota': rota})
    elif request.method == 'POST':
        rota.origem = request.POST['origem']
        rota.destino = request.POST['destino']
        rota.distancia_km = request.POST['distancia']
        rota.tempo_estimado = request.POST['duracao']
        rota.save()
        return render(request, 'gestfrotas_app/criar_rota.html', {'rotas': Rota.objects.all()})
    
##Crud para manutenções##
def criar_manutencao(request):
    if request.method == 'GET':
        manutencao = Manutencao.objects.all()
        return render(request, 'gestfrotas_app/criar_manutencao.html', {'manutencoes': manutencao})
    elif request.method == 'POST':
        manutencao = Manutencao.objects.create(
            veiculo_id=request.POST['veiculo_id'],
            descricao=request.POST['descricao'],
            custo=request.POST['custo'],
            data_inicio=request.POST['data_inicio'],
            data_fim=request.POST['data_fim'],
            status=request.POST['status'],
        )
        return render(request, 'gestfrotas_app/criar_manutencao.html', {'manutencoes': Manutencao.objects.all()})

def deletar_manutencao(request, id):
    manutencao = get_object_or_404(Manutencao, id=id)
    manutencao.delete()
    return render(request, 'gestfrotas_app/criar_manutencao.html', {'manutencoes': Manutencao.objects.all()})

def editar_manutencao(request, id):
    manutencao = get_object_or_404(Manutencao, id=id)
    if request.method == 'GET':
        return render(request, 'gestfrotas_app/editar_manutencao.html', {'manutencao': manutencao})
    elif request.method == 'POST':
        manutencao.veiculo_id = request.POST['veiculo_id']
        manutencao.descricao = request.POST['descricao']
        manutencao.custo = request.POST['custo']
        manutencao.data_inicio = request.POST['data_inicio']
        manutencao.data_fim = request.POST['data_fim']
        manutencao.status = request.POST['status']
        manutencao.save()
        return render(request, 'gestfrotas_app/criar_manutencao.html', {'manutencoes': Manutencao.objects.all()})
    
#Crud para abastecimentos##
def criar_abastecimento(request):
    if request.method == 'GET':
        abastecimento = Abastecimento.objects.all()
        return render(request, 'gestfrotas_app/criar_abastecimento.html', {'abastecimentos': abastecimento})
    elif request.method == 'POST':
        abastecimento = Abastecimento.objects.create(
            veiculo_id=request.POST['veiculo_id'],
            quantidade_litros=request.POST['quantidade_litros'],
            custo_total=request.POST['custo_total'],
            localizacao=request.POST['localizacao'],
        )
        return render(request, 'gestfrotas_app/criar_abastecimento.html', {'abastecimentos': Abastecimento.objects.all()})  
    
def deletar_abastecimento(request, id):
    abastecimento = get_object_or_404(Abastecimento, id=id)
    abastecimento.delete()
    return render(request, 'gestfrotas_app/criar_abastecimento.html', {'abastecimentos': Abastecimento.objects.all()})

def editar_abastecimento(request, id):
    abastecimento = get_object_or_404(Abastecimento, id=id)
    if request.method == 'GET':
        return render(request, 'gestfrotas_app/editar_abastecimento.html', {'abastecimento': abastecimento})
    elif request.method == 'POST':
        abastecimento.veiculo_id = request.POST['veiculo_id']
        abastecimento.quantidade_litros = request.POST['quantidade_litros']
        abastecimento.custo_total = request.POST['custo_total']
        abastecimento.localizacao = request.POST['localizacao']
        abastecimento.save()
        return render(request, 'gestfrotas_app/criar_abastecimento.html', {'abastecimentos': Abastecimento.objects.all()})

#crud para empresas de manutenção##
def criar_empresa_manutencao(request):
    if request.method == 'GET':
        empresa = EmpresaManutencao.objects.all()
        return render(request, 'gestfrotas_app/criar_empresa_manutencao.html', {'empresas': empresa})
    elif request.method == 'POST':
        empresa = EmpresaManutencao.objects.create(
            nome=request.POST['nome'],
            email=request.POST['email'],
            telefone=request.POST['telefone'],
            endereco=request.POST['endereco'],
            nif=request.POST['nif'],
        )
        return render(request, 'gestfrotas_app/criar_empresa_manutencao.html', {'empresas': EmpresaManutencao.objects.all()})

def deletar_empresa(request, id):
    empresa = get_object_or_404(EmpresaManutencao, id=id)
    empresa.delete()
    return render(request, 'gestfrotas_app/criar_empresa_manutencao.html', {'empresas': EmpresaManutencao.objects.all()})

def editar_empresa(request, id):
    empresa = get_object_or_404(EmpresaManutencao, id=id)
    if request.method == 'GET':
        return render(request, 'gestfrotas_app/editar_empresa_manutencao.html', {'empresa': empresa})
    elif request.method == 'POST':
        empresa.nome = request.POST['nome']
        empresa.email = request.POST['email']
        empresa.telefone = request.POST['telefone']
        empresa.endereco = request.POST['endereco']
        empresa.nif = request.POST['nif']
        empresa.save()
        return render(request, 'gestfrotas_app/criar_empresa_manutencao.html', {'empresas': EmpresaManutencao.objects.all()})

