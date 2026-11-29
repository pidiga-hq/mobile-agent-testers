---
id: catalog
title: Products: add, edit, variants, photo picker, remove
start: onboarded
platforms: android,ios
nightly: true
turns: 45
---
## Goal
Manage products like a seller: add one with a price, stock and sizes, open the photo picker, edit it, hide and show it, then remove it. Only the product this run created may be removed.

## Steps
1. Sign in with e-mail. Open "Tools" and tap "Products" (or type "Products" in "Find a tool").
2. Look at the list (2 "QA" products), the filter chips, then search "QA" and clear the search.
3. Tap the add button ("Add products"). Read the sheet, then tap "Type it in".
4. On "New product" tap "Save" with an empty name and read the message.
5. Fill "Name": "QA Agent Saree", "Price": 1299, "Stock": 3.
6. Turn on "Comes in sizes, colours or flavours". Option name "Size", choices "S, M" (as the hint "500 g, 1 kg" shows). Leave the per-choice prices blank.
7. Tap "Add photos", then "Choose from gallery". When the system picker opens, cancel it (no real photo needed). If a photo already exists in the gallery, you may pick one.
8. Tap "Save" and wait for "Product added". Find it in the list.
9. Open "QA Agent Saree" ("Edit product"), change the price to 1199, Save, and check the list shows the new price.
10. Press and hold the product tile: in the sheet tap "Hide", then use the "Hidden" filter chip to find it, press and hold again and tap "Show on store".
11. Press and hold it once more, tap "Remove product", read the question and tap "Remove".
12. Tap the "Change order" icon, look, and go back without saving.

## Checks
- [catalog-1] Products opens with the title "Products", a "Search products" box and chips "All", "On store", "Hidden", "No photo", "Sold out".
- [catalog-2] The list shows both onboarded products whose names start with "QA".
- [catalog-3] The add sheet "Add products" offers "Choose from gallery", "Take a photo" and "Type it in".
- [catalog-4] Saving with no name shows "Give the product a name." and stays on the form.
- [catalog-5] "Price" shows a ₹ prefix and "Stock" accepts only numbers.
- [catalog-6] The sizes switch shows "Option name", "Choices" and per-choice price and stock boxes ("Price for S").
- [catalog-7] "Choose from gallery" opens the phone's photo picker and cancelling returns to the form with the typed fields kept.
- [catalog-8] After Save a toast says "Product added" and "QA Agent Saree" appears in the list with ₹1,299 and "2 variants" (or the sizes).
- [catalog-9] After editing, the list shows ₹1,199 and a "Saved" toast appeared.
- [catalog-10] "Hide" shows "QA Agent Saree is hidden from your store" and the product appears under the "Hidden" chip.
- [catalog-11] "Remove product" asks "Remove QA Agent Saree?" and after "Remove" the toast "QA Agent Saree removed" shows and the product is gone.
- [catalog-12] The two onboarded QA products are still in the list at the end.

## Do not
- Remove only "QA Agent Saree" (the product this run created). Never remove, hide or edit the other products.
- Do not tap "Take a photo" on iOS (the Simulator has no camera). Do not tap "Enhance with Pidi" or "Fill from photo".
- Do not publish many products from "Choose from gallery" in the add sheet.
