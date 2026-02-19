from datetime import datetime

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
)
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///quickcart.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# Models
class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default="user", nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)


class Category(db.Model):
    __tablename__ = "categories"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.Text, nullable=True)
    products = db.relationship("Product", back_populates="category", cascade="all,delete")


class Product(db.Model):
    __tablename__ = "products"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    category_id = db.Column(db.Integer, db.ForeignKey("categories.id"))
    category = db.relationship("Category", back_populates="products")


# Optional order models to demonstrate relationships
class Order(db.Model):
    __tablename__ = "orders"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    status = db.Column(db.String(20), default="pending", nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", backref="orders")
    items = db.relationship("OrderItem", back_populates="order", cascade="all,delete")


class OrderItem(db.Model):
    __tablename__ = "order_items"
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("orders.id"), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    unit_price = db.Column(db.Float, nullable=False)

    order = db.relationship("Order", back_populates="items")
    product = db.relationship("Product", backref="order_items")


# Utility helpers
def current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return db.session.get(User, user_id)


def login_required(view_func):
    from functools import wraps

    @wraps(view_func)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please log in to access this page.", "warning")
            return redirect(url_for("login", next=request.path))
        return view_func(*args, **kwargs)

    return wrapped


def admin_required(view_func):
    from functools import wraps

    @wraps(view_func)
    def wrapped(*args, **kwargs):
        user = current_user()
        if not user or user.role != "admin":
            flash("You do not have permission to access this page.", "danger")
            return redirect(url_for("index"))
        return view_func(*args, **kwargs)

    return wrapped


def get_cart():
    """Return cart from session, ensuring correct structure."""
    cart = session.get("cart")
    if not isinstance(cart, dict):
        cart = {}
    return cart


def save_cart(cart):
    session["cart"] = cart
    session.modified = True


def init_db():
    """Create tables and some initial data if not present."""
    db.create_all()

    # Create default admin user if not exists
    if not User.query.filter_by(username="admin").first():
        admin = User(username="admin", email="admin@example.com", role="admin")
        admin.set_password("admin123")
        db.session.add(admin)

    # Seed categories and products if empty
    if Category.query.count() == 0:
        electronics = Category(name="Electronics", description="Gadgets and devices")
        books = Category(name="Books", description="Printed and digital books")
        clothing = Category(name="Clothing", description="Fashion and apparel")
        home = Category(name="Home & Kitchen", description="Everyday essentials")
        db.session.add_all([electronics, books, clothing, home])
        db.session.flush()

        products = [
            Product(
                name="Wireless Headphones",
                description="Comfortable over-ear wireless headphones with noise cancelling.",
                price=59.99,
                image_url="/static/img/headphones.svg",
                category=electronics,
            ),
            Product(
                name="Programming in Python",
                description="Beginner to advanced guide on Python programming.",
                price=29.99,
                image_url="/static/img/python-book.svg",
                category=books,
            ),
            Product(
                name="Casual T-Shirt",
                description="Soft cotton t-shirt available in multiple colors.",
                price=19.99,
                image_url="/static/img/tshirt.svg",
                category=clothing,
            ),
            Product(
                name="Ceramic Coffee Mug",
                description="Durable ceramic mug for hot and cold drinks.",
                price=9.99,
                image_url="/static/img/coffee-mug.svg",
                category=home,
            ),
        ]
        db.session.add_all(products)

    # Ensure sample products have local image paths even if DB already existed
    sample_images = {
        "Wireless Headphones": "/static/img/headphones.svg",
        "Programming in Python": "/static/img/python-book.svg",
        "Casual T-Shirt": "/static/img/tshirt.svg",
        "Ceramic Coffee Mug": "/static/img/coffee-mug.svg",
    }
    for name, img_path in sample_images.items():
        prod = Product.query.filter_by(name=name).first()
        if prod and (not prod.image_url or prod.image_url.startswith("http")):
            prod.image_url = img_path

    db.session.commit()


# Initialize the database once at startup (Flask 3 compatible)
with app.app_context():
    init_db()


# Routes
@app.context_processor
def inject_globals():
    return {"current_user": current_user(), "cart_item_count": sum(get_cart().values())}


@app.route("/")
def index():
    featured_products = Product.query.order_by(Product.created_at.desc()).limit(4).all()
    return render_template("home.html", featured_products=featured_products)


@app.route("/products")
def products():
    search_query = request.args.get("q", "").strip()
    category_id = request.args.get("category", type=int)

    query = Product.query
    if search_query:
        like = f"%{search_query}%"
        query = query.filter(
            db.or_(Product.name.ilike(like), Product.description.ilike(like))
        )
    if category_id:
        query = query.filter(Product.category_id == category_id)

    products_list = query.order_by(Product.created_at.desc()).all()
    categories = Category.query.order_by(Category.name).all()
    return render_template(
        "products.html",
        products=products_list,
        categories=categories,
        selected_category=category_id,
        search_query=search_query,
    )


@app.route("/products/<int:product_id>")
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template("product_detail.html", product=product)


@app.route("/cart")
@login_required
def cart():
    cart = get_cart()
    product_ids = list(cart.keys())
    products = []
    total = 0.0
    if product_ids:
        products = Product.query.filter(Product.id.in_(product_ids)).all()
        for product in products:
            qty = cart.get(str(product.id), 0)
            total += product.price * qty
    return render_template("cart.html", products=products, cart=cart, total=total)


@app.route("/cart/add/<int:product_id>", methods=["POST"])
@login_required
def add_to_cart(product_id):
    cart = get_cart()
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    save_cart(cart)
    flash("Product added to cart.", "success")
    return redirect(request.referrer or url_for("products"))


@app.route("/cart/remove/<int:product_id>", methods=["POST"])
@login_required
def remove_from_cart(product_id):
    cart = get_cart()
    key = str(product_id)
    if key in cart:
        cart.pop(key)
        save_cart(cart)
        flash("Product removed from cart.", "info")
    return redirect(url_for("cart"))


@app.route("/cart/update", methods=["POST"])
@login_required
def update_cart():
    cart = {}
    for key, value in request.form.items():
        if key.startswith("qty_"):
            product_id = key.replace("qty_", "")
            try:
                qty = int(value)
            except ValueError:
                qty = 0
            if qty > 0:
                cart[product_id] = qty
    save_cart(cart)
    flash("Cart updated.", "success")
    return redirect(url_for("cart"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        errors = []
        if not username or len(username) < 3:
            errors.append("Username must be at least 3 characters.")
        if not email or "@" not in email:
            errors.append("A valid email is required.")
        if not password or len(password) < 6:
            errors.append("Password must be at least 6 characters.")
        if password != confirm:
            errors.append("Passwords do not match.")
        if User.query.filter_by(username=username).first():
            errors.append("Username is already taken.")
        if User.query.filter_by(email=email).first():
            errors.append("Email is already registered.")

        if errors:
            for e in errors:
                flash(e, "danger")
            return render_template("register.html")

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash("Registration successful! Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email).first()

        if not user or not user.check_password(password):
            flash("Invalid email or password.", "danger")
            return render_template("login.html")

        session["user_id"] = user.id
        flash(f"Welcome back, {user.username}!", "success")

        next_page = request.args.get("next")
        return redirect(next_page or url_for("dashboard"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("index"))


@app.route("/dashboard")
@login_required
def dashboard():
    user = current_user()
    return render_template("dashboard.html", user=user)


@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    user = current_user()
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()

        errors = []
        if not username or len(username) < 3:
            errors.append("Username must be at least 3 characters.")
        if not email or "@" not in email:
            errors.append("A valid email is required.")
        if (
            User.query.filter(User.username == username, User.id != user.id).first()
            is not None
        ):
            errors.append("Username is already taken.")
        if User.query.filter(User.email == email, User.id != user.id).first() is not None:
            errors.append("Email is already registered.")

        if errors:
            for e in errors:
                flash(e, "danger")
        else:
            user.username = username
            user.email = email
            db.session.commit()
            flash("Profile updated successfully.", "success")
            return redirect(url_for("profile"))

    return render_template("profile.html", user=user)


@app.route("/profile/change-password", methods=["POST"])
@login_required
def change_password():
    user = current_user()
    current = request.form.get("current_password", "")
    new = request.form.get("new_password", "")
    confirm = request.form.get("confirm_new_password", "")

    if not user.check_password(current):
        flash("Current password is incorrect.", "danger")
        return redirect(url_for("profile"))
    if not new or len(new) < 6:
        flash("New password must be at least 6 characters.", "danger")
        return redirect(url_for("profile"))
    if new != confirm:
        flash("New passwords do not match.", "danger")
        return redirect(url_for("profile"))

    user.set_password(new)
    db.session.commit()
    flash("Password changed successfully.", "success")
    return redirect(url_for("profile"))


# Admin routes
@app.route("/admin")
@admin_required
def admin_dashboard():
    product_count = Product.query.count()
    category_count = Category.query.count()
    user_count = User.query.count()
    return render_template(
        "admin_dashboard.html",
        product_count=product_count,
        category_count=category_count,
        user_count=user_count,
    )


@app.route("/admin/products")
@admin_required
def admin_products():
    products = Product.query.order_by(Product.created_at.desc()).all()
    return render_template("admin_products.html", products=products)


@app.route("/admin/products/create", methods=["GET", "POST"])
@admin_required
def admin_create_product():
    categories = Category.query.order_by(Category.name).all()
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()
        price = request.form.get("price", "").strip()
        category_id = request.form.get("category_id", type=int)
        image_url = request.form.get("image_url", "").strip()

        errors = []
        if not name:
            errors.append("Product name is required.")
        if not description:
            errors.append("Description is required.")
        try:
            price_value = float(price)
            if price_value <= 0:
                errors.append("Price must be greater than zero.")
        except ValueError:
            errors.append("Price must be a valid number.")

        if not category_id:
            errors.append("Category is required.")

        if errors:
            for e in errors:
                flash(e, "danger")
            return render_template(
                "admin_product_form.html", categories=categories, product=None
            )

        product = Product(
            name=name,
            description=description,
            price=price_value,
            category_id=category_id,
            image_url=image_url or None,
        )
        db.session.add(product)
        db.session.commit()
        flash("Product created successfully.", "success")
        return redirect(url_for("admin_products"))

    return render_template(
        "admin_product_form.html", categories=categories, product=None
    )


@app.route("/admin/products/<int:product_id>/edit", methods=["GET", "POST"])
@admin_required
def admin_edit_product(product_id):
    product = Product.query.get_or_404(product_id)
    categories = Category.query.order_by(Category.name).all()
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()
        price = request.form.get("price", "").strip()
        category_id = request.form.get("category_id", type=int)
        image_url = request.form.get("image_url", "").strip()

        errors = []
        if not name:
            errors.append("Product name is required.")
        if not description:
            errors.append("Description is required.")
        try:
            price_value = float(price)
            if price_value <= 0:
                errors.append("Price must be greater than zero.")
        except ValueError:
            errors.append("Price must be a valid number.")

        if not category_id:
            errors.append("Category is required.")

        if errors:
            for e in errors:
                flash(e, "danger")
            return render_template(
                "admin_product_form.html",
                categories=categories,
                product=product,
            )

        product.name = name
        product.description = description
        product.price = price_value
        product.category_id = category_id
        product.image_url = image_url or None
        db.session.commit()
        flash("Product updated successfully.", "success")
        return redirect(url_for("admin_products"))

    return render_template(
        "admin_product_form.html",
        categories=categories,
        product=product,
    )


@app.route("/admin/products/<int:product_id>/delete", methods=["POST"])
@admin_required
def admin_delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    flash("Product deleted successfully.", "info")
    return redirect(url_for("admin_products"))


@app.route("/admin/categories")
@admin_required
def admin_categories():
    categories = Category.query.order_by(Category.name).all()
    return render_template("admin_categories.html", categories=categories)


@app.route("/admin/categories/create", methods=["GET", "POST"])
@admin_required
def admin_create_category():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()

        errors = []
        if not name:
            errors.append("Category name is required.")
        if Category.query.filter_by(name=name).first():
            errors.append("Category name must be unique.")

        if errors:
            for e in errors:
                flash(e, "danger")
            return render_template("admin_category_form.html", category=None)

        category = Category(name=name, description=description or None)
        db.session.add(category)
        db.session.commit()
        flash("Category created successfully.", "success")
        return redirect(url_for("admin_categories"))

    return render_template("admin_category_form.html", category=None)


@app.route("/admin/categories/<int:category_id>/edit", methods=["GET", "POST"])
@admin_required
def admin_edit_category(category_id):
    category = Category.query.get_or_404(category_id)
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()

        errors = []
        if not name:
            errors.append("Category name is required.")
        if (
            Category.query.filter(Category.name == name, Category.id != category.id).first()
            is not None
        ):
            errors.append("Category name must be unique.")

        if errors:
            for e in errors:
                flash(e, "danger")
            return render_template("admin_category_form.html", category=category)

        category.name = name
        category.description = description or None
        db.session.commit()
        flash("Category updated successfully.", "success")
        return redirect(url_for("admin_categories"))

    return render_template("admin_category_form.html", category=category)


@app.route("/admin/categories/<int:category_id>/delete", methods=["POST"])
@admin_required
def admin_delete_category(category_id):
    category = Category.query.get_or_404(category_id)
    db.session.delete(category)
    db.session.commit()
    flash("Category deleted successfully.", "info")
    return redirect(url_for("admin_categories"))


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("All fields are required.", "danger")
        else:
            # In a real app you would send an email here.
            flash("Thank you for contacting us! We will get back to you soon.", "success")
            return redirect(url_for("contact"))

    return render_template("contact.html")


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)

