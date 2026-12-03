def print_models(unprinted_design, complited_models):
    while unprinted_design:
        current_design = unprinted_design.pop()
        print(f"printed model: {current_design}");
        complited_models.append(current_design);
        
        def showcomplitedmodels(complited_models):
            print("\nthe following design models have been printed:");
            for cm in complited_models:
                print(f"\t{cm}")
                
                unprinted_design =  ["nazi-germani", "cloade", "javascript", "typescript","batman", "spoderman"]
                complited_models = []
                
                print_models(unprinted_design[:], complited_models)
                showcomplitedmodels(complited_models)
                