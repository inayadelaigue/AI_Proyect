# recommendation_system.py
# Sistema básico de recomendación de productos
# Actividad formativa: GitHub Copilot

def recommend_products(user_preferences, products):
    """
    Recomienda productos según las preferencias del usuario.
    """

    recommendations = []

    for product in products:
        if product["category"] in user_preferences:
            recommendations.append(product)

    return recommendations


products = [
    {"name": "Notebook Lenovo", "category": "tecnologia", "price": 650000},
    {"name": "Audífonos Bluetooth", "category": "tecnologia", "price": 35000},
    {"name": "Zapatillas deportivas", "category": "deporte", "price": 49990},
    {"name": "Libro de programación Python", "category": "educacion", "price": 25000},
    {"name": "Mochila escolar", "category": "educacion", "price": 18000},
    {"name": "Balón de fútbol", "category": "deporte", "price": 15000}
]

user_preferences = ["tecnologia", "educacion"]

recommended_products = recommend_products(user_preferences, products)

print("Productos recomendados para el usuario:")

for product in recommended_products:
    print(f"- {product['name']} | Categoría: {product['category']} | Precio: ${product['price']}")