---
id: order_questions
title: Order questions and delivery settings
start: onboarded
platforms: android,ios
nightly: false
turns: 35
---
## Goal
Sellers ask buyers up to 3 questions on every order (a typed answer, a choice, or a map pin). Add, validate and delete questions, and look at the Delivery screen.

## Steps
1. Sign in with e-mail. Open the avatar → "Settings" → "Order questions".
2. Read the empty state. Tap "Add a question".
3. Leave "Question" empty and tap "Save question". Read the message.
4. Type "QA Are you a shop or a customer?". Answer type "Choose from a list". In "Options (one per line)" type only "QA Shop". Tap "Save question" and read the message.
5. Add a second line "QA Customer". Turn "Required" on and read the text and warning. Tap "Save question".
6. Add a second question: "QA Drop a pin for delivery", answer type "Location", read the note, save.
7. Add a third: "QA Landmark near you", "Free text", save. Then try "Add a question" once more and read the message.
8. Open the first question ("Edit question"), turn "Required" off, save.
9. Delete all three QA questions: open each, "Delete", read "Delete this question?", tap "Delete question".
10. Back in Settings open "Delivery". Read it and go back without changing anything.

## Checks
- [order_questions-1] "Order questions" opens with "Ask up to 3 questions on every order…" and "No order questions" when empty.
- [order_questions-2] Saving with no label shows "Give the question a label. It is what the buyer reads."
- [order_questions-3] A choice with one option shows "A choice question needs at least 2 options, one per line."
- [order_questions-4] Answer types offered: "Free text", "Choose from a list", "Location".
- [order_questions-5] "Required" on shows "The order cannot be placed until this is answered." and the checkout warning.
- [order_questions-6] After saving, the question shows in the list with "Required" or "Optional" and its answer type.
- [order_questions-7] "Location" shows the note "Buyers drop a pin at checkout, or share their location on WhatsApp…".
- [order_questions-8] With 3 questions, adding a 4th is blocked with "That is all 3. Delete one to add another…".
- [order_questions-9] Editing and turning "Required" off is saved and shows "Optional" in the list.
- [order_questions-10] Deleting asks "Delete this question?" and the list is empty again at the end.
- [order_questions-11] "Delivery" opens with a title and no error card.

## Do not
- Delete only the questions this run created (they start with "QA"). Leave any other question alone.
- Do not add delivery areas, courier partners or a pickup address.
