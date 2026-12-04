# 🛎️ Commerce — Django Auction Site

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Django](https://img.shields.io/badge/Django-5.2-green)
![Bootstrap](https://img.shields.io/badge/Bootstrap-4.4.1-purple)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)

An eBay-style auction website built with Django, based on the CS50 Web (CS50W) Commerce project. Registered users can create auction listings, place bids, comment on listings, save items to a personal watchlist, and browse by category. A listing's owner can close the auction, at which point the highest bidder is shown as the winner.

> This is a learning project. It is not a real marketplace — there are no payments, shipping, or real-money transactions.

---

## ✨ Features

- **Authentication** — Register, log in, and log out with a custom Django user model. Registration checks that the two passwords match and that the username is not already taken, and logs the new user in automatically.
- **Active listings** — The home page lists every currently active listing with its title, description, and starting (base) price.
- **Create a listing** — Signed-in users create a listing with a title, description, starting price, and an optional category.
- **Bidding** — Place a bid on a listing page. A bid is only accepted if it is strictly higher than the starting price (when there are no bids yet) or higher than the current highest bid; otherwise an error is shown on the page.
- **Listing page** — Shows the current highest bid (or "No bids yet"), the total number of bids, comments, and — once the auction is closed — the winner.
- **Watchlist** — Add or remove any listing from your personal watchlist with one click, and view all saved listings on the My Watchlist page.
- **Categories** — Browse all categories and see the active listings in each one. Categories are managed in Django admin (see Getting Started).
- **Close an auction** — The listing's owner can close their own auction. The highest bidder at that point is displayed as the winner.
- **Comments** — Signed-in users can comment on a listing; comments appear on the listing page with the commenter's username.
- **Django admin** — `Listing`, `Bid`, `Comment`, and `Category` are registered in the admin panel.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.11, Django 5.2 |
| Database | SQLite (`db.sqlite3`, created by migrations — not shipped with the repo) |
| Frontend | Django templates, Bootstrap 4.4.1 (CDN), plain CSS — no JavaScript framework and no build step |
| Dependencies | No third-party Python packages — Django only |

> Note on versions: `settings.py` was generated from an older Django template, but the migrations in this repo were generated with Django 5.2.11. There is no `requirements.txt` yet, so the Django version is not pinned (see Roadmap).

---

## 📁 Project Structure

```
Commerce/
├── manage.py
├── commerce/                  # Django project
│   ├── settings.py
│   ├── urls.py                # mounts the auctions app at the site root
│   ├── asgi.py
│   └── wsgi.py
└── auctions/                  # Django app
    ├── models.py              # User, Category, Listing, Bid, Comment
    ├── views.py
    ├── urls.py
    ├── forms.py               # ListingForm, CommentForm
    ├── admin.py               # registers Listing, Bid, Comment, Category
    ├── migrations/
    │   ├── 0001_initial.py            # User, Listing, Bid
    │   ├── 0002_comment.py            # Comment
    │   └── 0003_category_listing_category.py
    ├── static/auctions/
    │   └── styles.css
    └── templates/auctions/
        ├── layout.html
        ├── index.html         # Active Listings
        ├── listing.html       # listing detail, bidding, comments
        ├── create_listing.html
        ├── watchlist.html
        ├── categories.html
        ├── category.html
        ├── login.html
        └── register.html
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- pip

### Installation

```bash
git clone https://github.com/negin-srv/Commerce.git
cd Commerce

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install Django

python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser, register an account, and create your first listing.

### Adding categories (optional, via admin)

There is no in-app page for creating categories, so add them through Django admin:

```bash
python manage.py createsuperuser
python manage.py runserver
# open http://127.0.0.1:8000/admin/ and add Category entries
```

Until at least one category exists, the Categories page is empty and listings have no category to choose from.

---

## 📖 Usage

1. **Register** an account (or log in).
2. **Create Listing** from the navigation bar: title, description, starting price, and category.
3. Open any listing from **Active Listings** to see its current price and bid count.
4. **Place a bid** — it must be higher than the current highest bid (or than the starting price if yours is the first bid).
5. Use the watchlist link on a listing to save it, then find it later under **My Watchlist**.
6. **Comment** on listings from the listing page.
7. If you own a listing, use **Close Auction** on its page to end it — the highest bidder is then shown as the winner.

---

## 🗃️ Data Models

All models live in `auctions/models.py`.

### `User` (extends `AbstractUser`)

| Field | Type | Notes |
|---|---|---|
| `watchlist` | ManyToMany → `Listing` | The user's saved listings (`blank=True`) |

All other fields are Django's built-in user fields.

### `Category`

| Field | Type |
|---|---|
| `name` | CharField (max 50) |

### `Listing`

| Field | Type | Notes |
|---|---|---|
| `title` | CharField (max 100) | |
| `description` | TextField | |
| `bid_base` | DecimalField (20, 2) | Starting price |
| `owner` | ForeignKey → `User` | `on_delete=CASCADE` |
| `active` | BooleanField | Defaults to `True`; set to `False` when the owner closes the auction |
| `category` | ForeignKey → `Category` | Optional (`null=True, blank=True`), `on_delete=SET_NULL` |

There is deliberately no stored "current price" or "winner" field: the highest bid is computed from the listing's `Bid` records, and the winner is the highest bidder once `active` is `False`.

### `Bid`

| Field | Type | Notes |
|---|---|---|
| `suggested_price` | DecimalField (20, 2) | The bid amount |
| `user` | ForeignKey → `User` | `on_delete=CASCADE` |
| `listing` | ForeignKey → `Listing` | `on_delete=CASCADE` |
| `timeofcreated` | DateTimeField | `auto_now_add=True` |

### `Comment`

| Field | Type | Notes |
|---|---|---|
| `user` | ForeignKey → `User` | `on_delete=CASCADE` |
| `listing` | ForeignKey → `Listing` | `on_delete=CASCADE` |
| `content` | TextField | |
| `created_at` | DateTimeField | `auto_now_add=True` |

---

## 🛣️ Routes

| Route | View | Description |
|---|---|---|
| `""` | `index` | Active listings |
| `login` / `logout` / `register` | `login_view` / `logout_view` / `register` | Authentication |
| `create/` | `create_listing` | Create a new listing |
| `<listing_id>` | `listing` | Listing detail page |
| `<listing_id>/bid` | `bid` | Place a bid (POST) |
| `<listing_id>/watchlist` | `watchlist` | Toggle watchlist |
| `watchlist` | `watchlist_page` | My Watchlist |
| `<listing_id>/close` | `close_auction` | Close an auction (owner only) |
| `<listing_id>/comment` | `comment` | Add a comment (POST) |
| `categories/` | `categories` | All categories |
| `category/<category_id>/` | `category` | Active listings in a category |
| `admin/` | Django admin | Manage listings, bids, comments, categories |

---

## ⚠️ Configuration & Security Notes

This project ships with development settings. Before deploying anywhere public:

- `DEBUG = True` is set in `commerce/settings.py` — turn it off for production.
- `SECRET_KEY` is hardcoded in `settings.py` — rotate it and load it from an environment variable instead.
- `ALLOWED_HOSTS = []` is empty — set it for your deployment host.

---

## 🚧 Limitations & Roadmap

Current limitations, as implemented:

- No listing images — listings are text-only (no image URL field).
- No `requirements.txt` and no tests yet; the Django version is unpinned.
- Categories can only be created in Django admin.
- Closed listings no longer appear on the home or category pages (both show active listings only), and there is no "my listings" or "won auctions" page.
- No search, sorting, pagination, or listing edit/delete.
- Some pages (`listing`, `watchlist`, `categories`, `category`) do not extend the shared layout, so their navigation and styling are plainer than the rest.

Roadmap ideas:

- [ ] Add `requirements.txt` and pin the Django version
- [ ] Add an optional image URL to listings
- [ ] Add tests
- [ ] Unify all templates under `layout.html`
- [ ] Add search and a "won auctions" page
- [ ] Move `SECRET_KEY` to an environment variable and add production settings

---

## 🙏 Acknowledgements

Based on the Commerce project from Harvard's [CS50 Web Programming with Python and JavaScript](https://cs50.harvard.edu/web/) (CS50W).

## 👤 Author

GitHub: [@negin-srv](https://github.com/negin-srv)
