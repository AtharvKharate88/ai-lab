def forward_chain(rules, facts, query):
    facts = set(facts)
    print(f"Initial facts: {facts}")
    changed = True
    while changed:
        changed = False
        for premises, conclusion in rules:
            if all(p in facts for p in premises) and conclusion not in facts:
                facts.add(conclusion)
                print(f"Derived: {conclusion} (from {premises})")
                changed = True
    print(f"\nFinal facts: {facts}")
    return query in facts

rules = [
    (['Human', 'Mortal_condition'], 'Mortal'),
    (['Mortal', 'Has_soul'], 'Spiritual'),
    (['Human'], 'Mortal_condition'),
]

facts = ['Human', 'Has_soul']
query = 'Spiritual'

print("Rules:")
for premises, conclusion in rules:
    print(f"  {premises} => {conclusion}")
print()

result = forward_chain(rules, facts, query)
print(f"\nQuery '{query}' is {'TRUE' if result else 'FALSE'}")
