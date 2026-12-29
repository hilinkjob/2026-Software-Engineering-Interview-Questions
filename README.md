# Daily Software Engineering Interview Questions by Linkjob.ai

This repository tracks recently reported Software Engineering interview questions at major North American tech companies.

While this repository includes only a fraction of available interview questions, we invite you to explore the comprehensive guides at [https://www.linkjob.ai/interview-questions/](https://www.linkjob.ai/interview-questions/). **Linkjob AI is an AI interview assistant that helps you get through interviews more smoothly.**

<p align="center">
  <a href="https://www.linkjob.ai/?utm_source=github&utm_medium=repo&utm_campaign=swe">
    <img src="./static/img/linkjob-cta.svg" alt="Try Linkjob.ai — Real-Time AI Interview Assistant" width="600">
  </a>
</p>

---

<div align="center">
<h4>
Only interview questions added in the last 7 days are listed due to capacity constraints.
<br>
For a complete list, click the following link below:
</h4>
<a href="https://www.linkjob.ai/interview-questions/?utm_source=github&utm_medium=full_list&utm_campaign=swe">
    <img src="./static/img/full-guides-cta.svg" alt="See the complete list of interview guides on Linkjob.ai">
</a>
</div>

---

## Daily Interview Question List

<!-- TABLE_START -->
<p align="center"><sub>Last updated: <b>Dec 29, 2026</b> · 9 questions shown from the last 7 days</sub></p>

| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |
| --- | --- | --- | --- | --- | --- | --- |
| **Uber** | Software Engineer | Technical Screen (Coding) | 60-minute coding screen: Uber Eats collects restaurant listings from Uber Eats, DoorDash and Grubhub, and the same physical restaurant can appear once per app or even twice on the same app with slightly different names and coordinates. Given helpers for name similarity (word-level Jaccard score, 0-100) and haversine distance in meters, implement group_stores(stores, name_threshold, max_distance_m) that groups the listings so each group is one real-world restaurant (two listings match when their names are similar enough and they are within the distance threshold). Follow-up: how would you optimize it for a very large number of restaurants? | [📖 Guide](https://www.linkjob.ai/interview-questions/uber-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 29 |
| **OpenAI** | Software Engineer | Technical Screen (Coding + System Design) | Phone screen with two questions: (1) coding: compare poker hands - given a number of hands, rank them by hand type first and, when the types tie, compare by card rank, handling the many edge cases; (2) system design: the Power Grid design problem. | [📖 Guide](https://www.linkjob.ai/interview-questions/openai-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 29 |
| **Amazon** | Software Engineer (SWE II) | Phone Screen + Virtual Onsite (Coding x3, System Design) | SWE II loop coded in a plain text editor with no code execution: phone screen on returning the K most viewed product IDs from a sequence of product views (like LeetCode 347, ties broken by ascending ID, follow-up to implement Quickselect); onsite coding rounds on (1) Two Sum returning all value pairs, with follow-ups allowing duplicates and allowing the sum to differ from the target by up to D, (2) case-insensitive keyword-prefix ad search that keeps each ad's highest matching score and returns the top ads by score (prefix part similar to LeetCode 1268), and (3) attending the maximum number of non-overlapping meetings and returning which ones (similar to LeetCode 435); plus a system design round for a popular-products ranking on the Amazon homepage with hundreds of millions of daily view events, a P99 latency of a few milliseconds, and no homepage slowdown if the service fails. | [📖 Guide](https://www.linkjob.ai/interview-questions/amazon-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 28 |
| **Google** | Software Engineer (L4) | Onsite (Coding x2) | Two 45-minute L4 onsite coding rounds: (1) given a shift schedule of [name, start, end] entries, return the merged schedule as time intervals listing everyone on shift during each interval (e.g., Mary 10-40 and John 30-50 -> Mary 10-30, Mary+John 30-40, John 40-50; clarify whether to include gaps); and (2) LeetCode 1101 (earliest moment everyone becomes friends) with follow-ups adding an unfriend operation and limiting the distance between any two people to at most k. | [📖 Guide](https://www.linkjob.ai/interview-questions/google-l4-interview-experience/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 27 |
| **Vanta** | Senior Software Engineer | Virtual Onsite (System Design / Coding / AI Coding) | Five-round virtual onsite: (1) design a metrics pipeline for DAU/MAU, top viewed pages by URL, and subscription funnel conversion rate (fixed vs. tumbling windows, streaming, bitset, reconciliation); (2) implement a global line-level deduplication tool like uniq preserving order, both in-memory and out-of-core; and (3) AI-assisted coding extending a ~1,200-line document CRUD service with read/edit permissions and a tree-based sharing model where revoking a user revokes their entire subtree. | [📖 Guide](https://www.linkjob.ai/hub/how-to-use-ai-interview-co-pilot-in-system-design/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 26 |
| **DoorDash** | Software Engineer | Onsite (System Design / AI Coding / Debugging) | Open-book virtual onsite loop: (1) design a food reviews and weekly rewards program for a food delivery app; (2) build a production-ready refund workflow for food delivery orders in an AI-assisted coding round; and (3) debug a 'Random Pick Dasher' service, covering dependency failures and production readiness. | [📖 Guide](https://www.linkjob.ai/interview-questions/doordash-hackerrank-questions/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 25 |
| **Rippling** | Senior Software Engineer | AI-Assisted Coding & System Design | AI-assisted full-stack coding: implement future-dated changes in an employee management system across frontend and backend, designing the data model and edge cases first; follow-ups cover back-dated changes, concurrency, idempotency, and scaling. Onsite also included designing an aggregated newsfeed system like Google News. | [📖 Guide](https://www.linkjob.ai/interview-questions/rippling-hackerrank-online-assessment-questions/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 24 |
| **Intuit** | Staff+ Software Engineer | Technical Screen / System Design | Design a smart door lock backend for short-term rental properties: schedule temporary access by property and time window for guests, cleaners, and maintenance staff who may hold different roles across multiple properties and management companies, handling offline locks, access logs, and same-day turnover flows, then live-code one business flow. | [📖 Guide](https://www.linkjob.ai/interview-questions/intuit-hackerrank-oa/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 24 |
| **ByteDance** | Senior Software Engineer (PICO, San Jose) | Technical Screen | Two technical screen whiteboard problems: (1) given 3D coordinates (x, y, z) of a line segment AB and an off-line point P, find the perpendicular distance from P to AB; (2) in C++, given a binary tree with weighted edges, implement a function to find the distance between any two nodes. | [📖 Guide](https://www.linkjob.ai/interview-questions/tiktok-interview-process/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 23 |
<!-- TABLE_END -->
