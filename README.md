# Expert System - Laptop Advisor

## Quick Start

```bash
python main.py          # Run the interactive system
python demo.py          # See example scenarios
python tests/test_cases.py  # Run all tests
```

## Project Status: COMPLETE

All requirements have been implemented and tested successfully.

### Files
| File | Description | Status |
|------|--------------|---------|
| `engine.py` | Core inference engine | Complete |
| `kb_loader.py` | Loads JSON knowledge base | Complete |
| `kb/laptop_rules.json` | Knowledge base (10 rules) | Complete |
| `main.py` | Interactive interface | Complete |
| `demo.py` | Demo scenarios | Complete |
| `tests/` | Test suite (10 tests) | All passing |
| `docs/` | Complete documentation | Available |

---

## Your Tasks

1. **Implement the inference logic**
   - Complete `can_fire()`, `run()`, and `conclusions()` in `engine.py`.

2. **Expand the knowledge base**
   - Add at least **9 more rules** to `kb/laptop_rules.json`.

3. **Complete `main.py`**
   - Load rules.
   - Collect user facts.
   - Run inference.
   - Display recommendations and which rules fired.

4. **(Optional) Bonus**
   - Implement explanations: *“Why”* and *“How”* reasoning.
   - Add uncertainty or confidence factors.

---

## Example Run (after completion)

```
=== Laptop Advisor Expert System ===

Please answer the following questions (y/n):

--- Budget ---
Is your budget HIGH (>$1200)? (y/n): y

--- Usage ---
Is portability important? (y/n): y
Do you need long battery life? (y/n): y

--- Running inference engine... ---

==================================================
=== RESULTS ===
==================================================

LAPTOP RECOMMENDATIONS:
  - Premium Ultrabook

RECOMMENDED SPECIFICATIONS:
  - Battery 60Wh Plus

RULES FIRED (in order):
  1. Premium Ultrabook
     IF: budget_high, portable, long_battery
     THEN: recommend:premium_ultrabook
  2. Travel Battery
     IF: travel_often, long_battery
     THEN: spec:battery_60wh_plus
==================================================
