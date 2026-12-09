---
title: Jira Knows Every Ticket. Nobody Knows the Plan.
date: 2026-12-09
category: Product Development
tags: Roadmap, Prioritization, Jira, Product Management
image: /assets/img/blog-idea-ranking-board-dark.webp
image_alt: An idea ranking board in dark mode: ranked idea cards grouped into coloured quarter boxes under a month timeline, with a parking lot row below
excerpt: Jira is great at tracking tickets, but no tool plugged into it gives a clear overview of the work ahead. So I built a single-page board that shows the order, the quarters and the parking lot on one screen.
---

Here's a question I get every week: *“So what are we doing next quarter?”*

It sounds simple. It should take ten seconds to answer. Instead, it usually takes a meeting.

## The problem

Every piece of work is in Jira. Every epic, every story, every bug, every status. Jira knows *everything*.

And still, no tool connected to Jira gives a good overview of the work to be done. I’ve tried a lot of them. Here’s what keeps going wrong:

- **Boards show status, not priority.** A Kanban board tells you what’s *in progress*. It doesn’t tell you what matters most, or what comes after.
- **Timelines show dates, not order.** Gantt-style views put a start and end date on every bar. The plan looks precise, and it’s out of date by Thursday.
- **Roadmap add-ons mirror the backlog.** They draw a prettier picture of the same epic hierarchy. If the backlog is a mess, the roadmap is a coloured mess.
- **Ideas without tickets don’t exist.** Half of the roadmap conversation is about things nobody has written a ticket for yet. In Jira, they’re invisible.
- **The workarounds go stale.** So we build a spreadsheet. Then a slide. Then another slide. A month later, nobody knows which one is the truth.

The result? Everybody has a piece of the picture. Nobody has the picture.

## What I actually needed

When I wrote down what I wanted, the list was short:

- **One screen.** The whole plan, readable in thirty seconds.
- **A ranking, not a schedule.** There is exactly one #1. Then a #2. No ties, no “everything is high priority.”
- **Quarters drawn around the order**, not dates stamped on every card.
- **Room for ideas without a ticket.**
- **A parking lot.** An honest place for “not now”, still visible, out of the order.
- **Colour by theme**, so you see the balance of the plan at a glance.
- **Moving something is a drag**, not a form.

## The solution: an idea ranking board

So I built one. It’s a single web page with two rows: **Roadmap** and **Parking lot**.

**[Try the live demo →](/demo/idea-ranking/)** It runs in your browser with sample ideas. Drag things around, add your own, break it. Nothing leaves your device.

![The idea ranking board in light mode, with the same cards, quarters and month timeline](/assets/img/blog-idea-ranking-board-light.webp)

Here’s how it works:

- **Every card is an idea**, with a title, a short note, a category, and optional details: a Jira ticket key, a dependency, a team, a size (S to XL) and a status with a coloured dot.
- **Cards are ranked left to right.** The number above each card is its rank. Drag a card along the row to change its rank, or down to the parking lot to set it aside.
- **Quarters wrap around the cards.** Each quarter is a coloured box around a run of consecutive ideas, labelled like “Q3 Oct–Dec 26 · 6 ideas”. Move a boundary by dragging a card across it, or with the little arrows on the label.
- **A month timeline runs across the top**, lined up with the quarters, with a dot on the current month.
- **Colour means category.** The filter chips at the top show how many ideas sit in each theme. Click one and everything else fades out.
- **The parking lot has no quarters**, on purpose. It’s where good ideas wait without pretending to be scheduled.

It’s a single HTML file. No server, no login, no plugin to approve. The board saves itself in the browser, and you can export it to JSON to share it or keep a copy. It comes in dark and light mode, because some of us present on projectors.

## Why a ranking beats a schedule

The magic isn’t the colours. It’s the constraint.

When everything is in one row, you **can’t** have two #1s. Putting something at #3 means pushing something else to #4, and everybody can see it. The trade-off is out in the open, not hidden in a backlog filter.

The quarter labels do the rest. “Q3 · 9 ideas” for a team that ships four a quarter is a conversation you have *now*, not in September.

And the parking lot makes “no” feel less like a rejection. The idea is still on the board. It just isn’t in the order.

## Jira still does the work

This isn’t a Jira replacement. Jira stays the source of truth for **execution**: tickets, sprints, who’s doing what. The board is the source of truth for **order**: what comes next, and why.

The ticket key on each card is the bridge between the two. Next on my list: reading each card’s status straight from Jira through that key, without ever letting Jira decide the order.

Want to see it for yourself? **[Open the idea ranking demo](/demo/idea-ranking/)**.

> A plan nobody can read in thirty seconds isn’t a plan. It’s a filing system.
