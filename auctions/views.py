from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render,redirect
from django.urls import reverse
from .models import User,Listing, Bid,Category,Comment
from .forms import ListingForm,CommentForm


def create_listing(request):
    if request.method == "POST":
        form = ListingForm(request.POST)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.owner = request.user
            listing.save()
            return redirect("index")
    else:
        form = ListingForm()

    return render(request, "auctions/create_listing.html", {
        "form": form
    })


def index(request):
    listings = Listing.objects.filter(active=True)
    return render(request, "auctions/index.html", {
        "listings": listings
    })


def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")


def listing(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    in_watchlist = listing in request.user.watchlist.all()
    bids = Bid.objects.filter(listing=listing)
    max_bid = bids.order_by("-suggested_price").first()
    comments = Comment.objects.filter(listing=listing)
    
    winner = None
    if not listing.active and max_bid:
        winner = max_bid.user

    if request.method == "POST":
        if "comment" in request.POST:
            form = CommentForm(request.POST)
            if form.is_valid():
                c = form.save(commit=False)
                c.user = request.user
                c.listing = listing
                c.save()
                return redirect("listing", listing_id=listing.id)
    comment_form = CommentForm()

    return render(request, "auctions/listing.html", {
    "listing": listing,
    "in_watchlist": in_watchlist,
    "bids": bids,
    "max_bid": max_bid,
    "winner": winner,
    "comments": comments,
    "comment_form": comment_form,
})


def bid(request, listing_id):
    print("BID VIEW CALLED")
    listing = Listing.objects.get(id=listing_id)
    bids = Bid.objects.filter(listing=listing)
    max_bid = bids.order_by("-suggested_price").first()

    error = None

    if request.method == "POST":
        try:
            suggested_price = float(request.POST["price"])
        except:
            error = "Invalid price"

        if not error:
            if max_bid is None:
                valid = suggested_price > listing.bid_base
            else:
                valid = suggested_price > max_bid.suggested_price

            if valid:
                Bid.objects.create(
                    suggested_price=suggested_price,
                    user=request.user,
                    listing=listing
                )
                return redirect("listing", listing_id=listing.id)
            else:
                error = "Your bid is too low"

    return render(request, "auctions/listing.html", {
        "listing": listing,
        "bids": bids,
        "max_bid": max_bid,
        "error": error
    })

        

def watchlist(request,listing_id):
    listing = Listing.objects.get(id=listing_id)
    if listing in request.user.watchlist.all() :
        request.user.watchlist.remove(listing)
    else:
        request.user.watchlist.add(listing)

    return redirect("listing", listing_id=listing.id)


def watchlist_page (request):
    listings = request.user.watchlist.all()
    return render(request,"auctions/watchlist.html",{
        "listings" : listings
    })

def close_auction(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    if request.user != listing.owner:
        return HttpResponse("Not allowed")

    listing.active = False
    listing.save()
    return redirect("listing", listing_id=listing.id)


def categories(request):
    all_categories = Category.objects.all()
    return render(request, "auctions/categories.html", {
        "categories": all_categories
    })

def category(request, category_id):
    category = Category.objects.get(id=category_id)
    listings = Listing.objects.filter(category=category, active=True)

    print("LISTINGS IN VIEW:", listings)    

    return render(request, "auctions/category.html", {
    "category": category,
    "listings": listings
})

def comment(request, listing_id):
    listing = Listing.objects.get(id=listing_id)

    if request.method == "POST":
        content = request.POST["content"]

        Comment.objects.create(
            user=request.user,
            listing=listing,
            content=content
        )

    return redirect("listing", listing_id=listing.id)
