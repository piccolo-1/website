# Putting Les délices Nadia on Shopify

Everything happens in your Shopify admin. Do the steps in this order.

## 1. Import the products

**Products → Import → Add file → `products.csv`**. Tick **Overwrite products with matching handles**, then **Import products**.

If you imported an older version before, delete these old products afterwards (the import doesn't remove them):
Chocolate Stuffed, Pistachio Stuffed, Cinnamon Sugar, White Chocolate Glazed, Blueberry Glazed, Cinnamon Roll, Ricotta Lemon.

This creates 11 flavours,
three ready-made boxes and the **Build your own box** product with sizes 4, 6 and 12.
Cookie prices and weights are set. The box prices ($16 / $24 / $42, and $16 / $24 / $44 for build-your-own) are placeholders: change them on each box.

Tags control the site:
- `flavour` puts a product in the wholesale catalog, the box builder and the packaging mockups.
  Flavour products never show a price on the site: buyers request pricing.
- `cat-classic`, `cat-stuffed`, `cat-glazed`, `cat-small` set the catalog filter group.
- `size-small` marks the cookies sold by the dozen.
- `contains-nuts` adds the tree-nut warning in the catalog.
- `keep-refrigerated` adds a "Keep refrigerated" line in the catalog (Apple Snickerdoodle, Lemon Ricotta).
- `box` puts it in the ready-made boxes on the Shop page (these do show prices).
- `badge-best-seller`, `badge-fan-favourite`, `badge-most-gifted`, `badge-new` add a badge.

## 2. Add the photos

Open each product and upload its photo from the `photos` folder (each file is named after its product).
Until a product has a photo, the theme shows the matching bundled photo, so the site never looks empty.

## 3. Create two collections

**Products → Collections → Create collection**, as *Automated* collections:

| Title | Condition |
|---|---|
| Flavours | Product tag is equal to `flavour` |
| Boxes | Product tag is equal to `box` |

Keep the titles exactly as shown, so their web addresses are `flavours` and `boxes`.
In **Flavours**, set **Sort** to **Manually** and drag the cookies into the order you want (Salted Chocolate Chunk, Salted Pistachio, Nutella, …).

## 4. Create the Shop page (retail orders)

**Online Store → Pages → Add page.** Title it **Shop**, leave the content empty, and under
**Theme template** choose **page.shop**. Save. This is the separate page with the gift boxes and the
build-your-own box; the homepage links to it.

## 5. Upload the theme

**Online Store → Themes → Add theme → Upload zip file → `les-delices-nadia-theme.zip`**.
Click **Customize** to check it, then **Publish** when you're happy.

In **Customize** you can change photos, the catalog specs (net weight), the spec
table rows, the numbers, your phone and address,
and the footer links (Instagram, TikTok, LinkedIn, policies).

## 6. Add the catalog PDFs

**Content → Files → Upload files** and upload `les-delices-nadia-catalog-en.pdf` and
`les-delices-nadia-catalog-fr.pdf`. Copy each file's link, then in **Customize → Wholesale catalog**
paste them into *English PDF link* and *French PDF link*. The download button appears once a link is set.

## 7. Turn on French

1. **Settings → Languages → Add language → French**, then **Publish** it.
   All the site's own text is already translated, and the EN | FR switch appears in the menu bar.
2. Install Shopify's free **Translate & Adapt** app to translate your products:

| English | French |
|---|---|
| Salted Chocolate Chunk | Chocolat & fleur de sel |
| Salted Pistachio | Pistache et fleur de sel |
| Nutella | Nutella |
| Pistachio | Pistache |
| Oatmeal Chocolate Chunk | Avoine et chocolat |
| Cookies & Cream | Biscuits et crème |
| Apple Snickerdoodle | Snickerdoodle aux pommes |
| Lemon Drop | Bouchées au citron |
| Lemon Blueberry | Citron et bleuets |
| Lemon Ricotta | Ricotta et citron |
| Almond Amaretti | Amaretti aux amandes |
| The Taster | La Découverte |
| The Gift Box | La Boîte-cadeau |
| The Full Collection | La Collection complète |
| Build your own box | Composez votre boîte |

Also translate the spec table rows there (they're under the homepage's Retail & wholesale section).

## 8. Change any wording

**Online Store → Themes → ⋯ → Edit default theme content.** Pick English or French at the top and
edit any sentence on the site. No code needed.

## 9. Before you take orders

- **Settings → Taxes and duties:** add your GST/QST registration. Ask your accountant how sales tax
  applies to your baked goods.
- **Settings → Shipping and delivery:** set delivery rates and turn on local pickup if you offer it.
- **Settings → Store details:** the trade enquiry form and newsletter sign-ups are sent to your store's email.

## 10. Launch

1. **Settings → Plan:** pick a paid plan. A store can't go live on the free trial.
2. **Settings → Domains:** connect your domain (for example lesdelicesnadia.com) or buy one there, and set it as primary.
3. Place a test order: **Settings → Payments → Shopify Payments → Test mode**, buy a box, then turn test mode off.
4. **Online Store → Preferences → Password protection:** untick **Restrict access with a password** and save. The site is now live.

## Good to know

- Build-your-own-box orders show the chosen flavours on the order, for example
  `Salted Chocolate Chunk: 2`, `Pistachio: 4`.
- Wholesale buyers pick products in the catalog ("Add to inquiry") and send the pricing form. The
  products they picked arrive in the email as a *Products* line.
- Wholesale and retail buyers send the enquiry form. Shopify's built-in wholesale price lists need
  Shopify Plus; wholesale apps can add online wholesale ordering on other plans later.
