# Analogy bank

Pick ONE world that fits how the system behaves, then map each part onto it.
These are starting points. Adapt them to the actual system rather than forcing
the system into the analogy.

## Choosing the world

| The system mostly... | Try |
|---|---|
| takes requests and returns results (web app, API) | **Restaurant** |
| receives, sorts and forwards things (message routing, integrations, webhooks) | **Post office / mail room** |
| stores and finds information (search, knowledge base, catalog) | **Library** |
| sells things and fulfils orders (e-commerce) | **Shop with a back warehouse** |
| watches things and raises alerts (monitoring, trading signals, scrapers) | **Security desk / weather station** |
| coordinates many workers or AI agents | **Office with a manager and specialists** |
| converts things step by step (media, data pipelines, build tools) | **Factory assembly line** |
| answers phone calls / chats (voice, chat bots) | **Call centre / front desk** |
| a tool people install and run themselves (CLI, library, plugin) | **Toolbox / kitchen appliance** |

## Common parts and their roles

| Part (engineer name) | Restaurant | Post office | Library | Where the analogy breaks |
|---|---|---|---|---|
| Website / app screen (frontend) | dining room and menu | the counter | reading room | it can be "open" in a million places at once |
| Server / API (backend) | kitchen | sorting room | librarians' office | works on thousands of orders at the same instant |
| Database | pantry and recipe book / order ledger | the records office | the stacks | it never forgets unless told to; copies can be kept elsewhere |
| Cache | the pass with dishes ready to go | pre-sorted bins for common addresses | the "popular" shelf | a ready copy can be slightly out of date |
| Authentication | host checking your reservation | ID check at the counter | library card | proves who you are, not what you may do; that's a separate check |
| Background jobs / queue | prep cooks working ahead | overnight sorting shift | returns cart processed later | the customer usually isn't waiting on them |
| Scheduled jobs (cron) | the morning delivery routine | the daily collection run | nightly reshelving | runs even when no one is around |
| Webhook (incoming) | a supplier phoning to say a delivery arrived | a courier dropping off a parcel unannounced | a branch library sending a note | it's another company's computer calling ours automatically |
| Third-party API | a specialist supplier (bakery that delivers bread) | a partner courier | inter-library loan | if the supplier is down, that dish is off the menu |
| Payment provider (Stripe) | the card machine company | — | — | card details go to them, never to us |
| AI model (OpenAI, Claude, local LLM) | a talented contract chef who follows written instructions | a translator in the back room | a research assistant | it can be confidently wrong; it's paid per use |
| Config / environment variables | the house rules pinned in the kitchen | the routing rulebook | the library's policies | change the rules and behavior changes with no new code |
| Logs / monitoring | the manager's notebook | the tracking system | the loan log | only useful if someone reads them |
| Tests / CI | the taste test before a dish goes out | spot checks on outgoing mail | checking a book is shelved right | they catch known kinds of mistakes, not all mistakes |
| Deployment / hosting | the building and its landlord | the premises | the building | rented, and the landlord can raise the rent |

## AI-agent and tool systems

| Part | Office world |
|---|---|
| Orchestrator / router | the office manager who decides who handles each job |
| Agent | a staff member with a job description |
| Tool / plugin / MCP server | the equipment a staff member can use (phone, filing cabinet, calculator) |
| Prompt / instructions | the written job description and house style |
| Memory / vector store | the shared filing system, organized by topic instead of by name |
| Skills | the binders of standard procedures on the shelf |

## Pitfalls

- Don't stack analogies ("the kitchen is like a factory that..."). Pick one.
- Don't let the analogy imply things the system doesn't do (a "manager" that
  actually just follows a lookup table; say so).
- Readers outside your culture may not share the reference. Restaurants, post
  offices and libraries travel well. Sports metaphors don't.
