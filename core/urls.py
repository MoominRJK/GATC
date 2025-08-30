from django import urls
from django.urls import path
from .views import (
    ItemDetailView,
    HomeView,
    WantToGoSummaryView,
    add_to_want_to_go,
    remove_from_want_to_go,
    remove_single_item_from_want_to_go,
    AttractionView,
    RestaurantView,
    ShoppingView,
    NewsView,
    RegionView,
    TypeView,
    show_hotel,
    show_homestay,
    show_aandd,
    show_transport,
    show_travel_info,
    show_index,
    AdvSearchView,
)

app_name = "core"

urlpatterns = [
    path("", show_index, name="home"),
    path("all/", HomeView.as_view(), name='home'),
    path("my-want-to-go/", WantToGoSummaryView.as_view(), name="my-want-to-go"),
    path("place/<slug>/", ItemDetailView.as_view(), name="place"),
    path("add-to-want-to-go/<slug>/", add_to_want_to_go, name="add-to-want-to-go"),
    path("remove-from-want-to-go/<slug>/",
         remove_from_want_to_go, name="remove-from-want-to-go"),
    path(
        "remove-item-from-want-to-go/<slug>/",
        remove_single_item_from_want_to_go,
        name="remove-single-item-from-want-to-go",
    ),
    path("attraction/", AttractionView.as_view(), name="attraction"),
    path("restaurant/", RestaurantView.as_view(), name="restaurant"),
    path("shopping/", ShoppingView.as_view(), name="shopping"),
    path("news/", NewsView.as_view(), name="news"),
    path("region/<str:region_id>", RegionView.as_view(), name="region"),
    path("type/<str:type_id>", TypeView.as_view(), name="type"),
    path("hotel/", show_hotel, name="hotel"),
    path("homestay/", show_homestay, name="hoestay"),
    path("arrival/", show_aandd, name="arrival"),
    path("transport/", show_transport, name="transport"),
    path("travel_info/", show_travel_info, name="travel_info"),
    path("find/", AdvSearchView.as_view(), name='advanced-search'),


]
