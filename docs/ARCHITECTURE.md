# Expert System Architecture

## System Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERACTION                         │
│                           (main.py)                              │
└──────────────────────────────┬──────────────────────────────────┘
                               │
                               │ Collects facts via questions
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                     INITIAL FACTS (Working Memory)               │
│  [budget_high, portable, long_battery, creative_work, ...]      │
└──────────────────────────────┬──────────────────────────────────┘
                               │
                               │ assert_facts()
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                   FORWARD CHAINING ENGINE                        │
│                        (engine.py)                               │
│                                                                  │
│  ┌────────────────────────────────────────────────────┐        │
│  │  1. Find all rules that can fire                   │        │
│  │     (can_fire: all antecedents in facts)           │        │
│  └────────────────────────────────────────────────────┘        │
│                               │                                  │
│                               ▼                                  │
│  ┌────────────────────────────────────────────────────┐        │
│  │  2. Select highest priority rule                   │        │
│  │     (priority-based conflict resolution)           │        │
│  └────────────────────────────────────────────────────┘        │
│                               │                                  │
│                               ▼                                  │
│  ┌────────────────────────────────────────────────────┐        │
│  │  3. Fire rule: add consequent to facts             │        │
│  │     Record in trace for explanation                │        │
│  └────────────────────────────────────────────────────┘        │
│                               │                                  │
│                               ▼                                  │
│  ┌────────────────────────────────────────────────────┐        │
│  │  4. Repeat until no more rules can fire            │        │
│  └────────────────────────────────────────────────────┘        │
│                                                                  │
└──────────────────────────────┬──────────────────────────────────┘
                               │
                               │ run() complete
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DERIVED FACTS (Results)                       │
│  recommendations: [premium_ultrabook]                            │
│  specs: [ram_16_plus, display_15_plus_color_accurate]          │
│  trace: [rule1, rule2, rule3, ...]                             │
└──────────────────────────────┬──────────────────────────────────┘
                               │
                               │ conclusions()
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FORMATTED OUTPUT                            │
│  📋 LAPTOP RECOMMENDATIONS                                       │
│  ⚙️  RECOMMENDED SPECIFICATIONS                                  │
│  🔥 RULES FIRED (explanation)                                   │
└─────────────────────────────────────────────────────────────────┘
```

## Knowledge Base Structure

```
┌─────────────────────────────────────────────────────────────────┐
│              kb/laptop_rules.json (10 Rules)                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Rule 1: Premium Ultrabook                                      │
│  ┌──────────────────────────────────────────────────┐          │
│  │ IF:   [budget_high, portable, long_battery]      │          │
│  │ THEN: recommend:premium_ultrabook                │          │
│  │ PRIORITY: 5                                       │          │
│  └──────────────────────────────────────────────────┘          │
│                                                                  │
│  Rule 2: Student Light Office                                   │
│  ┌──────────────────────────────────────────────────┐          │
│  │ IF:   [budget_low, office_only, portable]        │          │
│  │ THEN: recommend:budget_ultrabook                 │          │
│  │ PRIORITY: 4                                       │          │
│  └──────────────────────────────────────────────────┘          │
│                                                                  │
│  ... (8 more rules)                                             │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                               │
                               │ load_rules() via kb_loader.py
                               ▼
                        [Rule objects]
```

## Data Structures

### Rule Object
```python
@dataclass
class Rule:
    antecedents: List[str]    # Conditions that must be true
    consequent: str           # Conclusion to derive
    priority: int = 0         # For conflict resolution
    name: str = ""           # Human-readable name
```

### Engine State
```python
class ForwardChainingEngine:
    rules: List[Rule]         # All available rules
    facts: Set[str]           # Working memory (dynamic)
    trace: List[Dict]         # Execution history
```

## Example Inference Chain

```
Initial Facts: [budget_high, portable, long_battery, creative_work]

Step 1: Check all rules
  ✓ Premium Ultrabook CAN FIRE (all antecedents satisfied)
  ✓ Creative Work Portable RAM CAN FIRE
  
Step 2: Select highest priority
  → Premium Ultrabook (priority 5) FIRES FIRST
  
Step 3: Add consequent to facts
  facts += recommend:premium_ultrabook
  
Step 4: Check rules again
  ✓ Creative Work Portable RAM CAN FIRE
  
Step 5: Fire next rule
  → Creative Work Portable RAM (priority 3) FIRES
  
Step 6: Add consequent
  facts += spec:ram_16_plus
  
Step 7: No more rules can fire
  → DONE

Final Facts: [
  budget_high, portable, long_battery, creative_work,
  recommend:premium_ultrabook, spec:ram_16_plus
]
```

## File Dependencies

```
main.py
  ├─→ kb_loader.py
  │     └─→ engine.py (Rule class)
  │     └─→ kb/laptop_rules.json
  └─→ engine.py (ForwardChainingEngine)

tests/test_cases.py
  ├─→ engine.py
  └─→ kb_loader.py
       └─→ kb/laptop_rules.json

demo.py
  ├─→ engine.py
  └─→ kb_loader.py
       └─→ kb/laptop_rules.json
```

## Fact Taxonomy

```
USER INPUT FACTS
├─ Budget Facts
│  ├─ budget_low (<$500)
│  ├─ budget_medium ($500-$1200)
│  └─ budget_high (>$1200)
│
├─ Usage Facts
│  ├─ portable
│  ├─ long_battery
│  ├─ gaming
│  ├─ creative_work
│  ├─ office_only
│  └─ needs_ai_accel
│
├─ Display Facts
│  └─ large_screen
│
├─ Travel Facts
│  └─ travel_often
│
└─ OS Facts
   ├─ pref_os_windows
   ├─ pref_os_macos
   └─ pref_os_linux

DERIVED FACTS
├─ Recommendations (recommend:*)
│  ├─ recommend:premium_ultrabook
│  ├─ recommend:budget_ultrabook
│  ├─ recommend:midrange_gaming_laptop
│  └─ recommend:high_end_gaming_laptop
│
└─ Specifications (spec:*)
   ├─ spec:ram_16_plus
   ├─ spec:display_15_plus_color_accurate
   ├─ spec:battery_60wh_plus
   ├─ spec:macos_required
   ├─ spec:gpu_with_tensor_cores
   └─ spec:linux_friendly_hw
```

## Algorithm Pseudocode

```
FORWARD CHAINING ALGORITHM:

function run():
    changed = True
    while changed:
        changed = False
        fireable = []
        
        for each rule in rules:
            if can_fire(rule):
                add rule to fireable
        
        if fireable is not empty:
            sort fireable by priority (descending)
            selected_rule = fireable[0]
            
            add selected_rule.consequent to facts
            record selected_rule in trace
            changed = True

function can_fire(rule):
    all_antecedents_met = True
    for each antecedent in rule.antecedents:
        if antecedent not in facts:
            all_antecedents_met = False
            break
    
    consequent_new = rule.consequent not in facts
    
    return all_antecedents_met AND consequent_new
```

---

This architecture demonstrates:
- ✅ Clear separation of concerns
- ✅ Data-driven design (rules in JSON)
- ✅ Modular components
- ✅ Extensible structure
- ✅ Standard AI inference pattern
