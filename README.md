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
<p align="center"><sub>Last updated: <b>Dec 20, 2026</b> · 13 questions shown from the last 7 days</sub></p>

| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |
| --- | --- | --- | --- | --- | --- | --- |
| **Microsoft** | Software Engineer | System Design | Design a system that uses sampled production requests to detect behavioral differences in a candidate build before it receives live traffic: sample real production requests, replay the same requests against the old version and the new version, compare the responses and execution results on both sides, and flag behavior changes or potential bugs before the new version goes live. | [📖 Guide](https://www.linkjob.ai/interview-questions/microsoft-system-design-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 20 |
| **Meta** | Backend Engineer | Coding | Broken parts detection: given daily snapshots of the serial-numbered parts plugged into network devices ({day -> {device -> set of serials}}), find the broken parts that need to be returned to the vendor; a part moved to another device by a technician is not broken, and a device missing from a day's snapshot only means no data was collected. Follow-ups: what the service reports if it only wakes up on a random day, counting a part as broken only after it has been gone for K days, and what strategy you would use as the service owner. | [📖 Guide](https://www.linkjob.ai/interview-questions/meta-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 20 |
| **Bloomberg** | Software Engineer Intern | AI-Assisted Coding | AI-assisted coding loop: debug and extend an unfamiliar multi-file codebase alongside an unguarded AI coding assistant — stay in control of what the assistant modifies, write tests, and explain every change in both a small repo (Round 1) and a much larger codebase (Round 2). | [📖 Guide](https://www.linkjob.ai/interview-questions/bloomberg-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 19 |
| **Amazon** | Software Engineer (SDE Intern) | Coding | Noisy clients in API logs: given (timestamp, client_id, status_code) logs where status >= 500 is a failure, return clients in the order they first hit >= threshold failures within any window_seconds sliding window (each listed once); follow-ups cover out-of-order logs and O(n) space via time-window bucketing. | [📖 Guide](https://www.linkjob.ai/interview-questions/amazon-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 18 |
| **Amazon** | Software Engineer (SDE Intern) | Coding | Distribution center network: given a hierarchy of distribution centers as adjacency lists, find the closest common parent (LCA in an N-ary tree) of two given centers; follow-ups cover identical nodes and adding sub-connections that turn the tree into an unweighted or weighted graph (BFS / Dijkstra). | [📖 Guide](https://www.linkjob.ai/interview-questions/amazon-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 18 |
| **Google** | Software Engineer | Coding | Generate sequential license plates, then extend your solution as the interviewer adds follow-up requirements that make the approach more flexible. | [📖 Guide](https://www.linkjob.ai/interview-questions/google-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 17 |
| **Google** | Software Engineer | Coding | Car rental scheduling: find the minimum number of cars needed to cover a set of rentals (sorting + two pointers); follow-up changes the ask to returning the actual car assignments (min-heap). | [📖 Guide](https://www.linkjob.ai/interview-questions/google-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 17 |
| **Meta** | Software Engineer (E5) | System Design | Design a notification system that alerts ~1M users about a flash sale; expect deep dives on the fan-out service and queue handling. | [📖 Guide](https://www.linkjob.ai/interview-questions/meta-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 16 |
| **Meta** | Software Engineer (E5) | Coding | Merge k Sorted Lists, followed by an in-depth discussion of heap memory management. | [📖 Guide](https://www.linkjob.ai/interview-questions/meta-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 16 |
| **Microsoft** | Senior Software Engineer | System Design | Build a simulation system for ads allocation: assign by priority (precompute/sort for large data), track ads already placed on a page to avoid mutually exclusive ads, and partition by page id when the data cannot fit in memory. | [📖 Guide](https://www.linkjob.ai/interview-questions/microsoft-system-design-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 15 |
| **Stripe** | Software Engineer | Integration | Payment reconciliation in 4 parts (integration round): reconcile payment records via API calls and finish with a final report function; candidates report running out of time. | [📖 Guide](https://www.linkjob.ai/interview-questions/stripe-integration-round/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 15 |
| **Stripe** | Software Engineer | Bug Bash | Bug bash: you are dropped into an unfamiliar codebase with failing tests and must diagnose what is broken and find the underlying root cause, like an on-call debugging session. | [📖 Guide](https://www.linkjob.ai/interview-questions/stripe-integration-round/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 14 |
| **Databricks** | Software Engineer | Systems Programming | Multithreaded log writer: implement concurrent log writing, choose the right concurrency primitives, start and stop a thread pool, then optimize it. | [📖 Guide](https://www.linkjob.ai/interview-questions/databricks-system-design-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 14 |
<!-- TABLE_END -->
