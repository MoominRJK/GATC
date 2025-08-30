import random
import string
from unicodedata import category
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import ObjectDoesNotExist
from django.shortcuts import redirect
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.views.generic import ListView, DetailView, View

from .models import (
    Item,
    Press,
    WantToGoItem,
    WantToGo,
)


def create_ref_code():
    return "".join(random.choices(string.ascii_lowercase + string.digits, k=20))


def is_valid_form(values):
    valid = True
    for field in values:
        if field == "":
            valid = False
    return valid


def show_hotel(request):
    context = {
        'Items': None
    }
    return render(request, "hotel.html", context)


def show_homestay(request):
    context = {
        'Items': None
    }
    return render(request, "homestay.html", context)


class RegionView(ListView):
    model = Item
    paginate_by = 12
    template_name = "home.html"

    def get_queryset(self, *args, **kwargs):
        query = self.kwargs['region_id']
        qs = super().get_queryset(*args, **kwargs)
        if query:
            return qs.filter(region__icontains=query)
        return qs


class TypeView(ListView):
    model = Item
    paginate_by = 12
    template_name = "home.html"

    def get_queryset(self, *args, **kwargs):
        qs = super().get_queryset(*args, **kwargs)
        query = self.kwargs['type_id']
        if query:
            return qs.filter(type__icontains=query)
        return qs


class HomeView(ListView):
    model = Item
    paginate_by = 12
    template_name = "home.html"

    def get_queryset(self, *args, **kwargs):
        qs = super().get_queryset(*args, **kwargs)
        query = self.request.GET.get("q")
        if query:
            multiple_q = Q(Q(title__icontains=query) |
                           Q(description__icontains=query))
            return qs.filter(multiple_q)
        return qs


class RestaurantView(ListView):
    model = Item
    paginate_by = 10
    template_name = "home.html"

    def get_queryset(self, *args, **kwargs):
        qs = super().get_queryset(*args, **kwargs)
        return qs.filter(category="F")


class ShoppingView(ListView):
    model = Item
    paginate_by = 10
    template_name = "home.html"

    def get_queryset(self, *args, **kwargs):
        qs = super().get_queryset(*args, **kwargs)
        return qs.filter(category="S")


class AttractionView(ListView):
    model = Item
    paginate_by = 10
    template_name = "home.html"

    def get_queryset(self, *args, **kwargs):
        qs = super().get_queryset(*args, **kwargs)
        return qs.filter(category="A")


class WantToGoSummaryView(LoginRequiredMixin, View):
    def get(self, *args, **kwargs):
        try:
            wanttogo = WantToGo.objects.get(user=self.request.user)
            context = {"object": wanttogo}
            return render(self.request, "my_want_to_go.html", context)
        except ObjectDoesNotExist:
            messages.warning(self.request, "You do not have any want to go")
            return redirect("/")


class ItemDetailView(DetailView):
    model = Item
    template_name = "place.html"

    def get_object(self, queryset=None):
        detail_item = Item.objects.get(slug=self.kwargs.get("slug"))
        # add views count
        detail_item.views += 1
        detail_item.save()
        return detail_item

    def get(self, *args, **kwargs):
        try:
            detail_item = Item.objects.get(slug=self.kwargs.get("slug"))
            # add views count
            detail_item.views += 1
            detail_item.save()

            top_records = Item.objects.filter(
                category__icontains=detail_item.category).order_by('-likes')[:3]

            context = {
                'object': detail_item,
                'object_list': top_records
            }
            return render(self.request, 'place.html', context)
        except ObjectDoesNotExist:
            messages.warning(self.request, "No Item at this time.")
            return redirect("/")


class NewsView(View):
    def get(self, *args, **kwargs):
        try:
            newsList = Press.objects.all()
            context = {
                'object': newsList
            }
            return render(self.request, 'news.html', context)
        except ObjectDoesNotExist:
            messages.warning(self.request, "No news at this time.")
            return redirect("/")


@login_required
def add_to_want_to_go(request, slug):
    item = get_object_or_404(Item, slug=slug)
    wanttogo_item, created = WantToGoItem.objects.get_or_create(
        item=item, user=request.user
    )
    # Update likes count
    item.likes += 1
    item.save()

    wanttogo_qs = WantToGo.objects.filter(user=request.user)
    if wanttogo_qs.exists():
        wanttogo = wanttogo_qs[0]
        # check if the item exists
        if wanttogo.items.filter(item__slug=item.slug).exists():
            messages.info(request, "This item was added to your want to go.")
            return redirect("core:my-want-to-go")
        else:
            wanttogo.items.add(wanttogo_item)
            messages.info(request, "This item was added to your want to go.")
            return redirect("core:my-want-to-go")
    else:
        wanttogo = WantToGo.objects.create(
            user=request.user)
        wanttogo.items.add(wanttogo_item)
        messages.info(request, "This item was added to your want to go.")
        return redirect("core:my-want-to-go")


@login_required
def remove_from_want_to_go(request, slug):
    item = get_object_or_404(Item, slug=slug)
    wanttogo_qs = WantToGo.objects.filter(user=request.user)
    if wanttogo_qs.exists():
        wanttogo = wanttogo_qs[0]
        # check if the item exists
        if wanttogo.items.filter(item__slug=item.slug).exists():
            wanttogo_item = WantToGoItem.objects.filter(
                item=item, user=request.user
            )[0]
            wanttogo.items.remove(wanttogo_item)
            wanttogo_item.delete()
            messages.info(
                request, "This item was removed from your want to go.")
            return redirect("core:my-want-to-go")
        else:
            messages.info(request, "This item was not in your want to go")
            return redirect("core:place", slug=slug)
    else:
        messages.info(request, "You do not have  want to go")
        return redirect("core:place", slug=slug)


@login_required
def remove_single_item_from_want_to_go(request, slug):
    item = get_object_or_404(Item, slug=slug)
    wanttogo_qs = WantToGo.objects.filter(user=request.user)
    if wanttogo_qs.exists():
        wanttogo = wanttogo_qs[0]
        # check if the item exists
        if wanttogo.items.filter(item__slug=item.slug).exists():
            wanttogo_item = WantToGoItem.objects.filter(
                item=item, user=request.user
            )[0]

            wanttogo.items.remove(wanttogo_item)
            messages.info(request, "This item was removed.")
            return redirect("core:my-want-to-go")
        else:
            messages.info(request, "This item was not in your want to go")
            return redirect("core:place", slug=slug)
    else:
        messages.info(request, "You do not have a want to go")
        return redirect("core:place", slug=slug)


def show_aandd(request):
    context = {
        'Items': None
    }
    return render(request, "aandd.html", context)


def show_travel_info(request):
    context = {
        'Items': None
    }
    return render(request, "travel_info.html", context)


def show_transport(request):
    context = {
        'Items': None
    }
    return render(request, "transport.html", context)


def show_index(request):
    context = {
        'Items': None
    }
    return render(request, "index.html", context)


def is_valid_queryparam(param):
    return param != '' and param is not None


class AdvSearchView(ListView):
    model = Item
    paginate_by = 12
    template_name = "home.html"

    def get_queryset(self, *args, **kwargs):
        qs = super().get_queryset(*args, **kwargs)
        param_region = self.request.GET.get("region")
        param_cat = self.request.GET.get("cat")
        param_type = self.request.GET.get("type")
        param_rating = self.request.GET.get("rating")
        param_likes = self.request.GET.get("likes")
        param_views = self.request.GET.get("views")

        query = self.request.GET.get("q")
        if query:
            multiple_q = Q(Q(title__icontains=query) |
                           Q(description__icontains=query))
            return qs.filter(multiple_q)

        if is_valid_queryparam(param_region) and param_region != 'G':
            qs = qs.filter(region__icontains=param_region)

        if is_valid_queryparam(param_cat) and param_cat != 'G':
            qs = qs.filter(category__icontains=param_cat)

        if is_valid_queryparam(param_type) and param_type != 'G':
            qs = qs.filter(type__icontains=param_type)

        if is_valid_queryparam(param_rating) and param_rating != 0:
            qs = qs.filter(rating__gte=param_rating)

        if is_valid_queryparam(param_likes) and param_likes != 0:
            qs = qs.filter(likes__gte=param_likes)

        if is_valid_queryparam(param_views and param_views != 0):
            qs = qs.filter(views__gte=param_views)

        if qs.exists():
            return qs
        else:
            messages.warning(
                self.request, "There is no result from your search. Please relax the selection and try again.")
            return qs
