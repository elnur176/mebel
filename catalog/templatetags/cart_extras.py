from django import template

register = template.Library()

@register.filter
def calc_total_price(items):
    # Если items — список (QuerySet), считаем сумму
    try:
        total = sum(item.quantity * item.furniture.price for item in items)
    except TypeError:
        # Если пришёл один объект, а не список
        total = items.quantity * items.furniture.price
    return total
