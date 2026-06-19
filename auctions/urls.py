from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("<int:listing_id>", views.listing, name="listing"),
    path("register", views.register, name="register"),
    path("<int:listing_id>/watchlist",views.watchlist, name="watchlist"),
    path("watchlist",views.watchlist_page,name="watchlist_page"),
    path("<int:listing_id>/close", views.close_auction, name="close_auction"),
    path("create/", views.create_listing, name="create_listing"),
    path("<int:listing_id>/bid", views.bid, name="bid"),
    path("categories/", views.categories, name="categories"),
    path("category/<int:category_id>/", views.category, name="category"),
    path("<int:listing_id>/comment", views.comment, name="comment")]