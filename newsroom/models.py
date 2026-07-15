from django.contrib.auth.models import AbstractUser
from django.db import models
from django.urls import reverse


class Topic(models.Model):
    name = models.CharField(max_length=255, unique=True)

    class Meta:
        ordering = ("name",)

    def __str__(self) -> str:
        return self.name


class Redactor(AbstractUser):
    years_of_experience = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "redactor"
        verbose_name_plural = "redactors"
        ordering = ("username",)

    def __str__(self) -> str:
        full_name = self.get_full_name()

        if full_name:
            return f"{self.username} ({full_name})"

        return self.username

    def get_absolute_url(self) -> str:
        return reverse(
            "newsroom:redactor-detail",
            kwargs={"pk": self.pk},
        )


class Newspaper(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    published_date = models.DateField()
    topic = models.ForeignKey(
        Topic,
        on_delete=models.PROTECT,
        related_name="newspapers",
    )
    publishers = models.ManyToManyField(
        Redactor,
        related_name="newspapers",
    )

    class Meta:
        ordering = ("-published_date", "title")

    def __str__(self) -> str:
        return self.title

    def get_absolute_url(self) -> str:
        return reverse(
            "newsroom:newspaper-detail",
            kwargs={"pk": self.pk},
        )
