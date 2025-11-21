from dataclasses import dataclass
from typing import List, Set, Dict, Any

@dataclass
class Rule:
    antecedents: List[str]
    consequent: str
    priority: int = 0
    name: str = ""

class ForwardChainingEngine:
    def __init__(self, rules: List[Rule]):
        self.rules = rules
        self.facts: Set[str] = set()
        self.trace: List[Dict[str, Any]] = []

    def assert_facts(self, initial: List[str]) -> None:
        """Store initial facts into the working memory."""
        self.facts.update(initial)

    def can_fire(self, rule: Rule) -> bool:
        """Return True if all antecedents are true and consequent not yet known."""
        all_antecedents_satisfied = all(ant in self.facts for ant in rule.antecedents)
        consequent_not_known = rule.consequent not in self.facts
        return all_antecedents_satisfied and consequent_not_known

    def run(self) -> None:
        """Implement the forward chaining loop."""
        changed = True
        while changed:
            changed = False
            fireable_rules = [rule for rule in self.rules if self.can_fire(rule)]
            
            if fireable_rules:
                fireable_rules.sort(key=lambda r: r.priority, reverse=True)
                rule_to_fire = fireable_rules[0]
                
                self.facts.add(rule_to_fire.consequent)
                
                self.trace.append({
                    "rule_name": rule_to_fire.name,
                    "antecedents": rule_to_fire.antecedents,
                    "consequent": rule_to_fire.consequent
                })
                
                changed = True

    def conclusions(self) -> Dict[str, List[str]]:
        """Return separated results (recommendations, specs, other facts)."""
        results = {
            "recommendations": [],
            "specs": [],
            "other": []
        }
        
        for fact in self.facts:
            if fact.startswith("recommend:"):
                results["recommendations"].append(fact.replace("recommend:", ""))
            elif fact.startswith("spec:"):
                results["specs"].append(fact.replace("spec:", ""))
            else:
                results["other"].append(fact)
        
        return results
