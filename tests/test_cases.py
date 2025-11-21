"""
Test cases for the Expert System
Each test includes input facts and expected outputs
"""

from engine import ForwardChainingEngine, Rule
from kb_loader import load_rules

def test_premium_ultrabook():
    """Test case 1: Premium Ultrabook recommendation"""
    print("\n=== Test 1: Premium Ultrabook ===")
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    # Input facts
    facts = ["budget_high", "portable", "long_battery"]
    engine.assert_facts(facts)
    engine.run()
    
    # Expected output
    results = engine.conclusions()
    assert "premium_ultrabook" in results["recommendations"], "Should recommend premium_ultrabook"
    print("✓ PASSED: Premium ultrabook recommended correctly")
    return True

def test_budget_student():
    """Test case 2: Budget student laptop"""
    print("\n=== Test 2: Budget Student Laptop ===")
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["budget_low", "office_only", "portable"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    assert "budget_ultrabook" in results["recommendations"], "Should recommend budget_ultrabook"
    print("✓ PASSED: Budget ultrabook recommended correctly")
    return True

def test_gaming_laptop():
    """Test case 3: Gaming laptop (medium budget)"""
    print("\n=== Test 3: Mid-Range Gaming Laptop ===")
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["gaming", "budget_medium"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    assert "midrange_gaming_laptop" in results["recommendations"], "Should recommend midrange gaming laptop"
    print("✓ PASSED: Mid-range gaming laptop recommended correctly")
    return True

def test_pro_gaming():
    """Test case 4: Pro gaming laptop"""
    print("\n=== Test 4: Pro Gaming Laptop ===")
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["gaming", "budget_high"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    assert "high_end_gaming_laptop" in results["recommendations"], "Should recommend high-end gaming laptop"
    print("✓ PASSED: High-end gaming laptop recommended correctly")
    return True

def test_creative_work():
    """Test case 5: Creative work with multiple specs"""
    print("\n=== Test 5: Creative Work Laptop ===")
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["creative_work", "portable", "large_screen"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    assert "ram_16_plus" in results["specs"], "Should require 16GB+ RAM"
    assert "display_15_plus_color_accurate" in results["specs"], "Should require large color-accurate display"
    print("✓ PASSED: Creative work specs recommended correctly")
    return True

def test_traveler():
    """Test case 6: Frequent traveler"""
    print("\n=== Test 6: Frequent Traveler ===")
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["travel_often", "long_battery"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    assert "battery_60wh_plus" in results["specs"], "Should require 60Wh+ battery"
    print("✓ PASSED: Travel battery spec recommended correctly")
    return True

def test_macos_preference():
    """Test case 7: macOS preference"""
    print("\n=== Test 7: macOS Preference ===")
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["pref_os_macos"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    assert "macos_required" in results["specs"], "Should require macOS"
    print("✓ PASSED: macOS requirement set correctly")
    return True

def test_ai_acceleration():
    """Test case 8: AI acceleration needed"""
    print("\n=== Test 8: AI Acceleration ===")
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["needs_ai_accel"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    assert "gpu_with_tensor_cores" in results["specs"], "Should require GPU with tensor cores"
    print("✓ PASSED: AI acceleration spec recommended correctly")
    return True

def test_linux_office():
    """Test case 9: Linux for office work"""
    print("\n=== Test 9: Linux Office Work ===")
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["pref_os_linux", "office_only"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    assert "linux_friendly_hw" in results["specs"], "Should recommend Linux-friendly hardware"
    print("✓ PASSED: Linux-friendly hardware recommended correctly")
    return True

def test_complex_scenario():
    """Test case 10: Complex scenario with multiple rules firing"""
    print("\n=== Test 10: Complex Scenario ===")
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = [
        "budget_high", "portable", "long_battery",
        "creative_work", "large_screen", "travel_often"
    ]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    # Should have multiple recommendations and specs
    assert len(results["recommendations"]) > 0, "Should have recommendations"
    assert len(results["specs"]) > 0, "Should have specs"
    assert len(engine.trace) >= 3, "Should fire at least 3 rules"
    print(f"✓ PASSED: Complex scenario handled correctly ({len(engine.trace)} rules fired)")
    return True

def run_all_tests():
    """Run all test cases"""
    print("\n" + "="*60)
    print("RUNNING EXPERT SYSTEM TEST SUITE")
    print("="*60)
    
    tests = [
        test_premium_ultrabook,
        test_budget_student,
        test_gaming_laptop,
        test_pro_gaming,
        test_creative_work,
        test_traveler,
        test_macos_preference,
        test_ai_acceleration,
        test_linux_office,
        test_complex_scenario
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
        except AssertionError as e:
            print(f"✗ FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"✗ ERROR: {e}")
            failed += 1
    
    print("\n" + "="*60)
    print(f"TEST RESULTS: {passed} passed, {failed} failed out of {len(tests)} total")
    print("="*60 + "\n")
    
    return failed == 0

if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
