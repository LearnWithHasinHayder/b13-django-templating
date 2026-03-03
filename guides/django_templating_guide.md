# Django Templating: A Beginner's Guide

*Written for Class - Django Template Fundamentals*

---

## Table of Contents

1. [What are Django Templates?](#what-are-django-templates)
2. [Setting Up Templates](#setting-up-templates)
3. [Basic Template Syntax](#basic-template-syntax)
4. [Variables](#variables)
5. [Filters](#filters)
6. [Tags](#tags)
7. [Template Inheritance](#template-inheritance)
8. [Practical Examples](#practical-examples)
9. [Best Practices](#best-practices)

---

## What are Django Templates?

**Django Templates** are text files (usually HTML) that contain placeholders for dynamic content. They separate the **presentation layer** from the **business logic** of your application.

### Why Use Templates?

```
Without Templates                With Templates
─────────────────────           ─────────────────────
HTML mixed with Python          Clean HTML structure
Hard to maintain                Easy to maintain
No separation of concerns       Clear separation
Hard to reuse                   Highly reusable
```

### How Django Templates Work

```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│   View      │ ───> │  Template   │ ───> │   Browser   │
│ (Logic)     │      │ (HTML + DT) │      │  (Output)   │
└─────────────┘      └─────────────┘      └─────────────┘
       │                    ▲
       └── Context Data ────┘
```

---

## Setting Up Templates

### Step 1: Create Templates Directory

```
myproject/
├── myproject/
│   ├── settings.py
│   └── ...
├── myapp/
│   ├── templates/
│   │   └── myapp/
│   │       └── base.html
│   └── ...
└── manage.py
```

### Step 2: Configure `settings.py`

```python
# settings.py

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Global templates
        'APP_DIRS': True,                   # App-specific templates
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]
```

---

## Basic Template Syntax

Django Template Language (DTL) uses three main components:

| Component | Purpose | Syntax |
|-----------|---------|--------|
| **Variables** | Display data | `{{ variable }}` |
| **Filters** | Modify variables | `{{ variable\|filter }}` |
| **Tags** | Control logic | `{% tag %}` |
| **Comments** | Template notes | `{# comment #}` |

```html
<!-- Example of all four -->
<h1>{{ title }}</h1>                           {# Variable #}
<p>{{ description|truncatewords:10 }}</p>       {# Filter #}
{% if user.is_authenticated %}                  {# Tag #}
    <p>Welcome back!</p>
{% endif %}
{# This is a comment - won't appear in output #}
```

---

## Variables

### Passing Variables from View

**views.py**
```python
from django.shortcuts import render

def product_detail(request, product_id):
    context = {
        'name': 'Wireless Headphones',
        'price': 79.99,
        'in_stock': True,
        'description': 'High-quality sound with noise cancellation',
        'features': ['Bluetooth 5.0', '30h battery', 'Foldable'],
    }
    return render(request, 'myapp/product.html', context)
```

**product.html**
```html
<h1>{{ name }}</h1>
<p>Price: ${{ price }}</p>
<p>Available: {% if in_stock %}Yes{% else %}No{% endif %}</p>
<p>{{ description }}</p>
```

### Accessing Dictionary and Object Attributes

```python
# View context
context = {
    'product': {
        'name': 'Laptop',
        'brand': 'TechCorp',
        'specs': {'ram': '16GB', 'storage': '512GB'}
    },
    'user': User.objects.get(id=1)
}
```

```html
<!-- Dictionary access -->
<p>Product: {{ product.name }}</p>
<p>Brand: {{ product.brand }}</p>

<!-- Nested dictionary -->
<p>RAM: {{ product.specs.ram }}</p>

<!-- Object attributes -->
<p>User: {{ user.username }}</p>
<p>Email: {{ user.email }}</p>

<!-- Alternative syntax -->
<p>Price: {{ product.['price'] }}</p>  <!-- Not commonly used -->
```

---

## Filters

Filters transform variable output. They are chained using the pipe `|` symbol.

### Common Built-in Filters

```html
<!-- String Filters -->
{{ name|lower }}           {# Convert to lowercase #}
{{ name|upper }}           {# Convert to uppercase #}
{{ name|title }}           {# Title case #}
{{ text|truncatewords:5 }} {# Truncate to 5 words #}
{{ text|truncatechars:20 }} {# Truncate to 20 characters #}
{{ text|striptags }}       {# Strip HTML tags #}
{{ text|linebreaks }}      {# Convert newlines to <p> tags #}
{{ text|linebreaksbr }}    {# Convert newlines to <br> tags #}
{{ "hello world"|title }}  {# Output: Hello World #}

<!-- Number Filters -->
{{ price|floatformat:2 }}  {# 79.99 -> 79.99 #}
{{ number|add:5 }}         {# Add 5 to number #}
{{ price|floatformat }}    {# Round to 1 decimal #}

<!-- List Filters -->
{{ items|first }}          {# First item #}
{{ items|last }}           {# Last item #}
{{ items|length }}         {# Count of items #}
{{ items|join:", " }}      {# Join with comma #}
{{ items|slice:":3" }}     {# First 3 items #}

<!-- Date Filters -->
{{ date|date:"F j, Y" }}   {# December 24, 2025 #}
{{ date|date:"l, F jS" }}  {# Wednesday, December 24th #}
{{ datetime|timesince }}   {# "3 minutes ago" #}

<!-- Default Values -->
{{ missing_value|default:"N/A" }}     {# Use default if None/empty #}
{{ missing_value|default_if_none:"—" }} {# Use default only if None #}

<!-- Safe Filter (bypass auto-escaping) -->
{{ html_content|safe }}    {# Render HTML as-is #}

<!-- Boolean Filters -->
{{ value|yesno:"yes,no,maybe" }}  {# Custom yes/no output #}
```

### Chaining Filters

```html
{{ description|lower|truncatewords:10 }}
{# First lowercase, then truncate #}

{{ price|floatformat:2|add:" Tax" }}
{# Format price, then add text #}
```

### Custom Filter Example

**templatetags/custom_filters.py** (in your app)
```python
from django import template

register = template.Library()

@register.filter
def currency(value):
    return f"${value:,.2f}"

@register.filter(name='bold')
def make_bold(value):
    return f"<strong>{value}</strong>"
```

**template.html**
```html
{% load custom_filters %}

<p>Price: {{ price|currency }}</p>    {# $79.99 #}
<p>{{ name|bold }}</p>                {# <strong>Name</strong> #}
```

---

## Tags

Tags provide control flow and other functionality.

### Conditional Tags

```html
{% if user.is_authenticated %}
    <p>Welcome, {{ user.username }}!</p>
{% elif user.is_new %}
    <p>Welcome, new user!</p>
{% else %}
    <p>Please log in.</p>
{% endif %}

{% if not user.is_authenticated %}
    <a href="/login/">Login</a>
{% endif %}

{% if age >= 18 and age < 65 %}
    <p>Adult</p>
{% endif %}
```

### Loop Tags

```html
<!-- Simple Loop -->
<ul>
{% for item in items %}
    <li>{{ item.name }}</li>
{% endfor %}
</ul>

<!-- Loop with counter -->
{% for product in products %}
    <p>{{ forloop.counter }}. {{ product.name }}</p>
    <p>Index: {{ forloop.counter0 }}</p>
    <p>Reverse: {{ forloop.revcounter }}</p>
    <p>First: {{ forloop.first }}</p>
    <p>Last: {{ forloop.last }}</p>
{% endfor %}

<!-- Empty for empty lists -->
<ul>
{% for item in empty_list %}
    <li>{{ item }}</li>
{% empty %}
    <li>No items found.</li>
{% endfor %}
</ul>

<!-- Loop with dictionary -->
{% for key, value in data.items %}
    <p>{{ key }}: {{ value }}</p>
{% endfor %}
```

### Include Tag (Reusability)

**components/card.html**
```html
<div class="card">
    <h3>{{ title }}</h3>
    <p>{{ content }}</p>
</div>
```

**page.html**
```html
{% include "components/card.html" with title="Hello" content="World" %}
```

### Load Tag (Load Custom Filters/Tags)

```html
{% load static %}
{% load custom_filters %}
{% load my_custom_tags %}
```

### URL Tag (Reverse URL Resolution)

```html
<!-- Simple URL -->
<a href="{% url 'home' %}">Home</a>

<!-- URL with parameters -->
<a href="{% url 'product_detail' product_id=42 %}">View Product</a>

<!-- URL with multiple parameters -->
<a href="{% url 'category_product' cat='electronics' id=5 %}">Product</a>

<!-- URL with query string (combine with add) -->
{% url 'search' %}?q={{ query }}
```

### Static Tag (Static Files)

```html
{% load static %}

<img src="{% static 'images/logo.png' %}" alt="Logo">
<link href="{% static 'css/style.css' %}" rel="stylesheet">
<script src="{% static 'js/app.js' %}"></script>

<!-- With variables -->
<img src="{% static image_path %}" alt="{{ alt_text }}">
```

### CSRF Token (Security)

```html
<form method="post">
    {% csrf_token %}
    <!-- form fields -->
    <button type="submit">Submit</button>
</form>
```

### Comment Tag

```html
{% comment "Optional note" %}
    This content won't be rendered
    and won't appear in the source.
{% endcomment %}
```

### Spaceless Tag (Remove Whitespace)

```html
{% spaceless %}
    <p>
        <span>Text</span>
    </p>
{% endspaceless %}
{# Output: <p><span>Text</span></p> #}
```

### Verbatim Tag (Disable Template Parsing)

```html
{% verbatim %}
    This {{ will not }} be processed.
    {% if %}
{% endverbatim %}
```

### With Tag (Cache Variables)

```html
{% with total=business.employees.count %}
    {{ total }} employee{{ total|pluralize }}
{% endwith %}

{% with alpha=1 beta=2 %}
    {{ alpha }} + {{ beta }} = {{ alpha|add:beta }}
{% endwith %}
```

### Autoescape Tag

```html
{% autoescape off %}
    {{ html_content }}  {# HTML will be rendered #}
{% endautoescape %}

{% autoescape on %}
    {{ html_content }}  {# HTML will be escaped (default) #}
{% endautoescape %}
```

---

## Template Inheritance

Template inheritance is the most powerful feature of Django templates. It allows you to build a base "skeleton" template and override specific sections.

### Base Template (base.html)

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}My Site{% endblock %}</title>
    {% load static %}
    <link href="{% static 'css/style.css' %}" rel="stylesheet">
    {% block extra_css %}{% endblock %}
</head>
<body>
    <header>
        <nav>
            <a href="{% url 'home' %}">Home</a>
            <a href="{% url 'about' %}">About</a>
            <a href="{% url 'contact' %}">Contact</a>
        </nav>
    </header>

    <main>
        {% block content %}{% endblock %}
    </main>

    <footer>
        <p>&copy; 2025 My Site. All rights reserved.</p>
    </footer>

    {% block extra_js %}{% endblock %}
</body>
</html>
```

### Child Template (home.html)

```html
{% extends "base.html" %}

{% block title %}Home - My Site{% endblock %}

{% block content %}
<h1>Welcome to My Site</h1>
<p>This is the home page content.</p>
{% endblock %}
```

### Another Child (about.html)

```html
{% extends "base.html" %}

{% block title %}About Us{% endblock %}

{% block content %}
<div class="about-page">
    <h1>About Us</h1>
    <p>We are a company that does great things.</p>

    <section class="team">
        <h2>Our Team</h2>
        {% for member in team_members %}
            <article class="team-member">
                <h3>{{ member.name }}</h3>
                <p>{{ member.role }}</p>
            </article>
        {% endfor %}
    </section>
</div>
{% endblock %}

{% block extra_css %}
<link href="{% static 'css/about.css' %}" rel="stylesheet">
{% endblock %}
```

### Three-Level Inheritance

**base.html**
```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}Site{% endblock %}</title>
    {% block head %}{% endblock %}
</head>
<body>
    {% block header %}{% endblock %}
    {% block content %}{% endblock %}
    {% block footer %}{% endblock %}
</body>
</html>
```

**two_column.html**
```html
{% extends "base.html" %}

{% block content %}
<div class="container">
    <aside class="sidebar">
        {% block sidebar %}{% endblock %}
    </aside>
    <main class="main-content">
        {% block main %}{% endblock %}
    </main>
</div>
{% endblock %}
```

**products.html**
```html
{% extends "two_column.html" %}

{% block title %}Products{% endblock %}

{% block sidebar %}
    <h3>Categories</h3>
    <ul>
    {% for category in categories %}
        <li>{{ category.name }}</li>
    {% endfor %}
    </ul>
{% endblock %}

{% block main %}
    <h1>All Products</h1>
    {% for product in products %}
        <div class="product">{{ product.name }}</div>
    {% endfor %}
{% endblock %}
```

### Using `{{ block.super }}`

```html
{% extends "base.html" %}

{% block content %}
    {{ block.super }}
    <p>Additional content that appears after parent content.</p>
{% endblock %}
```

---

## Practical Examples

### Example 1: Blog Post List

**views.py**
```python
def blog_list(request):
    posts = [
        {
            'title': 'Getting Started with Django',
            'author': 'John Doe',
            'date': datetime(2025, 12, 20),
            'excerpt': 'Learn the basics of Django framework...',
            'content': 'Full post content here...',
            'tags': ['django', 'python', 'web-dev']
        },
        # ... more posts
    ]
    return render(request, 'blog/list.html', {'posts': posts})
```

**templates/blog/list.html**
```html
{% extends "base.html" %}

{% block title %}Blog Posts{% endblock %}

{% block content %}
<div class="blog-list">
    <h1>Latest Blog Posts</h1>

    {% for post in posts %}
        <article class="blog-post">
            <h2>{{ post.title }}</h2>
            <div class="meta">
                <span>By {{ post.author }}</span>
                <span>{{ post.date|date:"F j, Y" }}</span>
            </div>
            <p class="excerpt">{{ post.excerpt|truncatewords:20 }}</p>
            <div class="tags">
                {% for tag in post.tags %}
                    <span class="tag">{{ tag }}</span>
                {% endfor %}
            </div>
            <a href="{% url 'blog_detail' post.id %}">Read More</a>
        </article>

        {% if not forloop.last %}
            <hr>
        {% endif %}
    {% empty %}
        <p>No blog posts found.</p>
    {% endfor %}
</div>

{% if posts.has_other_pages %}
    <div class="pagination">
        {% if posts.has_previous %}
            <a href="?page=1">First</a>
            <a href="?page={{ posts.previous_page_number }}">Previous</a>
        {% endif %}

        <span>Page {{ posts.number }} of {{ posts.paginator.num_pages }}</span>

        {% if posts.has_next %}
            <a href="?page={{ posts.next_page_number }}">Next</a>
            <a href="?page={{ posts.paginator.num_pages }}">Last</a>
        {% endif %}
    </div>
{% endif %}
{% endblock %}
```

### Example 2: User Profile Card

**templates/components/profile_card.html**
```html
<div class="profile-card">
    <div class="avatar">
        {% if user.avatar %}
            <img src="{{ user.avatar.url }}" alt="{{ user.username }}">
        {% else %}
            <img src="{% static 'images/default-avatar.png' %}" alt="Default">
        {% endif %}
    </div>
    <div class="info">
        <h3>{{ user.username|title }}</h3>
        <p>{{ user.bio|default:"No bio yet"|truncatewords:15 }}</p>
        <div class="stats">
            <span><strong>{{ user.posts.count }}</strong> posts</span>
            <span><strong>{{ user.followers.count }}</strong> followers</span>
        </div>
        <div class="badges">
            {% if user.is_verified %}
                <span class="badge verified">Verified</span>
            {% endif %}
            {% if user.is_staff %}
                <span class="badge staff">Staff</span>
            {% endif %}
        </div>
    </div>
</div>
```

**Usage:**
```html
{% include "components/profile_card.html" with user=current_user %}
```

### Example 3: Product Table

**templates/shop/product_table.html**
```html
{% extends "base.html" %}

{% block title %}Product Catalog{% endblock %}

{% block content %}
<div class="product-catalog">
    <h1>Our Products</h1>

    {% if products %}
        <table class="product-table">
            <thead>
                <tr>
                    <th>#</th>
                    <th>Product</th>
                    <th>Price</th>
                    <th>Stock</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                {% for product in products %}
                    <tr class="{% cycle 'row-even' 'row-odd' %}">
                        <td>{{ forloop.counter }}</td>
                        <td>
                            <strong>{{ product.name }}</strong>
                            {% if product.featured %}
                                <span class="featured">⭐</span>
                            {% endif %}
                        </td>
                        <td>${{ product.price|floatformat:2 }}</td>
                        <td>
                            {% if product.stock > 10 %}
                                <span class="in-stock">{{ product.stock }} available</span>
                            {% elif product.stock > 0 %}
                                <span class="low-stock">Only {{ product.stock }} left!</span>
                            {% else %}
                                <span class="out-of-stock">Out of stock</span>
                            {% endif %}
                        </td>
                        <td>
                            <a href="{% url 'product_detail' product.slug %}">View</a>
                            {% if product.stock > 0 %}
                                <a href="{% url 'add_to_cart' product.id %}">Add to Cart</a>
                            {% endif %}
                        </td>
                    </tr>
                {% endfor %}
            </tbody>
        </table>

        <div class="summary">
            <p>Total products: {{ products|length }}</p>
            <p>Total value: ${{ products|aggregate_total|floatformat:2 }}</p>
        </div>
    {% else %}
        <div class="empty-state">
            <p>No products available.</p>
            <a href="{% url 'home' %}">Go back home</a>
        </div>
    {% endif %}
</div>
{% endblock %}
```

### Example 4: Form Template

**templates/contact/contact_form.html**
```html
{% extends "base.html" %}

{% block title %}Contact Us{% endblock %}

{% block content %}
<div class="contact-page">
    <h1>Contact Us</h1>

    {% if messages %}
        <div class="messages">
            {% for message in messages %}
                <div class="message {{ message.tags }}">
                    {{ message }}
                </div>
            {% endfor %}
        </div>
    {% endif %}

    <form method="post" action="{% url 'contact_submit' %}">
        {% csrf_token %}

        <div class="form-group">
            <label for="{{ form.name.id_for_label }}">Name:</label>
            {{ form.name }}
            {% if form.name.errors %}
                <div class="error">{{ form.name.errors }}</div>
            {% endif %}
        </div>

        <div class="form-group">
            <label for="{{ form.email.id_for_label }}">Email:</label>
            {{ form.email }}
            {% if form.email.errors %}
                <div class="error">{{ form.email.errors }}</div>
            {% endif %}
        </div>

        <div class="form-group">
            <label for="{{ form.subject.id_for_label }}">Subject:</label>
            {{ form.subject }}
            {% if form.subject.errors %}
                <div class="error">{{ form.subject.errors }}</div>
            {% endif %}
        </div>

        <div class="form-group">
            <label for="{{ form.message.id_for_label }}">Message:</label>
            {{ form.message }}
            {% if form.message.errors %}
                <div class="error">{{ form.message.errors }}</div>
            {% endif %}
        </div>

        <button type="submit">Send Message</button>
    </form>
</div>
{% endblock %}
```

### Example 5: Dashboard with Conditional Content

**templates/dashboard/user_dashboard.html**
```html
{% extends "base.html" %}

{% block title %}Dashboard{% endblock %}

{% block content %}
<div class="dashboard">
    <header class="dashboard-header">
        <h1>Welcome back, {{ user.first_name|default:user.username }}!</h1>
        <p class="last-login">Last login: {{ user.last_login|timesince }} ago</p>
    </header>

    <div class="dashboard-grid">
        <!-- Stats Section -->
        <section class="stats-section">
            <h2>Your Statistics</h2>
            <div class="stats-grid">
                <div class="stat-card">
                    <span class="stat-value">{{ user.orders.count }}</span>
                    <span class="stat-label">Orders</span>
                </div>
                <div class="stat-card">
                    <span class="stat-value">{{ user.wishlist.count }}</span>
                    <span class="stat-label">Wishlist</span>
                </div>
                <div class="stat-card">
                    <span class="stat-value">{{ user.reviews.count }}</span>
                    <span class="stat-label">Reviews</span>
                </div>
            </div>
        </section>

        <!-- Recent Activity -->
        <section class="recent-activity">
            <h2>Recent Activity</h2>
            {% if recent_activities %}
                <ul class="activity-list">
                    {% for activity in recent_activities %}
                        <li class="activity-item">
                            <span class="activity-icon">{{ activity.icon }}</span>
                            <div class="activity-details">
                                <p>{{ activity.message }}</p>
                                <time>{{ activity.timestamp|timesince }} ago</time>
                            </div>
                        </li>
                    {% endfor %}
                </ul>
            {% else %}
                <p>No recent activity.</p>
            {% endif %}
        </section>

        <!-- Notifications -->
        <section class="notifications">
            <h2>Notifications</h2>
            {% if unread_notifications %}
                <div class="notification-list">
                    {% for notification in unread_notifications %}
                        <div class="notification unread" id="notification-{{ notification.id }}">
                            <h4>{{ notification.title }}</h4>
                            <p>{{ notification.message|truncatewords:15 }}</p>
                            <time>{{ notification.created_at|date:"F j, g:i a" }}</time>
                        </div>
                    {% endfor %}
                </div>
                <a href="{% url 'mark_all_read' %}" class="mark-read">Mark all as read</a>
            {% else %}
                <p>You're all caught up! No new notifications.</p>
            {% endif %}
        </section>

        <!-- Quick Actions -->
        <section class="quick-actions">
            <h2>Quick Actions</h2>
            <div class="action-buttons">
                <a href="{% url 'profile_edit' %}" class="btn">Edit Profile</a>
                <a href="{% url 'order_history' %}" class="btn">View Orders</a>
                <a href="{% url 'settings' %}" class="btn">Settings</a>
            </div>
        </section>
    </div>

    {% if user.is_staff %}
        <section class="admin-panel">
            <h2>Admin Quick Links</h2>
            <a href="{% url 'admin:index' %}">Go to Admin Panel</a>
            <a href="{% url 'admin_dashboard' %}">Admin Dashboard</a>
        </section>
    {% endif %}
</div>
{% endblock %}
```

---

## Best Practices

### 1. Organize Templates

```
templates/
├── base.html                    # Root template
├── base_two_col.html            # Alternative layout
├── components/                  # Reusable components
│   ├── card.html
│   ├── button.html
│   └── table.html
└── app_name/                    # App-specific templates
    ├── list.html
    ├── detail.html
    └── forms/
        ├── create.html
        └── update.html
```

### 2. Use Meaningful Block Names

```html
<!-- Good -->
{% block page_title %}...{% endblock %}
{% block page_content %}...{% endblock %}
{% block page_scripts %}...{% endblock %}

<!-- Avoid -->
{% block block1 %}...{% endblock %}
{% block content_here %}...{% endblock %}
```

### 3. Keep Templates Simple

```python
# Bad: Complex logic in template
{% for item in items %}
    {% if item.category == 'electronics' %}
        {% if item.price > 100 %}
            {% if item.in_stock %}
                <div class="item expensive available">{{ item.name }}</div>
            {% endif %}
        {% endif %}
    {% endif %}
{% endfor %}

# Good: Logic in view, template for display
# views.py
def get_featured_items(request):
    featured_items = items.filter(
        category='electronics',
        price__gt=100,
        in_stock=True
    )
    return render(request, 'items.html', {
        'featured_items': featured_items
    })

# items.html
{% for item in featured_items %}
    <div class="item">{{ item.name }}</div>
{% endfor %}
```

### 4. Use Components for Reusability

```html
<!-- Create reusable components -->
{% include "components/badge.html" with text="New" type="success" %}
{% include "components/badge.html" with text="Sale" type="warning" %}
```

### 5. Security: Always Use CSRF Token

```html
<form method="post">
    {% csrf_token %}
    <!-- form fields -->
</form>
```

### 6. Use `safe` Filter Carefully

```html
<!-- Only use safe with trusted content -->
{{ user_generated_content|escape }}    {# Safe: Escapes HTML #}
{{ known_safe_html|safe }}             {# Use sparingly #}
```

### 7. Load Static Files Once

```html
{% load static %}  {# At the top of template #}
```

### 8. Use Template Inheritance Effectively

```html
<!-- Base: Define structure -->
{% block content %}{% endblock %}

<!-- Child: Override specific blocks -->
{% extends "base.html" %}
{% block content %}...{% endblock %}
```

### 9. Comment Complex Logic

```html
{% comment %}
    Display featured products if:
    - User is logged in
    - Has purchased before
    - It's their first visit today
{% endcomment %}
{% if user.is_authenticated and user.has_purchased and first_visit_today %}
    ...
{% endif %}
```

### 10. Use Descriptive Variable Names in Context

```python
# Good
context = {
    'blog_posts': posts,
    'total_posts': count,
    'featured_post': featured,
}

# Avoid
context = {
    'posts': posts,
    'count': count,
    'feat': featured,
}
```

---

## Quick Reference Card

```
┌─────────────────────────────────────────────────────────┐
│                    DJANGO TEMPLATES                     │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  VARIABLES:   {{ variable }}                            │
│  FILTERS:     {{ variable|filter }}                     │
│  TAGS:        {% tag %}                                 │
│  COMMENTS:    {# comment #}                             │
│                                                         │
│  COMMON TAGS:                                           │
│    {% if %} {% elif %} {% else %} {% endif %}           │
│    {% for %} {% empty %} {% endfor %}                   │
│    {% extends %} {% block %} {% include %}              │
│    {% load %} {% url %} {% static %}                    │
│    {% csrf_token %}                                     │
│                                                         │
│  COMMON FILTERS:                                        │
│    |lower |upper |title |truncatewords                 │
│    |floatformat |date |default |length |first |last    │
│    |safe |striptags |linebreaks |join                  │
│                                                         │
│  FORLOOP VARIABLES:                                     │
│    forloop.counter        (1, 2, 3...)                  │
│    forloop.counter0       (0, 1, 2...)                  │
│    forloop.revcounter     (n, n-1, n-2...)              │
│    forloop.first / last                               │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## Summary

★ Insight ─────────────────────────────────────
- **Separation of Concerns**: Django templates separate HTML/presentation from Python logic, making code more maintainable and allowing designers and developers to work independently
- **DRY Principle**: Template inheritance via `{% extends %}` and `{% block %}` eliminates code duplication - define once in base.html, override in children
- **Security by Default**: Django auto-escapes variables to prevent XSS attacks; only use `|safe` with trusted content, and always include `{% csrf_token %}` in forms
─────────────────────────────────────────────────

Django templates provide a clean, powerful way to generate dynamic HTML. The key concepts to remember are:

1. **Variables (`{{ }}`)** display data passed from views
2. **Filters (`|`)** transform variable output
3. **Tags (`{% %}`)** provide control flow and structure
4. **Inheritance** enables reusable layouts via `extends` and `block`

Keep templates focused on presentation - complex logic belongs in views or model methods. With practice, you'll build maintainable, scalable web interfaces efficiently!
