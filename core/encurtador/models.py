import uuid
from django.db import models

# Create your models here.


class Usuario(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.Textfield(max_length=100, null=False,
                            blanck=False, required=True)
    urls_do_usuario = models.ForeignKey(Urls, on_delete=models.CASCADE)
    data_de_criacao = models.DateField(auto_now_add=True)
    deletado = models.BooleanField(default=False)
    data_de_delete = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.nome}, é o usuário desta conta'


class Urls(models.Model):
    url_original = models.TextField(
        max_length=200, null=False, blanck=False, required=True)
    data_de_insercao = models.DateField(auto_now_add=True)
    url_encurtado = models.TextField(max_length=10, null=False, blank=False)
    data_de_atualizacao = models.DateField(auto_now=True)

    def __str__(self):
        return f'o url original é: {self.url_original}. O encurtador é:{self.url_encurtado}'
