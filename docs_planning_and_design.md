## A. Planning & Design – E‑Commerce Product Catalog Website

### 1. Project Proposal

- **Project title**: QuickCart – E‑Commerce Product Catalog
- **Description**:  
  QuickCart is a small-scale e‑commerce product catalog web application where users can browse products by category, view product details, register and log in, manage their profile, and maintain a shopping cart. An admin user can manage products and categories through a simple admin panel with full CRUD operations.

- **Target audience**:  
  - Small and medium businesses wanting to showcase products online  
  - End users looking to browse and search products on desktop or mobile  
  - Students/learners who want to understand a basic e‑commerce workflow

- **Problem statement**:  
  Many small businesses lack a simple, affordable way to publish an online catalog with user accounts and basic management features. They need a responsive, easy-to-use site with an admin interface to manage products without technical knowledge.

- **Objectives and goals**:  
  - Provide a responsive, mobile-friendly product catalog.  
  - Allow visitors to register, log in, and manage their profile.  
  - Allow authenticated users to maintain a shopping cart.  
  - Implement an admin panel to manage categories and products (CRUD).  
  - Implement search and basic filters on products.  
  - Demonstrate secure authentication, session management, and validation using Flask + SQLAlchemy.

- **Scope and limitations**:  
  - **In scope**: User registration/login, product browsing, product detail view, cart management (add/remove items), basic admin CRUD for products and categories, search/filter, contact form, responsive UI.  
  - **Out of scope**: Real payment gateway integration, complex order processing, inventory management, shipping and tax calculation, large-scale performance concerns.

- **Expected features list**:  
  - User registration and login with hashed passwords  
  - User dashboard and profile management  
  - Admin dashboard with protected access  
  - CRUD for categories and products (admin)  
  - Product listing page with search and category filter  
  - Product detail page  
  - Shopping cart (session-based) – add/remove/update quantity  
  - Contact form with validation  
  - Responsive layout using Bootstrap  
  - Client-side and server-side form validation  
  - Flash messages for feedback (login errors, form success, etc.)

---

### 2. Information Architecture

- **Website structure / sitemap**:
  - `/` – Home page (featured products, hero section)  
  - `/products` – Product catalog (list, search, filter)  
  - `/products/<id>` – Product detail page  
  - `/cart` – Shopping cart  
  - `/register` – User registration  
  - `/login` – User login  
  - `/logout` – Logout  
  - `/dashboard` – User dashboard (profile & recent activity)  
  - `/admin` – Admin dashboard (overview)  
  - `/admin/products` – Admin product list + CRUD  
  - `/admin/categories` – Admin categories list + CRUD  
  - `/contact` – Contact form  
  - `/about` – About / information page

- **Page hierarchy**:
  - **Level 1 (top-level navigation)**: Home, Products, Cart, About, Contact, Login/Register (or Dashboard when logged in).  
  - **Level 2 (under Products)**: Product detail.  
  - **Level 2 (under Dashboard)**: Profile edit, change password, view orders (if extended).  
  - **Level 2 (under Admin)**: Products management, Categories management.

- **Navigation flow (textual diagram)**:
  - Visitor → `Home` → `Products` → `Product Detail` → `Register/Login` → `Dashboard`  
  - Visitor → `Products` → filter/search → `Product Detail` → `Add to Cart` → `Cart`  
  - Admin user → `Login` → `Admin Dashboard` → (`Admin Products` | `Admin Categories`) → Create/Edit/Delete

- **Content organization plan**:
  - **Header**: Logo/brand (`QuickCart`), main menu (Home, Products, Cart, About, Contact, Login/Register or Dashboard).  
  - **Main content**: Varied by page – hero banner, product cards, forms, tables.  
  - **Sidebar (on some pages)**: Filters (category, price range – simple version: by category & search query).  
  - **Footer**: Contact info, social links, copyright, quick links.

---

### 3. Wireframes & UI Design

- **Low-fidelity wireframes (described)**:
  - **Home page**:  
    - Top navigation bar with logo on left, menu links on right.  
    - Hero section with headline, short text, and a “Shop Now” button linking to `/products`.  
    - Featured products section showing 3–6 product cards in a grid.  
    - Footer with links and contact info.
  - **Products listing**:  
    - Search bar and category dropdown at top.  
    - Grid of product cards (image, name, price, “View Details” button, “Add to Cart” button).  
    - Pagination (basic or “Load more” style).
  - **Product detail**:  
    - Large product image on left, details on right (name, price, description, category).  
    - Quantity selector + “Add to Cart” button.  
    - Related products section below.
  - **Auth pages (login/register)**:  
    - Centered form card with inputs and submit button.  
    - Short text link to switch between login and register.
  - **Admin pages**:  
    - Simple table listing entities with “Add New”, “Edit”, and “Delete” buttons.  
    - Separate form pages or Bootstrap modals to add/edit.

- **High-fidelity mockups (described)**:
  - Use Bootstrap 5 card components for products, a sticky top navbar with brand color, and a consistent “primary” button style.  
  - Use icons (e.g., from Bootstrap Icons or Font Awesome) for cart, user, and admin links.  
  - Apply spacing, shadows, and hover states for cards and buttons.

- **Color scheme and typography**:
  - **Primary color**: `#0d6efd` (Bootstrap primary blue).  
  - **Secondary color**: `#6c757d` (Bootstrap secondary grey).  
  - **Accent color**: `#198754` (Bootstrap success green) for positive actions.  
  - **Background**: Light grey/white with subtle sections.  
  - **Typography**:  
    - Headings: `Poppins` or `Roboto`, bold.  
    - Body text: `Roboto` or default system sans-serif.  
    - Base font-size: 16px; line-height ~1.5.

- **UI/UX principles applied**:
  - Consistent spacing and alignment using Bootstrap grid.  
  - Clear visual hierarchy (larger headings, card titles, CTA buttons).  
  - Feedback via flash messages and inline form errors.  
  - Use of icons and color to indicate actions (e.g., red for delete).  
  - Accessible color contrast and proper form labels.

- **Responsive design considerations**:
  - Use Bootstrap grid (`col-12`, `col-md-6`, `col-lg-3`) so product cards stack on mobile and form layouts adapt.  
  - Navbar collapses into a hamburger menu on smaller screens.  
  - Images are fluid (`img-fluid`) and scale down on small devices.  
  - Touch-friendly tap targets and sufficient padding on mobile.

---

### 4. Database Design

- **Entities**:
  - `User`  
  - `Category`  
  - `Product`  
  - `Order` (optional extension, can be used to show ER)  
  - `OrderItem` (optional extension)

- **ER diagram (textual description)**:
  - One `Category` **has many** `Product` records (1–N).  
  - One `User` **has many** `Order` records (1–N).  
  - One `Order` **has many** `OrderItem` records (1–N).  
  - One `Product` **has many** `OrderItem` records (1–N).  
  - `OrderItem` belongs to one `Order` and one `Product`.  
  - `User` may have a `role` field (`"user"` or `"admin"`) to distinguish access levels.

- **Database schema (core tables)**:

  - **Table `users`**  
    - `id` (Integer, PK)  
    - `username` (String, unique, required)  
    - `email` (String, unique, required)  
    - `password_hash` (String, required)  
    - `role` (String, default `"user"`)  
    - `created_at` (DateTime)

  - **Table `categories`**  
    - `id` (Integer, PK)  
    - `name` (String, unique, required)  
    - `description` (Text, optional)

  - **Table `products`**  
    - `id` (Integer, PK)  
    - `name` (String, required)  
    - `description` (Text, required)  
    - `price` (Numeric/Float, required, > 0)  
    - `image_url` (String, optional)  
    - `category_id` (Integer, FK → `categories.id`)  
    - `created_at` (DateTime)

  - **Table `orders` (optional/extended)**  
    - `id` (Integer, PK)  
    - `user_id` (Integer, FK → `users.id`)  
    - `status` (String, e.g., `"pending"`, `"completed"`)  
    - `created_at` (DateTime)

  - **Table `order_items` (optional/extended)**  
    - `id` (Integer, PK)  
    - `order_id` (Integer, FK → `orders.id`)  
    - `product_id` (Integer, FK → `products.id`)  
    - `quantity` (Integer, required, > 0)  
    - `unit_price` (Numeric/Float, required)

- **Relationship definitions**:
  - `Category.products` – one-to-many relationship.  
  - `User.orders` – one-to-many relationship.  
  - `Order.items` – one-to-many relationship.  
  - `Product.order_items` – one-to-many relationship.

- **Sample data**:
  - Categories:  
    - `Electronics`, `Books`, `Clothing`, `Home & Kitchen`
  - Products (example):  
    - “Wireless Headphones” – category “Electronics”, price 59.99  
    - “Programming in Python” – category “Books”, price 29.99  
    - “Casual T‑Shirt” – category “Clothing”, price 19.99  
    - “Ceramic Coffee Mug” – category “Home & Kitchen”, price 9.99

---

### 5. Technical Specification

- **Technology stack details**:
  - **Frontend**:  
    - HTML5, CSS3, Bootstrap 5  
    - JavaScript and jQuery for interactivity and client-side validation
  - **Backend**:  
    - Python 3.x  
    - Flask (routing, views, sessions)  
    - Jinja2 templating  
    - Flask-SQLAlchemy for ORM and database access
  - **Database**:  
    - SQLite (development) via SQLAlchemy

- **Development tools and environment**:
  - Operating System: Windows 10  
  - IDE: Cursor / VS Code  
  - Package manager: `pip` / `venv` for virtual environment  
  - Browser: Latest Chrome/Edge/Firefox for testing  
  - Version control: Git + GitHub (repository to be created by student)

- **Project timeline and milestones**:
  - Week 1: Requirements analysis, planning & design documentation, database design.  
  - Week 2: Flask project setup, models, basic routes, templates skeleton.  
  - Week 3: Implement user registration/login, dashboard, and admin CRUD for products/categories.  
  - Week 4: Frontend polishing (Bootstrap, responsiveness, JS/jQuery validation, search/filter, cart).  
  - Week 5: Testing, bug fixing, documentation (README, user manual, screenshots), GitHub repository and (optional) deployment.

- **Resource requirements**:
  - Hardware: Standard PC/laptop capable of running Python and a modern browser.  
  - Software: Python 3.x, text editor/IDE, Git, browser.  
  - Libraries: Flask, Flask-SQLAlchemy, (optionally Flask-WTF), Bootstrap, jQuery.  
  - Human resources: Individual student developer (you) and instructor for review/feedback.

