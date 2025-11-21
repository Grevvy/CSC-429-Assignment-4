from kb_loader import load_rules
from engine import ForwardChainingEngine

KB_PATH = "kb/laptop_rules.json"

def collect_initial_facts():
    facts = []
    print("\n=== Laptop Advisor Expert System ===\n")
    print("Please answer the following questions (y/n):\n")
    
    print("--- Budget ---")
    if input("Is your budget LOW (<$500)? (y/n): ").lower().startswith("y"):
        facts.append("budget_low")
    elif input("Is your budget MEDIUM ($500-$1200)? (y/n): ").lower().startswith("y"):
        facts.append("budget_medium")
    elif input("Is your budget HIGH (>$1200)? (y/n): ").lower().startswith("y"):
        facts.append("budget_high")
    
    print("\n--- Usage ---")
    if input("Is portability important? (y/n): ").lower().startswith("y"):
        facts.append("portable")
    if input("Do you need long battery life? (y/n): ").lower().startswith("y"):
        facts.append("long_battery")
    if input("Will you use it for gaming? (y/n): ").lower().startswith("y"):
        facts.append("gaming")
    if input("Will you do creative work (video/photo editing)? (y/n): ").lower().startswith("y"):
        facts.append("creative_work")
    if input("Is it for office work only? (y/n): ").lower().startswith("y"):
        facts.append("office_only")
    if input("Do you need AI acceleration? (y/n): ").lower().startswith("y"):
        facts.append("needs_ai_accel")
    
    print("\n--- Display ---")
    if input("Do you need a large screen (15\"+ )? (y/n): ").lower().startswith("y"):
        facts.append("large_screen")
    
    print("\n--- Travel ---")
    if input("Do you travel often with your laptop? (y/n): ").lower().startswith("y"):
        facts.append("travel_often")
    
    print("\n--- Operating System ---")
    if input("Do you prefer Windows? (y/n): ").lower().startswith("y"):
        facts.append("pref_os_windows")
    elif input("Do you prefer macOS? (y/n): ").lower().startswith("y"):
        facts.append("pref_os_macos")
    elif input("Do you prefer Linux? (y/n): ").lower().startswith("y"):
        facts.append("pref_os_linux")
    
    return facts

def main():
    rules = load_rules(KB_PATH)
    print(f"Loaded {len(rules)} rules from knowledge base.\n")
    
    initial_facts = collect_initial_facts()
    
    engine = ForwardChainingEngine(rules)
    
    engine.assert_facts(initial_facts)
    
    print("\n--- Running inference engine... ---\n")
    engine.run()
    
    results = engine.conclusions()
    
    print("\n" + "="*50)
    print("=== RESULTS ===")
    print("="*50 + "\n")
    
    if results["recommendations"]:
        print("LAPTOP RECOMMENDATIONS:")
        for rec in results["recommendations"]:
            print(f"  - {rec.replace('_', ' ').title()}")
    else:
        print("No specific laptop recommendations.")
    
    if results["specs"]:
        print("\nRECOMMENDED SPECIFICATIONS:")
        for spec in results["specs"]:
            print(f"  - {spec.replace('_', ' ').title()}")
    
    if engine.trace:
        print("\nRULES FIRED (in order):")
        for i, fired in enumerate(engine.trace, 1):
            print(f"  {i}. {fired['rule_name']}")
            print(f"     IF: {', '.join(fired['antecedents'])}")
            print(f"     THEN: {fired['consequent']}")
    
    print("\n" + "="*50)
    print(f"Total facts derived: {len(engine.facts)}")
    print(f"Total rules fired: {len(engine.trace)}")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()
