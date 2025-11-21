# Test Scenarios for Manual Testing

## Scenario 1: Premium Business Traveler
**Input Facts:**
- Budget: HIGH
- Portable: YES
- Long battery: YES
- Travel often: YES

**Expected Output:**
- Recommendation: premium_ultrabook
- Spec: battery_60wh_plus

---

## Scenario 2: Budget Student
**Input Facts:**
- Budget: LOW
- Office only: YES
- Portable: YES

**Expected Output:**
- Recommendation: budget_ultrabook

---

## Scenario 3: Pro Gamer
**Input Facts:**
- Budget: HIGH
- Gaming: YES

**Expected Output:**
- Recommendation: high_end_gaming_laptop

---

## Scenario 4: Mid-Range Gamer
**Input Facts:**
- Budget: MEDIUM
- Gaming: YES

**Expected Output:**
- Recommendation: midrange_gaming_laptop

---

## Scenario 5: Creative Professional
**Input Facts:**
- Creative work: YES
- Portable: YES
- Large screen: YES
- Budget: HIGH

**Expected Output:**
- Recommendation: premium_ultrabook (if travel/battery also YES)
- Specs: ram_16_plus, display_15_plus_color_accurate

---

## Scenario 6: AI/ML Developer
**Input Facts:**
- AI acceleration: YES
- Creative work: YES
- Portable: YES
- Budget: HIGH

**Expected Output:**
- Specs: gpu_with_tensor_cores, ram_16_plus
- Possibly: premium_ultrabook (if battery also YES)

---

## Scenario 7: Linux Developer
**Input Facts:**
- OS preference: Linux
- Office only: YES
- Budget: LOW
- Portable: YES

**Expected Output:**
- Recommendation: budget_ultrabook
- Spec: linux_friendly_hw

---

## Scenario 8: Mac User
**Input Facts:**
- OS preference: macOS
- Any other preferences

**Expected Output:**
- Spec: macos_required
- Plus any other relevant recommendations

---

## How to Run Tests

### Automated Tests:
```bash
python tests/test_cases.py
```

### Manual Interactive Test:
```bash
python main.py
```

Then answer the questions according to one of the scenarios above.
