from django.db import models

class Estado(models.Model):
    sigla_estado = models.CharField(max_length=2)

    def __str__(self):
        return self.sigla_estado 

class Curso(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome 

class Aluno(models.Model):
    nome_completo = models.CharField(max_length=150)
    data_nascimento = models.DateField()
    cpf = models.CharField(max_length=11, unique=True)
    rg = models.CharField(max_length=20, unique=True)
    sexo = models.CharField(max_length=1, choices=[('M','Masculino'),('F','Feminino')])
    email = models.EmailField()
    telefone = models.CharField(max_length=15)
    telefone_emergencia = models.CharField(max_length=15, blank=True, null=True)
    cep = models.CharField(max_length=8)
    endereco = models.CharField(max_length=200)
    numero = models.CharField(max_length=10)
    complemento = models.CharField(max_length=100, blank=True, null=True)
    bairro = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    estado = models.ForeignKey(Estado, on_delete=models.PROTECT)
    curso = models.ForeignKey(Curso, on_delete=models.PROTECT)
    matricula = models.CharField(max_length=20, unique=True)
    serie = models.CharField(max_length=50, choices=[('1','1'),('2','2'),('3','3'),('4','4')])
    turno = models.CharField(max_length=20, choices=[('Matutino','Matutino'),('Vespertino','Vespertino'),('Noturno','Noturno')])
    observacoes = models.TextField(blank=True, null=True)
