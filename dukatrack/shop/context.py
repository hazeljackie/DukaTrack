TEXT = {
    'en': {
        'dashboard': 'Dashboard', 'products': 'Products', 'add_product': 'Add Product',
        'record_sale': 'Record Sale', 'history': 'History', 'reports': 'Reports',
        'restock_nav': 'Restock', 'today': "Today's Summary", 'sales': 'Sales',
        'profit': 'Profit', 'sales_made': 'Sales made', 'low_stock': 'Low stock',
        'left': 'left', 'restock': 'Time to restock!',
        'well_stocked': 'All products are well stocked.', 'recent': 'Recent sales',
        'no_sales': 'No sales yet today.', 'my_products': 'My Products',
        'no_products': 'No products yet.', 'save': 'Save', 'sell': 'Sell',
        'history_title': 'Sales History', 'from': 'From', 'to': 'To', 'filter': 'Filter',
        'no_results': 'No sales found.', 'expenses': 'Expenses', 'add_expense': 'Add Expense',
        'net_profit': 'Net profit', 'month': 'Month', 'units': 'Units', 'revenue': 'Revenue',
        'monthly': 'Month by month', 'by_product': 'Profit by product',
        'recent_expenses': 'Recent expenses', 'no_expenses': 'No expenses recorded.',
        'restock_title': 'Restock products', 'restock_log': 'Restock history',
        'no_restocks': 'No restocks recorded yet.', 'edit': 'Edit',
        'edit_product': 'Edit product', 'buying': 'Buying price', 'selling': 'Selling price',
        'trend': 'Sales trend', 'logout': 'Logout', 'footer': 'Smart shop records for Kenya',
        'msg_no_stock': 'Not enough stock!', 'msg_sale_ok': 'Sale recorded.',
        'msg_stock_added': 'Stock added.',
    },
    'sw': {
        'dashboard': 'Dashibodi', 'products': 'Bidhaa', 'add_product': 'Ongeza Bidhaa',
        'record_sale': 'Rekodi Mauzo', 'history': 'Historia', 'reports': 'Ripoti',
        'restock_nav': 'Weka Stock', 'today': 'Muhtasari wa Leo', 'sales': 'Mauzo',
        'profit': 'Faida', 'sales_made': 'Idadi ya mauzo', 'low_stock': 'Bidhaa zinazoisha',
        'left': 'zimebaki', 'restock': 'Ongeza stock!',
        'well_stocked': 'Bidhaa zote zipo za kutosha.', 'recent': 'Mauzo ya hivi karibuni',
        'no_sales': 'Hakuna mauzo leo bado.', 'my_products': 'Bidhaa Zangu',
        'no_products': 'Hakuna bidhaa bado.', 'save': 'Hifadhi', 'sell': 'Uza',
        'history_title': 'Historia ya Mauzo', 'from': 'Kuanzia', 'to': 'Hadi', 'filter': 'Chuja',
        'no_results': 'Hakuna mauzo yaliyopatikana.', 'expenses': 'Gharama',
        'add_expense': 'Ongeza Gharama', 'net_profit': 'Faida halisi', 'month': 'Mwezi',
        'units': 'Vitengo', 'revenue': 'Mapato', 'monthly': 'Kila mwezi',
        'by_product': 'Faida kwa bidhaa', 'recent_expenses': 'Gharama za hivi karibuni',
        'no_expenses': 'Hakuna gharama zilizorekodiwa.', 'restock_title': 'Ongeza stock',
        'restock_log': 'Historia ya stock', 'no_restocks': 'Hakuna stock iliyowekwa bado.',
        'edit': 'Hariri', 'edit_product': 'Hariri bidhaa', 'buying': 'Bei ya kununua',
        'selling': 'Bei ya kuuza', 'trend': 'Mwenendo wa mauzo', 'logout': 'Toka',
        'footer': 'Rekodi bora za duka nchini Kenya',
        'msg_no_stock': 'Stock haitoshi!', 'msg_sale_ok': 'Mauzo yamerekodiwa.',
        'msg_stock_added': 'Stock imeongezwa.',
    },
}

SW_NAMES = {
    'sugar': 'Sukari', 'milk': 'Maziwa', 'bread': 'Mkate', 'cooking oil': 'Mafuta ya kupikia',
    'maize flour': 'Unga wa mahindi', 'wheat flour': 'Unga wa ngano', 'flour': 'Unga',
    'rice': 'Mchele', 'salt': 'Chumvi', 'tea': 'Chai', 'tea leaves': 'Majani ya chai',
    'coffee': 'Kahawa', 'soap': 'Sabuni', 'eggs': 'Mayai', 'beans': 'Maharagwe',
    'tomatoes': 'Nyanya', 'onions': 'Vitunguu', 'potatoes': 'Viazi',
    'sweet potatoes': 'Viazi vitamu', 'cabbage': 'Kabichi', 'kale': 'Sukuma wiki',
    'bananas': 'Ndizi', 'mangoes': 'Maembe', 'oranges': 'Machungwa', 'avocado': 'Parachichi',
    'meat': 'Nyama', 'fish': 'Samaki', 'water': 'Maji', 'soda': 'Soda', 'juice': 'Juisi',
    'maize': 'Mahindi', 'matches': 'Viberiti', 'candles': 'Mishumaa',
    'toothpaste': 'Dawa ya meno',
}

CATS = {
    'en': {'loss': 'Expired / damaged / stolen stock', 'rent': 'Rent',
           'transport': 'Transport', 'other': 'Other'},
    'sw': {'loss': 'Bidhaa zilizoharibika / kuisha muda / kuibiwa', 'rent': 'Kodi',
           'transport': 'Usafiri', 'other': 'Nyingine'},
}

MONTHS = {
    'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    'sw': ['Jan', 'Feb', 'Mac', 'Apr', 'Mei', 'Jun', 'Jul', 'Ago', 'Sep', 'Okt', 'Nov', 'Des'],
}

LABELS_SW = {
    'ProductForm': {'name': 'Jina la bidhaa', 'name_sw': 'Jina la Kiswahili (si lazima)',
                    'buying_price': 'Bei ya kununua (KES)', 'selling_price': 'Bei ya kuuza (KES)',
                    'quantity': 'Idadi iliyopo', 'low_stock_level': 'Nionye stock ikifika'},
    'SaleForm': {'product': 'Bidhaa', 'quantity': 'Idadi'},
    'ExpenseForm': {'category': 'Aina', 'description': 'Maelezo',
                    'amount': 'Kiasi (KES)', 'date': 'Tarehe'},
    'RestockForm': {'product': 'Bidhaa', 'quantity': 'Idadi iliyoongezwa',
                    'unit_cost': 'Bei ya kununua kila moja (acha wazi kutumia ya sasa)'},
}

def get_lang(request):
    lang = request.session.get('lang', 'en')
    return lang if lang in TEXT else 'en'

def get_text(request):
    return TEXT[get_lang(request)]

def product_name(product, lang):
    if lang == 'sw':
        if product.name_sw:
            return product.name_sw
        return SW_NAMES.get(product.name.strip().lower(), product.name)
    return product.name

def localize_form(form, lang):
    if lang == 'sw':
        for field, label in LABELS_SW.get(form.__class__.__name__, {}).items():
            if field in form.fields:
                form.fields[field].label = label
        if 'category' in form.fields:
            form.fields['category'].choices = list(CATS['sw'].items())
    if 'product' in form.fields:
        form.fields['product'].label_from_instance = lambda obj: product_name(obj, lang)
    return form

def translations(request):
    lang = get_lang(request)
    return {'t': TEXT[lang], 'lang': lang}