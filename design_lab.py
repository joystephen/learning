print("We're learning Designing")

print("-----------------------")

class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

class UserRepository:
    def save(self, user: User):
        print("Saving user to DB (Postgres)")

class EmailService:
    def send_welcome(self, user: User):
        print(f"Sending welcome email to {user.email}")

"""
If these functionalities exist inside 1 class => Class more complex, unnecessary changes to whole class needed.

3 class approach better here than 2 - save thingy in seperate class [than inside User class].

Both designs [2 classes and 3 classes] might require changing one place for a simple DB swap, but the 3-class approach gives you cleaner separation,
testability, reuse, easier swapping, and safer scaling—all of which matter for production code and SDE-3 interviews.
Use 2-class for short throwaway scripts; always prefer repository + domain + services for anything real.

"Create as many classes as necessary, but as few as possible."

 You add a class only when complexity justified it.
 
 A class should have only one reason to change - Uncle Bob
 
 Every class should have one reason to exist — but not every reason deserves its own class.
 
------------------------------------------------------------------------------------------------------------------------

Part 1 — Conceptual Clarity

Q1. How does "one reason to change" relate to SRP:

Imagine your class is a drawer in your desk.
If you put pens, receipts, and snacks in the same drawer — any time you want to reorganize one of those things, you’ll disturb the others.
SRP says: one drawer for pens, one for snacks, one for receipts.
That’s “one reason to change.”

Q2 — Coupling & Cohesion (the “why” behind SRP) - Little out of scope

Q3. — SRP vs Separation of Concerns (SoC)

They sound similar, but they operate at different levels.

| Aspect     | SRP                                 | Separation of Concerns (SoC)                                    |
| ---------- | ----------------------------------- | ------------------------------------------------------------------- |
| Scope      | Class-level (micro)                 | Module / Layer-level (macro)                                        |
| Definition | Each class has one reason to change | Each layer/module deals with a distinct aspect of the system        |
|   Goal     | High cohesion                       | Clear boundaries between system parts                               |
| Example    | Separate `EmailService` from `User` | Separate Presentation Layer (UI) from Business Logic and Data Layer |

SRP applies within a layer → how you design your classes.
SoC applies between layers → how you organize the system.

Q4 — Can SRP apply to Functions? (Yes ✅)

❌ Example (violates SRP)
def process_order(order):
    validate(order)
    save_to_db(order)
    send_email(order)

✅ Better
def validate_order(order): ...
def save_order(order): ...
def notify_user(order): ...

def process_order(order):
    validate_order(order)
    save_order(order)
    notify_user(order)
    
Q5 — How SRP violations increase bug-surface area? - Self-explanatory really

Q6 - You refactor two responsibilities into two classes — but they share 80 % identical code.
Are you still following SRP, or are you over-engineering?
Explain the trade-off.

Obviously keep the common functionality together, SRP ≠ “split everything.” It means split only when the reasons to change differ.

------------------------------------------------------------------------------------------------------------------------
⚙️ Part 2 — Practical Scenarios

Q7 - A ReportGenerator class reads DB data, formats PDF, and emails it.

    Identify its distinct responsibilities.
    Propose a better design (class names + 1-line responsibilities).
    Which design patterns could help if you later add Excel and HTML formats?

Little out of scope right now [Revisit after Factory, Singleton, etc...

Q8 - In a Django view, you:

    Validate request input, Query DB, Send an email, Return JSON
    Point out where SRP is violated and how you’d reorganize it without over-splitting files.
    
    Come back again later
    
Q9 - You’re writing a PaymentProcessor that calculates taxes, converts currencies, and calls Stripe’s API.
Break this down using SRP. Which modules would you create?

Don’t make a class per currency. Make a single CurrencyConverter (or ExchangeRateService) that uses external rates and policies. Break responsibilities:
TaxCalculator — rule/region-specific tax logic (strategy per jurisdiction).
CurrencyService — fetches & caches exchange rates, converts amounts, handles rounding/precision.
PaymentGatewayAdapter — handles communication with Stripe (adapter pattern).
PaymentProcessor/Orchestrator — uses TaxCalculator + CurrencyService + PaymentGatewayAdapter to complete the flow.

Q10 - Suppose a logger both writes to console and to a file. Does it violate SRP? When would you split those behaviors?

Little out of scope honestly

Q11 - A function loads configuration from YAML and validates the schema. Combine SRP with pragmatism — would you separate them? Why or why not?

Need more context for me & little out of scope
------------------------------------------------------------------------------------------------------------------------
Part - 3 - Code Reviews
Q12 - Q14 - Code reviews and dependant to the level of thinking you're doing really 
------------------------------------------------------------------------------------------------------------------------
Part 4 — System-Level Perspective (SRP in Architecture)

Q15 - In a microservice-based system, what’s the service-level version of SRP? Give an example.

Answer (tight):
At the microservice level, SRP means “each service should own a single business capability or bounded context” — a single reason to change at the service boundary. 
That maps to Domain-Driven Design’s bounded contexts: Auth, Billing, Orders, Notifications, Search, etc.

Concrete example:
1. Auth Service: handles signup, login, OAuth tokens, password resets.
2. Billing Service: handles invoices, payments, refunds, subscriptions.

If tax rules change, only Billing should change; if login UX changes, only Auth should.

Q16 - Your Notification Service handles Email, SMS, and Push. When should you split these into separate services vs keeping them under one?
Explain how you’d reason about it using SRP.

My answer: keep common functionality together, separate different reasons to change — on the right track.

A better answer is a bit out of scope.

Q17 - Your User Service also generates monthly PDF invoices for users. Is that an SRP violation? Why or why not?
How would you restructure the architecture if it grows?

Answer: Generating invoices can be an SRP violation at service level if the responsibility mixes user account concerns with billing concerns. 
Generally: If invoice generation is simple, rare, and tightly coupled to user data, keeping it in UserService is OK initially.
           If invoices have independent complexity (scheduling, storage, tax rules, retries, heavy CPU for PDF generation, analytics), 
           move it to a Billing/Invoice Service.
           
Q18 - You’re in a team review — a teammate says, “This SRP refactor adds too many classes and services. It’s over-engineering.”
    How would you convince them it’s worth doing?  What measurable or experiential points would you bring up?
    
    My answer: responsibilities & reasons to change — right, but be tactical.
    
    How you argue:
    Show measurable pain: demos of recent bugs, time-to-change, PR churn, or incidents caused by coupling.
    Show cost/benefit: estimate development time now vs. future time saved (e.g., “We spent 4 dev-days fixing DB-induced bugs; extracting repo would avoid 80% of those”).
    Propose incremental plan: small extract + tests + CI for one piece (low-risk).
    Show rollback path: make change behind feature flag or as a new module; if it fails, revert easily.
    Provide examples: cite recent incidents or similar refactors that reduced onboarding time, bugs, or improved testing throughput.
    
Q19 - When is it okay to intentionally violate SRP? Give two concrete, real-world examples where strict SRP hurts rather than helps.
    
    Example 1: A one-off migration script or analytics ad-hoc script that you’ll run once. Introducing extra classes/services increases 
    overhead and slows you down. Keep a simple script that mixes IO + transformation.
    
    Example 2: Might be justified for Latency reasons 

Q20 - How does SRP make testing, CI/CD, and feature rollouts easier in large-scale systems?

    1. Unit tests are focused and fast: smaller classes/modules with single responsibility mean unit tests cover narrow behavior and run quickly.
    2. Smaller surface for mocking: services can mock a repository or adapter easily — tests don’t need heavy setup.
    3. Faster CI runs & clearer failures: small modules make CI faster; failing tests point to a narrow piece of code.
    4. Independent deploys / smaller blast radius: when services are split by responsibility, a failing deploy affects fewer users and can be rolled back independently.
    5. Safer DB migrations: if persistence concerns are centralized, migrations are less risky.
    6. Feature flags / canary: SRP enables deploying new behavior behind flags in isolated modules and canarying safely.
    
    ------------------------------------------------------------------------------------------------------------------------

Handy Checklist: When to split a class/service (use in interviews)

    Does it have a different reason to change? → split.
    Is it required to scale independently? → split.
    Does it require different SLAs or failure isolation? → split.
    Will it be worked on by a different team or have a different deploy cadence? → split.
    Is the split low-cost now (wiring + tests) and high-benefit later? → split.
    Is this a one-off script or performance-critical hot path? → maybe keep together.
    
    SRP Trade-offs (in short):
        SRP improves clarity, testability, and reduces ripple effects of change.
        But overdoing it causes class explosion, premature abstraction, and slower development.
        Too many micro-classes make debugging harder and add boilerplate.
        Apply SRP strictly in evolving or complex domains, but relax it for MVPs or stable scripts.
        In short: SRP is a scalability tool, not a religion — use it in proportion to volatility.
"""



"""
Open/Closed Principle (OCP) - Open for Extension & Closed for Modification [It's contextual - depends on which class we've made into the center of attraction]

You should be able to add new behavior without modifying the existing, tested, stable code.

    ❌ The Wrong way (violates OCP)
    def play_sound(animal_type):
        if animal_type == "dog":
            print("Bark")
        elif animal_type == "cat":
            print("Meow")
        else:
            print("Unknown animal")
            
    Problem:
    If tomorrow you add Cow, you have to modify the play_sound() function.
    That’s a violation of OCP — your system isn’t “closed for modification”.
    
    When you see this pattern: it means your system is not extensible yet. Every "if" is a future modification.
        if type == X: do_this
        elif type == Y: do_that
        
🧭 Architectural Rule of Thumb: In every system, choose what must remain stable, and design everything else to be pluggable around it.

    ✅ The Right way (compliant OCP)
    
    class Animal:
        def make_sound(self):
            # No enforcement — but we expect subclasses to override this
            raise NotImplementedError("Subclasses must implement make_sound()")
    
    # Subclasses extending behavior
    class Dog(Animal):
        def make_sound(self):
            return "Bark"
    
    class Cat(Animal):
        def make_sound(self):
            return "Meow"
    
    class Cow(Animal):
        def make_sound(self):
            return "Moo"
    
    def play_sound(animal):
        print(animal.make_sound())
    
    # Example usage
    if __name__ == "__main__":
        animals = [Dog(), Cat(), Cow()]
        for a in animals:
            play_sound(a)

    If tomorrow you add:
    
    class Snake(Animal):
        def make_sound(self):
            return "Hiss"

    You’ve extended the behavior, not modified existing code. ✅
    
    | Concept    | SRP                         | OCP                      |
    | ---------- | --------------------------- | ------------------------ |
    | Core idea  | One reason to change        | Extend without modifying |
    | Nature     | Conceptual / judgment-based | Structural / code-based  |
    | Feels like | Architecture hygiene        | Plugin flexibility       |
    | Goal       | Clarity                     | Scalability              |
    | Difficulty | Harder to reason            | Easier to visualize      |

    
🧩 Why OCP is easier to grasp than SRP
    -> It’s visual and tangible
        
    OCP deals with adding new things, not breaking old ones.
    You can see it:
    ➡️ Add new class → Everything still works.
    It’s a very concrete pattern — you add a Cow or a new PaymentGateway, and nothing else changes.
        
    SRP, on the other hand, forces you to think more philosophically:
        
    “Does this class have one reason to change?”
    That’s abstract. You have to imagine “reasons for change” in your head.
    So SRP = more judgment-based.
    OCP = more visible and code-level.
        
    -> OCP gives instant feedback

    You can test OCP easily: Whereas with SRP, there’s no immediate “yes/no” test — it’s about how cleanly responsibilities are separated.
    
    | Principle | Mental Model                                       |
    | --------- | -------------------------------------------------- |
    | **SRP**   | Keep drawers organized — each holds one category   |
    | **OCP**   | Add more drawers without rebuilding the whole desk |
    
    | Concept    | SRP                         | OCP                      |
    | ---------- | --------------------------- | ------------------------ |
    | Core idea  | One reason to change        | Extend without modifying |
    | Nature     | Conceptual / judgment-based | Structural / code-based  |
    | Feels like | Architecture hygiene        | Plugin flexibility       |
    | Goal       | Clarity                     | Scalability              |
    | Difficulty | Harder to reason            | Easier to visualize      |
    
    | Question | Key Insight                                                                  |
    | -------- | ---------------------------------------------------------------------------- |
    | Q1       | Open for adding behavior, closed for modifying existing behavior             |
    | Q2       | OCP is defensive — protects stable code from regression when adding features |
    | Q3       | SRP = *why* to change; OCP = *how* to extend safely                          |
    | Q4       | `if`/`elif` = modification red flag                                          |
    | Q5       | Polymorphism is the mechanism enabling OCP                                   |
    | Q6       | Strict OCP slows early development — use when feature behavior stabilizes    |
    
    Question — Trade-offs of strict OCP in fast-moving startups
    
    OCP isn’t free — it comes with overhead:
    
    You need more abstractions (interfaces, base classes, factories). That adds code complexity and extra files.
    Early on, your product changes daily — abstractions may freeze code too early, slowing iteration.
    
    In startups or MVP phases: It’s okay to violate OCP temporarily for speed. Once the feature stabilizes and stops changing
     frequently → then you refactor toward OCP.
    
    Analogy:
    OCP is like building plug points in your wall.
    Don’t over-engineer sockets for every possible appliance before you even know which ones you’ll use.
    
    In interviews:
    “In fast-moving teams, we sometimes postpone OCP abstraction until the behavior stabilizes. Premature extensibility can hurt agility.”
    
    Come back to OCP when you finished brushing up Factory, Singleton, etc... design patterns
    
    Question -> OCP at Service Boundaries

        Idea: A service should expose stable contracts (closed) while allowing new behaviors via plugins/strategies/config (open).
        Closed (stable): Public API (endpoints, schemas), core workflow/orchestrators, domain invariants.
        Open (extensible): Providers/adapters/strategies registered via config.
        
        Example — Payments:
        Closed: POST /pay, idempotency, fraud checks, receipt issuance.
        Open: Gateways (Stripe, Razorpay, PayPal) as strategies behind a Gateway interface; wired by tenant/config.
        
        Example — Notifications:
        Closed: /notify contract, dedupe, retries, DLQ, auditing.
        Open: Channels (Email/SMS/Push/Slack) as pluggable adapters.
    
    Question -> Plugin Architecture
        
        Goal: Add features by dropping new plugins, no core edits.
        Core (closed): Plugin host, lifecycle, sandboxing, API surface, event bus.
        Open: Plugins implementing well-defined extension points (commands, views, exporters).
    
        Example: Report system loads PdfExporter, HtmlExporter from a registry; host never changes.
    
    Question -> Event-Driven Extension (OrderCreated)
    
        Design: Core service publishes events; consumers subscribe independently.
        Closed: Order Service domain + “publish OrderCreated” contract (event schema/versioning).
        Open: New consumers (Email, Analytics, Loyalty) subscribe to topic/stream.
        Pipeline: Order Service → Event Bus (Kafka/SNS) → Multiple Consumers.
"""

"""
Liskov Substitution Principle(LSP):

    You can't put contradictory behavior in a Parent class & it's subclass.
    
    When you define a parent class (or interface), you’re not just sharing methods — you’re setting expectations for how they behave.
    
    ⚠️ Example of a contradiction (LSP violation):
    class Bird:
        def fly(self):
            print("Flying!")
    
    class Penguin(Bird):
        def fly(self):
            raise Exception("I can't fly!")  # Contradiction 🚫
            
            
    The parent says: “Every Bird can fly.”
    The subclass says: “I’m a Bird, but I can’t fly.”
    
    That’s contradictory behavior → LSP broken.
    
    ✅ Example of non-contradictory design (LSP compliant)
    
    class Bird:
        pass
    
    class FlyingBird(Bird):
        def fly(self):
            print("Flying!")
    
    class Penguin(Bird):
        def swim(self):
            print("Swimming!")
    
    Here, Bird doesn’t promise fly() at all. Each subclass extends logically: 
    1. FlyingBird promises “can fly” ✅ 
    2. Penguin promises “can swim” ✅
    
    Neither FlyingBird nor Penguin contradict their Parent

    “A subclass should extend, not contradict, the behavior of its parent. If a subclass invalidates the assumptions of the parent, inheritance was the wrong relationship.”
    
    Q1. What are preconditions and postconditions, and how can changing them in a subclass break LSP?
    A1. A subclass shouldn’t make the preconditions stricter or the postconditions weaker.
    
        class Bird:
            def fly(self): 
                print("Flying!")
        class Eagle(Bird):
            def fly(self, wind_speed):
                if wind_speed < 20:
                    raise Exception("Need strong wind!")  # ❌ Stricter precondition
                    
        Now code that works with a Bird breaks when given an Eagle, because Eagle.fly() suddenly demands more conditions than Bird.fly() ever did.

        class Bird:
            def fly(self): 
                return "Flying at altitude 100m"
        class Penguin(Bird):
            def fly(self): 
                return "Still on ground"  # ❌ Weaker postcondition
                
        The subclass weakens the result — breaking expectations.
        
    Q2. How LSP relates to OCP (using the Bird example)
    A2. Think of LSP as behavioral consistency & OCP as safe extensibility.
    
    🪶 Bird Example:
    You design Bird and write make_it_fly(bird: Bird) once.
    Tomorrow you extend it by adding Penguin (an extension → OCP idea).
    But Penguin.fly() throws an exception (contradiction → LSP violation).
    
    What happens? 
    Your existing stable code (make_it_fly) breaks, even though you only added a subclass.
    That means you didn’t extend safely — you modified behavior in a way that ripples upward.
    
    👉 So violating LSP breaks OCP automatically
    
    LSP isn’t about errors — it’s about honesty. Your subclass should mean what the parent meant, not just “work without crashing.”
    
    Q3. How can violating LSP between modules or APIs break systems?
    A3. Example:
        PaymentService → API promises: { "status": "success", "charge_id": "<string>" }
        WalletService (subtype) sometimes returns "status": "done" instead of "success".
    
    Now every client built for the base contract crashes or mis-parses → LSP violation at the API level.
    
    ✅ Stable systems treat public contracts like parent classes: new implementations must not contradict existing expectations.
    
    Q4 — Why do interfaces / protocols help enforce LSP better than deep inheritance?
    A4 - Little of scope right now - ✅ Interfaces encourage contract-based design rather than code-reuse design.
    
    Q5 - LSP in a Duck-Typed Language (Python)
    A5 - Duck typing: “If it looks like a duck, swims like a duck, and quacks like a duck — it’s a duck.”
        In Python, we don’t care what type an object is — we only care if it behaves correctly when used.
    
        Python doesn’t enforce inheritance; it enforces behavioral compatibility.
    
    Q6 - Why does LSP push architects toward composition over inheritance?
    A6 - Because composition isolates behavior instead of inheriting assumptions. When you compose, you depend on capabilities, not parent promises.

        class Bird:
            def __init__(self, flyer=None, swimmer=None):
                self.flyer = flyer
                self.swimmer = swimmer

    Different birds plug in behaviors; no risk of contradicting a superclass contract.
    Inheritance couples you to one “truth”; composition lets you mix safe, independent modules.

    ✅ Composition = flexible + LSP-safe.
    Inheritance = brittle + prone to contract drift.
    
    Q7 — How does LSP connect to testing (contract tests)?
    A7 - Little out of scope
    
    Q8 - LSP and API evolution
    A8 - When you version APIs (v1, v2), LSP says: “Clients written for v1 should still work with v2 unless they opt into new features.”
        Breaking fields, changing response shapes, or altering error semantics = LSP violation between API versions.
        
    Q9 — When is it okay to intentionally violate LSP?
    A9 - Even good engineers bend rules sometimes. LSP can be relaxed when the system’s context justifies it — usually for testing, performance, or prototyping.

    Q10 — How to refactor a legacy codebase that violates LSP 
    A10 - 1️⃣ Identify contradictions 2️⃣ Extract smaller, behaviorally consistent interfaces 3️⃣ Migrate consumers gradually 4️⃣ Replace inheritance with composition where possible 5 ️⃣ Add contract tests

    Q11 — How adhering to LSP improves scalability and QA 
    A11 - ✅ Unified Testing: one suite of tests works for all subclasses/implementations.
          ✅ Plugin Extensibility: new modules drop in safely.
          ✅ Code Reuse: less conditional logic across layers.
          ✅ Fewer Regressions: fewer assumptions break across modules.

    In short, LSP ensures that “adding new implementations” never breaks existing behavior — which is the ultimate scalability promise of good design.

    Q12 — LSP in Modern System Design (beyond classes)
    A12 - At scale, LSP = backward compatibility. In APIs, new versions should not break existing clients.
        In Microservices, alternate implementations (e.g., v2 Billing Service) must behave like v1 from the client’s perspective.
        In Databases, schema evolution (e.g., nullable → non-nullable) breaks assumptions → LSP violation at data-contract level.
        ✅ Microservices, APIs, classes, even SQL schemas — they all share one idea: If I swap the new version for the old one, the system should still work.


    “A subtype must tell no lies about what it can do.”

    “If you can swap one implementation for another without surprising the caller — you’re LSP-compliant.”

    LSP goes hand in hand with OCP
    ⚙️ Why LSP and OCP are like twin principles
        They both exist to make extension safe
        OCP says: “You should be able to extend behavior without modifying existing code.”
        LSP says: “You can only extend safely if your new subclass behaves like the original.”

        In other words:
        OCP = You may add new classes.
        LSP = But only if those classes don’t break old expectations.

        So — you can’t truly satisfy OCP unless you’re also satisfying LSP.
        OCP gives the freedom to extend; LSP ensures that freedom doesn’t blow things up. 💣

        OCP = “Allow extension.”
        LSP = “Ensure extensions behave safely and consistently.”

        class Bird:
            def fly(self): 
                print("Flying!")

        class Penguin(Bird):
            def fly(self): 
                raise Exception("Can't fly!")
    
        You extended the system by adding a new subclass Penguin → ✅ OCP done right.
        But your subclass broke the parent contract (no safe fly()) → ❌ LSP violation.
        That violation defeats OCP, because your extension made the stable code (make_it_fly) unsafe.
        So, OCP was obeyed syntactically but broken semantically.
        And LSP is what ensures that “safe-to-extend” actually means “safe.”

        OCP = “Allow extension.”
        LSP = “Ensure extensions behave safely and consistently.”

    System design translation
        At a system level:
            OCP = You can replace a component with a new version without editing other systems.
            LSP = The new component must still honor the old contract, so clients don’t fail.

        That’s why API versioning, interface segregation, and protocol contracts all come straight out of OCP + LSP combined.
        “LSP is the behavioral foundation that makes OCP possible. You can’t be open for extension if your extensions break the rules of substitution.”
        “OCP lets you add things. LSP ensures those things don’t break trust.”
"""