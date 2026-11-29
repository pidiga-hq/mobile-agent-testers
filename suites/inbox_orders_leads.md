---
id: inbox_orders_leads
title: Chats, orders, leads and customers lists
start: onboarded
platforms: android,ios
nightly: false
turns: 35
---
## Goal
Look through the lists where customers show up: Chats, Orders (with Enquiries and Bookings), Leads and Customers. Check tabs, filters, search and empty states, and open one detail when a list has items.

## Steps
1. Sign in with e-mail. Tap the bottom tab "Chats". Tap each tab at the top ("All", "Needs you", "Pidi's on it").
2. If a chat exists, open it, read it, scroll, and go back without typing.
3. Tap the main tool tab after "+" (usually "Orders"). Look at the tabs ("Enquiries", "Bookings" if shown) and the status chips ("New", "Packing", "Sent", "Delivered", "Cancelled").
4. In the orders search type "QA zzz" and read the result, then clear the search.
5. If an order exists, open it, read it, and go back. Do not change its status.
6. Open "Tools" and tap "Leads". Switch the view between "List" and "Board".
7. Change the stage filter ("All stages" → "New") and the source chip ("All" → "WhatsApp"), then search "QA zzz". Use "Clear filters" if it shows.
8. If a lead exists, open it ("Lead"), read "Came from" and the "Call log", and go back.
9. Open "Tools" → "Customers", search "QA zzz", clear it.
10. Pull down to refresh on each list once.

## Checks
- [inbox_orders_leads-1] "Chats" shows the tabs "All" and "Needs you"; an empty list reads "No chats yet" with a line explaining where chats come from.
- [inbox_orders_leads-2] A chat thread opens and shows messages with times, and Back returns to the list.
- [inbox_orders_leads-3] The orders tab with no orders reads "No orders yet" and "Orders from WhatsApp, your store and Instagram show up here…".
- [inbox_orders_leads-4] Searching orders for "QA zzz" shows "No orders match “QA zzz”." and "Clear search" brings the list back.
- [inbox_orders_leads-5] "Enquiries" and "Bookings" (if shown) open with their own empty text, e.g. "No enquiries yet…" or "No upcoming appointments."
- [inbox_orders_leads-6] "Leads" opens; with no leads it reads "No leads yet".
- [inbox_orders_leads-7] "List" and "Board" switch the layout; the board shows lanes "New", "Talking", "Qualified", "Bought", "Closed".
- [inbox_orders_leads-8] Filters with no match show "No leads match" / "Try another stage, source or search." and "Clear filters" resets them.
- [inbox_orders_leads-9] "Customers" opens; an empty store reads "No customers yet", and a search with no match reads "Nobody matches".
- [inbox_orders_leads-10] Pull-to-refresh shows a spinner and the list comes back; no "did not load" error.

## Do not
- Never type in a chat's message box, never send, never tap "Take over", call or WhatsApp buttons.
- Never change an order's status ("The buyer gets an update on WhatsApp"), never cancel an order, never send a payment request.
- Never tap "Share your store". Never move a lead between stages.
