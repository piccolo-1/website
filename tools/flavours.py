# One list of flavours, shared by the static-site and Shopify updates.
# (handle, English name, French name, English description, French description, badge, pack band colour, card tint)
FLAVOURS = [
    ('salted-chocolate-chunk', 'Salted Chocolate Chunk', 'Chocolat & fleur de sel',
     'Thin and wide with crisp, caramelised edges, pools of dark chocolate and flaky sea salt.',
     'Mince et large, aux bords croustillants et caramélisés, avec des flaques de chocolat noir et de la fleur de sel.',
     'Best seller', '#b9773a', '#f3e3cf'),
    ('salted-pistachio', 'Salted Pistachio', 'Pistache et fleur de sel',
     'Thin and chewy brown-sugar cookie with pistachio pieces and flaky sea salt.',
     'Biscuit mince et moelleux à la cassonade, avec des éclats de pistache et de la fleur de sel.',
     '', '#5f7a36', '#e9ead5'),
    ('nutella', 'Nutella', 'Nutella',
     'Thick and soft, with a molten Nutella centre and a milk chocolate drizzle.',
     'Épais et moelleux, au cœur fondant de Nutella, avec un filet de chocolat au lait.',
     '', '#4d2a1c', '#eddcd0'),
    ('pistachio', 'Pistachio', 'Pistache',
     'Filled with pistachio cream and finished with crushed pistachios.',
     'Garni de crème de pistache et parsemé de pistaches concassées.',
     'Fan favourite', '#7c9440', '#e5ead3'),
    ('oatmeal-chocolate-chunk', 'Oatmeal Chocolate Chunk', 'Avoine et chocolat',
     'Chewy oats, brown sugar and dark chocolate chunks.',
     'Flocons d’avoine moelleux, cassonade et gros morceaux de chocolat noir.',
     'New', '#8a5a2b', '#efe0cc'),
    ('cookies-and-cream', 'Cookies & Cream', 'Biscuits et crème',
     'Vanilla dough loaded with chocolate cookie pieces, a white chocolate drizzle and a mini chocolate sandwich cookie on top.',
     'Pâte à la vanille garnie de morceaux de biscuits au chocolat, d’un filet de chocolat blanc et d’un mini biscuit sandwich au chocolat.',
     'New', '#2f2a2b', '#e8e4e2'),
    ('apple-snickerdoodle', 'Apple Snickerdoodle', 'Snickerdoodle aux pommes',
     'Soft and thick with tender apple pieces, rolled in cinnamon sugar before baking.',
     'Épais et moelleux, avec des morceaux de pomme, roulé dans le sucre à la cannelle avant la cuisson.',
     'New', '#a8562a', '#f4dccb'),
]

FLAVOURS += [
    ('lemon-drop', 'Lemon Drop', 'Bouchées au citron',
     'Small, soft lemon cookies finished with a smooth lemon glaze.',
     'Petits biscuits tendres au citron, recouverts d’un glaçage lisse au citron.',
     '', '#c2a21e', '#f6f0cf'),
    ('lemon-blueberry', 'Lemon Blueberry', 'Citron et bleuets',
     'Bright lemon dough packed with blueberries and finished with a lemon glaze drizzle.',
     'Pâte au citron remplie de bleuets, avec un filet de glaçage au citron.',
     '', '#4a4f8a', '#e3e4ef'),
    ('lemon-ricotta', 'Lemon Ricotta', 'Ricotta et citron',
     'Small, cake-like ricotta cookies with lemon zest and a lemon glaze.',
     'Petits biscuits moelleux à la ricotta, au zeste de citron et au glaçage au citron.',
     '', '#b59a2c', '#f4efd9'),
    ('almond-amaretti', 'Almond Amaretti', 'Amaretti aux amandes',
     'Chewy almond cookie rolled in icing sugar and topped with a whole almond.',
     'Biscuit moelleux aux amandes roulé dans le sucre glace et garni d’une amande entière.',
     '', '#8f6a4a', '#f1ebe3'),
]
NUTS = {'pistachio', 'almond-amaretti', 'salted-pistachio', 'nutella'}

# Catalog groups (wholesale catalog filters)
CATEGORIES = [
    ('classic', 'Classics', 'Classiques'),
    ('stuffed', 'Stuffed', 'Fourrés'),
    ('glazed', 'Glazed & drizzled', 'Glacés et nappés'),
    ('specialty', 'Specialty', 'Spécialités'),
]
CATEGORY = {
    'salted-chocolate-chunk': 'classic', 'oatmeal-chocolate-chunk': 'classic', 'apple-snickerdoodle': 'classic', 'salted-pistachio': 'classic',
    'nutella': 'stuffed', 'pistachio': 'stuffed',
    'cookies-and-cream': 'glazed', 'lemon-drop': 'glazed', 'lemon-blueberry': 'glazed', 'lemon-ricotta': 'glazed',
    'almond-amaretti': 'specialty',
}

# Item codes (Shopify SKU for a single wrapped cookie)
SKU = {
    'salted-chocolate-chunk': 'LDN-SCC-1', 'nutella': 'LDN-NUT-1', 'pistachio': 'LDN-PIS-1',
    'oatmeal-chocolate-chunk': 'LDN-OAT-1', 'cookies-and-cream': 'LDN-CNC-1', 'apple-snickerdoodle': 'LDN-ASD-1',
    'lemon-drop': 'LDN-LDR-1', 'lemon-blueberry': 'LDN-LBL-1', 'lemon-ricotta': 'LDN-LRC-1',
    'almond-amaretti': 'LDN-AMA-1', 'salted-pistachio': 'LDN-SPI-1',
}

# Small cookies, sold by the dozen
SMALL = {'almond-amaretti', 'lemon-drop', 'lemon-ricotta'}
CATEGORIES.append(('small', 'By the dozen', 'À la douzaine'))
CATEGORY.update({h: 'small' for h in SMALL})
SKU.update({'almond-amaretti': 'LDN-AMA-12', 'lemon-drop': 'LDN-LDR-12', 'lemon-ricotta': 'LDN-LRC-12'})

# Prices (CAD) kept in Shopify; never shown in the wholesale catalog. (amount, unit)
PRICE = {h: (4.50, 'cookie') for h, *_ in FLAVOURS}
PRICE.update({
    'pistachio': (5.00, 'cookie'),
    'nutella': (4.50, 'cookie'),
    'almond-amaretti': (36.00, 'dozen'),
    'lemon-ricotta': (36.00, 'dozen'),
    'lemon-drop': (32.00, 'dozen'),
})

# Net weight per cookie
WEIGHT = {'en': '4.5 oz (128 g)', 'fr': '4,5 oz (128 g)'}          # regular cookies
WEIGHT_SMALL = {'en': '0.5 oz (14 g)', 'fr': '0,5 oz (14 g)'}     # small cookies, sold by the dozen
WEIGHT_4PACK = {'en': '18 oz (510 g)', 'fr': '18 oz (510 g)'}
GRAMS, GRAMS_DOZEN = 128, 170
WEIGHT_TRAY = {'en': '54 oz (1.54 kg)', 'fr': '54 oz (1,54 kg)'}   # 12 regular cookies

# Storage: 2-3 days at room temperature, fridge or freezer for longer. Some cookies must be refrigerated.
REFRIGERATE = {'apple-snickerdoodle', 'lemon-ricotta'}
STORAGE = {'en': 'Room temp 2–3 days', 'fr': '2–3 jours, temp. ambiante'}
STORAGE_COLD = {'en': 'Refrigerate', 'fr': 'Réfrigérer'}
KEEP_COLD = {'en': 'Keep refrigerated', 'fr': 'Garder au réfrigérateur'}
STORAGE_NOTE = {'en': 'Cookies keep 2–3 days at room temperature. For longer storage, keep them in the fridge or freezer. Apple Snickerdoodle and Lemon Ricotta must be kept refrigerated.',
                'fr': 'Les biscuits se conservent 2 à 3 jours à température ambiante. Pour une conservation prolongée, gardez-les au réfrigérateur ou au congélateur. Le Snickerdoodle aux pommes et le Ricotta et citron doivent être gardés au réfrigérateur.'}
