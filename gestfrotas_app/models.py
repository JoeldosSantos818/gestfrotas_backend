from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.conf import settings




class User(AbstractUser):
    telefone = models.IntegerField(max_length=9)
    morada = models.CharField(max_length=30)
    gabinete = models.CharField(max_length=20)
    rota = models.ForeignKey("Rota", on_delete=models.SET_NULL, null=True, blank=True)
   
    def __str__(self):
        return self.username

class Motorista(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nun_carta_conducao = models.CharField(max_length=20, unique=True)
    categoria_carta = models.CharField(
        default="Ligeiro",
        max_length=20,
         choices=[
            ("Ligeiro", "Ligeiro"),
            ("Profissional", "Profissional"),
            ("Pesado", "Pesado"),
        ]
    )
   
    def __str__(self):
        return self.user.username.capitalize()


class Veiculo(models.Model):
    matricula = models.CharField(max_length=20, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    ano = models.IntegerField()
    data_aquisicao = models.DateField(default=timezone.now)
    quilometragem = models.PositiveIntegerField()
    chassi = models.CharField(max_length=17, unique=True)
    numero_motor = models.CharField(max_length=50, unique=True)
    rota = models.OneToOneField("Rota", on_delete=models.SET_NULL)
    categoria = models.CharField(
        max_length=20,
        choices=[
            ("Ligeiro", "Ligeiro"),
            ("Profissional", "Profissional"),
            ("Pesado", "Pesado"),
        ]
    )

    combustivel = models.CharField(
        max_length=20,
        choices=[
            ("Gasolina", "Gasolina"),
            ("Diesel", "Diesel"),
            ("Eletrico", "Eletrico"),
        ]
    )
    servico = models.CharField(
        max_length=50,
        default="Apoio aos Gabinetes",
        choices=[
            ("Apoio aos Gabinetes", "Apoio aos Gabinetes"),
            ("Atribuidos", "Atribuidos"),
            ("Tranportes de Funcionários", "Tranportes de Funcionários"),
        ]
    )

    motorista = models.OneToOneField("Motorista", on_delete=models.SET_NULL)

   
    def __str__(self):
        return f"{self.matricula.upper()} - {self.marca.upper()} {self.modelo.capitalize()}"


class Rota(models.Model):
    origem = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    distancia_km = models.DecimalField(max_digits=7, decimal_places=4, help_text="Distância em quilômetros")
    tempo_estimado = models.DurationField()

    def __str__(self):
        return f"{self.origem.capitalize()} → {self.destino.capitalize()}"


class EmpresaManutencao(models.Model):
    nome = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=20, unique=True)
    endereco = models.CharField(max_length=200)
    nif = models.CharField(max_length=50, unique=True)  # Número de identificação fiscal

    def __str__(self):
        return self.nome


class Manutencao(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE)
    empresa = models.OneToOneField(EmpresaManutencao, on_delete=models.SET_NULL, null=True, blank=True)
    descricao = models.TextField()
    custo = models.DecimalField(max_digits=10, decimal_places=2)
    data_inicio = models.DateField()
    data_fim = models.DateField(null=True, blank=True)
    status = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        choices=[
            ("Pendente", "Pendente"),
            ("Em Progresso", "Em Progresso"),
            ("Concluída", "Concluída"),
        ]
    )

    def __str__(self):
        return f"Manutenção {self.veiculo.matricula} - {self.data_inicio}"

class Abastecimento(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE)
    data_abastecimento = models.DateTimeField(auto_now_add=True)
    quantidade_litros = models.DecimalField(max_digits=7, decimal_places=3)
    custo_total = models.DecimalField(max_digits=10, decimal_places=2)
    localizacao = models.CharField(max_length=200)

    def __str__(self):
        return f"Abastecimento {self.veiculo.matricula} - {self.data_abastecimento.strftime('%Y-%m-%d %H:%M')}"
    
class Metrica(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE)
    data_registro = models.DateTimeField(auto_now_add=True)
    velocidade_media_kmh = models.DecimalField(max_digits=5, decimal_places=2)
    consumo_medio_l_100km = models.DecimalField(max_digits=5, decimal_places=2)
    distancia_percorrida_km = models.DecimalField(max_digits=7, decimal_places=3)

    def __str__(self):
        return f"Métrica {self.veiculo.matricula} - {self.data_registro.strftime('%Y-%m-%d %H:%M')}"

