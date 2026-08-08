from django.urls import path
from store import views
urlpatterns=[
 path("",views.home), path("admin/",views.admin_page),
 path("api/products",views.products_api), path("api/orders",views.orders_api),
 path("api/admin/orders",views.admin_orders_api),
]
