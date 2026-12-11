from django import template
from shop.context import product_name, CATS

register = template.Library()

@register.filter
def pname(product, lang):
    return product_name(product, lang)

@register.filter
def catname(expense, lang):
    return CATS.get(lang, CATS['en']).get(expense.category, expense.category)