## QuickCart – E‑Commerce Product Catalog

QuickCart is a small e‑commerce product catalog web application built with **Flask**, **Flask‑SQLAlchemy**, **Bootstrap 5**, and **jQuery**.  
It includes user registration/login, a shopping cart, an admin panel for products and categories, and a responsive UI.

### Features

- **User accounts**: Registration, login, logout, profile update, change password.
- **Product catalog**: Browse products, view details, search and filter by category.
- **Shopping cart**: Add items to cart, update quantities, remove items.
- **Admin panel**: Manage products and categories (CRUD) with protected admin routes.
- **Responsive design**: Bootstrap layout, mobile‑friendly pages.
- **Validation**: Client‑side (HTML5 + jQuery) and server‑side validation for forms.

### Technology Stack

- Python 3.x, Flask, Flask‑SQLAlchemy
- SQLite (default development database)
- HTML5, CSS3, Bootstrap 5, JavaScript, jQuery

### Project Structure

- `app.py` – Main Flask application, routes, models, and configuration.
- `templates/` – Jinja2 templates for all pages.
- `static/css/styles.css` – Custom styles.
- `static/js/main.js` – jQuery interactivity and form validation.
- `requirements.txt` – Python dependencies.
- `docs_planning_and_design.md` – Planning & design documentation for the assignment.

### Installation & Running Locally

1. **Create and activate a virtual environment (recommended)**:

   ```bash
   cd quickcart
   python -m venv venv
   venv\Scripts\activate  # on Windows
   # source venv/bin/activate  # on macOS/Linux
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:

   ```bash
   python app.py
   ```

4. **Open in browser**:

   Visit `http://127.0.0.1:5000/` in your browser.

### Default Admin Account

On first run, the app automatically creates:

- **Admin user**:  
  - Email: `admin@example.com`  
  - Password: `admin123`

Use this account to log in and access the **Admin Dashboard** to manage products and categories.

### Key Pages

- `/` – Home (featured products, hero section)
- `/products` – Product catalog with search and category filter
- `/products/<id>` – Product detail page
- `/cart` – Shopping cart (add/update/remove)
- `/register` – User registration
- `/login` – User login
- `/dashboard` – User dashboard
- `/profile` – Profile management & change password
- `/admin` – Admin dashboard
- `/admin/products` – Admin product CRUD
- `/admin/categories` – Admin category CRUD
- `/contact` – Contact form
- `/about` – About page

### Testing Notes

- **Functionality**:  
  - Register a new user, log in, edit profile, and change password.  
  - Browse products, search, filter by category, and add items to cart.  
  - Update cart quantities and remove items.  
  - Log in as admin to create, edit, and delete products and categories.

- **Browser/Responsive testing**:  
  Test the site in at least Chrome/Edge/Firefox and resize the window or use dev tools to check layouts on mobile, tablet, and desktop breakpoints.

### Deployment (Basic Guide)

- Use any Python‑compatible hosting (e.g., PythonAnywhere, Render, Railway, or a VPS).  
- Set `FLASK_ENV=production` and a strong `SECRET_KEY`.  
- Install dependencies from `requirements.txt`, upload the project files, and run `gunicorn app:app` (or host’s recommended command).

