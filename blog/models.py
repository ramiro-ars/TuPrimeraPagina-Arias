from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=60)
    email = models.EmailField()

    def __str__(self):
        return self.nombre


class Categoria(models.Model):
    nombre = models.CharField(max_length=40)

    def __str__(self):
        return self.nombre


class Post(models.Model):
    titulo = models.CharField(max_length=80)
    subtitulo = models.CharField(max_length=120, blank=True)
    contenido = models.TextField()
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    imagen = models.ImageField(upload_to='posts/', blank=True, null=True)
    codigo = models.IntegerField(unique=True, blank=True, null=True)
    fecha = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.titulo


