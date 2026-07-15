from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views import generic

from newsroom.forms import (
    NewspaperForm,
    RedactorCreationForm,
    RedactorUpdateForm,
    TopicForm,
)
from newsroom.models import Newspaper, Redactor, Topic


class IndexView(generic.TemplateView):
    template_name = "newsroom/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["num_newspapers"] = Newspaper.objects.count()
        context["num_redactors"] = Redactor.objects.count()
        context["num_topics"] = Topic.objects.count()
        context["latest_newspapers"] = (
            Newspaper.objects
            .select_related("topic")
            .order_by("-published_date")[:5]
        )
        return context


class NewspaperListView(generic.ListView):
    model = Newspaper
    template_name = "newsroom/newspaper_list.html"
    context_object_name = "newspaper_list"
    paginate_by = 10

    def get_queryset(self):
        queryset = (
            Newspaper.objects
            .select_related("topic")
            .prefetch_related("publishers")
        )

        title = self.request.GET.get("title")

        if title:
            queryset = queryset.filter(title__icontains=title)

        return queryset


class NewspaperDetailView(generic.DetailView):
    model = Newspaper
    template_name = "newsroom/newspaper_detail.html"
    context_object_name = "newspaper"

    def get_queryset(self):
        return (
            Newspaper.objects
            .select_related("topic")
            .prefetch_related("publishers")
        )


class NewspaperCreateView(
    LoginRequiredMixin,
    generic.CreateView,
):
    model = Newspaper
    form_class = NewspaperForm
    template_name = "newsroom/newspaper_form.html"


class NewspaperUpdateView(
    LoginRequiredMixin,
    generic.UpdateView,
):
    model = Newspaper
    form_class = NewspaperForm
    template_name = "newsroom/newspaper_form.html"


class NewspaperDeleteView(
    LoginRequiredMixin,
    generic.DeleteView,
):
    model = Newspaper
    template_name = "newsroom/newspaper_confirm_delete.html"
    success_url = reverse_lazy("newsroom:newspaper-list")


class TopicListView(generic.ListView):
    model = Topic
    template_name = "newsroom/topic_list.html"
    context_object_name = "topic_list"
    paginate_by = 10

    def get_queryset(self):
        return Topic.objects.prefetch_related("newspapers")


class TopicDetailView(generic.DetailView):
    model = Topic
    template_name = "newsroom/topic_detail.html"
    context_object_name = "topic"

    def get_queryset(self):
        return Topic.objects.prefetch_related(
            "newspapers__publishers"
        )


class TopicCreateView(
    LoginRequiredMixin,
    generic.CreateView,
):
    model = Topic
    form_class = TopicForm
    template_name = "newsroom/topic_form.html"
    success_url = reverse_lazy("newsroom:topic-list")


class TopicUpdateView(
    LoginRequiredMixin,
    generic.UpdateView,
):
    model = Topic
    form_class = TopicForm
    template_name = "newsroom/topic_form.html"
    success_url = reverse_lazy("newsroom:topic-list")


class TopicDeleteView(
    LoginRequiredMixin,
    generic.DeleteView,
):
    model = Topic
    template_name = "newsroom/topic_confirm_delete.html"
    success_url = reverse_lazy("newsroom:topic-list")


class RedactorListView(generic.ListView):
    model = Redactor
    template_name = "newsroom/redactor_list.html"
    context_object_name = "redactor_list"
    paginate_by = 10

    def get_queryset(self):
        queryset = Redactor.objects.prefetch_related(
            "newspapers__topic"
        )

        username = self.request.GET.get("username")

        if username:
            queryset = queryset.filter(
                username__icontains=username
            )

        return queryset


class RedactorDetailView(generic.DetailView):
    model = Redactor
    template_name = "newsroom/redactor_detail.html"
    context_object_name = "redactor"

    def get_queryset(self):
        return Redactor.objects.prefetch_related(
            "newspapers__topic"
        )


class RedactorCreateView(
    LoginRequiredMixin,
    generic.CreateView,
):
    model = Redactor
    form_class = RedactorCreationForm
    template_name = "newsroom/redactor_form.html"


class RedactorUpdateView(
    LoginRequiredMixin,
    generic.UpdateView,
):
    model = Redactor
    form_class = RedactorUpdateForm
    template_name = "newsroom/redactor_form.html"


class RedactorDeleteView(
    LoginRequiredMixin,
    generic.DeleteView,
):
    model = Redactor
    template_name = "newsroom/redactor_confirm_delete.html"
    success_url = reverse_lazy("newsroom:redactor-list")
