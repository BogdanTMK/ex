from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoryForm
from .models import Category


def category_list(request):
    return render(request, "categories/category_list.html", {"categories": Category.objects.all()})


def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    return render(request, "categories/category_detail.html", {"category": category})


def category_create(request):
    form = CategoryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        category = form.save()
        return redirect("category_detail", pk=category.pk)
    return render(request, "categories/category_form.html", {"form": form})


def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("category_detail", pk=category.pk)
    return render(request, "categories/category_form.html", {"form": form, "category": category})


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        category.delete()
        return redirect("category_list")
    return render(request, "categories/category_confirm_delete.html", {"category": category})