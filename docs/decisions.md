# Decisions and open questions

| Proposed default | Reason | Revisit when |
|---|---|---|
| Markdown handbook in the existing repository | One export includes the handbook and code | Review visibility and licensing before distribution |
| Feather #5691 for bench | Integrated display, USB and buttons | Outdoor and memory testing |
| Desktop core plus adapters | Reuse behavior across boards | Host and hardware tests diverge |
| Independent Di2 experiment | Protects first ride from integration delays | Direct events are verified |

Open — exact drivetrain firmware, available sensors, preferred mount, budget for a full prototype and final display technology.

For new decisions record date, alternatives, evidence, chosen option, consequence and trigger for reconsideration.

## 2026-12-24 · R01 freshness

Use a three-second cutoff for periodic values and explicit disconnects for event-driven readings. A universal cutoff would hide an unchanged gear on a long climb. The host tests cover the boundary and reconnect behavior. Revisit with actual sensor intervals in R03, R04 and R06.
