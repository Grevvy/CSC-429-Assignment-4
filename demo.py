from kb_loader import load_rules
from engine import ForwardChainingEngine

def demo_scenario_1():
    print("\n" + "="*70)
    print("DEMO SCENARIO 1: Premium Business Traveler")
    print("="*70)
    print("\nUser Profile:")
    print("- High budget (>$1200)")
    print("- Needs portability")
    print("- Requires long battery life")
    print("- Travels frequently")
    
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["budget_high", "portable", "long_battery", "travel_often"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    
    print("\nRECOMMENDATIONS:")
    for rec in results["recommendations"]:
        print(f"  - {rec.replace('_', ' ').title()}")
    
    print("\nSPECIFICATIONS:")
    for spec in results["specs"]:
        print(f"  - {spec.replace('_', ' ').title()}")
    
    print(f"\n{len(engine.trace)} rules fired")
    print("="*70)

def demo_scenario_2():
    print("\n" + "="*70)
    print("DEMO SCENARIO 2: Creative Professional")
    print("="*70)
    print("\nUser Profile:")
    print("- Creative work (video/photo editing)")
    print("- Needs portability")
    print("- Wants large screen")
    print("- Prefers macOS")
    print("- High budget")
    
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["creative_work", "portable", "large_screen", "pref_os_macos", "budget_high", "long_battery"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    
    print("\nRECOMMENDATIONS:")
    for rec in results["recommendations"]:
        print(f"  - {rec.replace('_', ' ').title()}")
    
    print("\nSPECIFICATIONS:")
    for spec in results["specs"]:
        print(f"  - {spec.replace('_', ' ').title()}")
    
    print(f"\n{len(engine.trace)} rules fired")
    print("="*70)

def demo_scenario_3():
    print("\n" + "="*70)
    print("DEMO SCENARIO 3: Budget Student")
    print("="*70)
    print("\nUser Profile:")
    print("- Low budget (<$500)")
    print("- Office work only")
    print("- Needs portability")
    print("- Prefers Linux")
    
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["budget_low", "office_only", "portable", "pref_os_linux"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    
    print("\nRECOMMENDATIONS:")
    for rec in results["recommendations"]:
        print(f"  - {rec.replace('_', ' ').title()}")
    
    print("\nSPECIFICATIONS:")
    for spec in results["specs"]:
        print(f"  - {spec.replace('_', ' ').title()}")
    
    print(f"\n{len(engine.trace)} rules fired")
    print("="*70)

def demo_scenario_4():
    print("\n" + "="*70)
    print("DEMO SCENARIO 4: Pro Gamer")
    print("="*70)
    print("\nUser Profile:")
    print("- High budget")
    print("- Gaming focus")
    print("- Needs AI acceleration")
    
    rules = load_rules("kb/laptop_rules.json")
    engine = ForwardChainingEngine(rules)
    
    facts = ["budget_high", "gaming", "needs_ai_accel"]
    engine.assert_facts(facts)
    engine.run()
    
    results = engine.conclusions()
    
    print("\nRECOMMENDATIONS:")
    for rec in results["recommendations"]:
        print(f"  - {rec.replace('_', ' ').title()}")
    
    print("\nSPECIFICATIONS:")
    for spec in results["specs"]:
        print(f"  - {spec.replace('_', ' ').title()}")
    
    print(f"\n{len(engine.trace)} rules fired")
    print("="*70)

if __name__ == "__main__":
    print("\n" + "="*70)
    print(" "*15 + "EXPERT SYSTEM DEMO - LAPTOP ADVISOR")
    print("="*70)
    
    demo_scenario_1()
    demo_scenario_2()
    demo_scenario_3()
    demo_scenario_4()
    
    print("\n" + "="*70)
    print("Demo complete! Run 'python main.py' for interactive mode.")
    print("="*70 + "\n")
