unprinted_design = ["nazi-germani", "cloade", "javascript", "typescript","batman", "spoderman"]
complited_design = []

while unprinted_design:
    current_design = unprinted_design.pop()
    print(f"printed model: {current_design}");
    complited_design.append(current_design)
    
    print("\nthe following design models have been printed: ");
    for cm in complited_design:
        print(f"\t{cm}")