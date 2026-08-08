import json, os, secrets
from decimal import Decimal
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Order
PRODUCTS=[{"id": "fresa-rose", "name": "Fresa Rosé", "price": 129, "emoji": "🍓", "desc": "Fresa real, vainilla y un toque floral.", "tag": "Bestseller"}, {"id": "pistache-salado", "name": "Pistache Salado", "price": 149, "emoji": "🌿", "desc": "Pistache tostado y escamas de sal de mar.", "tag": "Favorito"}, {"id": "chocolate-72", "name": "Chocolate 72%", "price": 145, "emoji": "🍫", "desc": "Cacao intenso con textura ultra cremosa.", "tag": "Intenso"}, {"id": "limon-miel", "name": "Limón & Miel", "price": 129, "emoji": "🍋", "desc": "Limón amarillo, miel y un final brillante.", "tag": "Fresco"}, {"id": "vainilla-tonka", "name": "Vainilla Tonka", "price": 139, "emoji": "🌼", "desc": "Vainilla, tonka y crema de larga maduración.", "tag": "Especial"}, {"id": "mango-chile", "name": "Mango & Chile", "price": 135, "emoji": "🥭", "desc": "Mango dulce, cítricos y un picor elegante.", "tag": "Temporada"}]
def home(request): return render(request,"store/index.html")
def admin_page(request): return render(request,"store/admin.html")
def products_api(request): return JsonResponse(PRODUCTS,safe=False)
@csrf_exempt
def orders_api(request):
    if request.method!="POST": return JsonResponse({"error":"Método no permitido"},status=405)
    try: body=json.loads(request.body or "{}")
    except: return JsonResponse({"error":"JSON inválido"},status=400)
    customer=body.get("customer") or {}
    if not all(str(customer.get(k,"")).strip() for k in ("name","phone","address")): return JsonResponse({"error":"Faltan datos del cliente"},status=400)
    normalized=[]; total=Decimal("0")
    for raw in body.get("items") or []:
        p=next((x for x in PRODUCTS if x["id"]==raw.get("productId")),None); qty=int(raw.get("qty",0))
        if not p or qty<1 or qty>20: return JsonResponse({"error":"Producto o cantidad inválida"},status=400)
        subtotal=Decimal(str(p["price"]))*qty; total+=subtotal
        normalized.append({"productId":p["id"],"name":p["name"],"unitPrice":p["price"],"qty":qty,"subtotal":float(subtotal)})
    if not normalized: return JsonResponse({"error":"Carrito vacío"},status=400)
    order=Order.objects.create(order_number="GA-"+secrets.token_hex(4).upper(),customer=customer,items=normalized,total=total,notes=str(body.get("notes",""))[:400])
    return JsonResponse({"order":{"id":order.id,"orderNumber":order.order_number,"customer":order.customer,"items":order.items,"total":float(order.total),"status":order.status}},status=201)
def admin_orders_api(request):
    if request.headers.get("X-Admin-Key")!=os.getenv("ADMIN_KEY","demo-admin"): return JsonResponse({"error":"No autorizado"},status=401)
    data=[{"orderNumber":o.order_number,"customer":o.customer,"items":o.items,"total":float(o.total),"status":o.status,"createdAt":o.created_at.isoformat()} for o in Order.objects.order_by("-created_at")]
    return JsonResponse(data,safe=False)
