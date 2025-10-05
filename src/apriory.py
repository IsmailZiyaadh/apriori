import pandas as pd
from itertools import combinations
from collections import defaultdict

def load_data(filepath):
    df = pd.read_csv(filepath)
    df['Items'] = df['Items'].apply(lambda x: [item.strip() for item in x.split(',')])
    transactions = df['Items'].tolist()
    return transactions

# Step 2: Generate candidate itemsets of size 1
def create_C1(transactions):
    C1 = set()
    for transaction in transactions:
        for item in transaction:
            C1.add(frozenset([item.strip()]))
    return list(C1)

def calculate_support(itemsets, transactions, min_support, support_data):
    itemset_counts = defaultdict(int)
    for transaction in transactions:
        t_set = set(transaction)
        for itemset in itemsets:
            if itemset.issubset(t_set):
                itemset_counts[itemset] += 1

    num_transactions = len(transactions)
    frequent_itemsets = []

    for itemset, count in itemset_counts.items():
        support = count / num_transactions
        if support >= min_support:
            frequent_itemsets.append(itemset)
        support_data[itemset] = support

    return frequent_itemsets

# Generate new candidate itemsets of size k
def generate_candidates(frequent_itemsets, k):
    candidates = []
    len_f = len(frequent_itemsets)
    
    # For k=2, simply generate all pairs
    if k == 2:
        for i in range(len_f):
            for j in range(i + 1, len_f):
                candidates.append(frequent_itemsets[i] | frequent_itemsets[j])
        return candidates
    
    # For k>2, use the original approach
    for i in range(len_f):
        for j in range(i + 1, len_f):
            l1 = list(frequent_itemsets[i])
            l2 = list(frequent_itemsets[j])
            l1.sort()
            l2.sort()
            # Join sets if first k-1 items are equal
            if l1[:k-1] == l2[:k-1]:
                candidate = frequent_itemsets[i] | frequent_itemsets[j]
                candidates.append(candidate)
    return candidates

def apriori(transactions, min_support=0.05):
    support_data = {}
    C1 = create_C1(transactions)
    L1 = calculate_support(C1, transactions, min_support, support_data)
    L = [L1]
    k = 2
    while len(L[k-2]) > 0:
        Ck = generate_candidates(L[k-2], k)
        Lk = calculate_support(Ck, transactions, min_support, support_data)
        if not Lk:
            break
        L.append(Lk)
        k += 1
    return L, support_data

def generate_rules(frequent_itemsets, support_data, min_confidence=0.5, min_lift=1.0):
    rules = []
    for k_itemsets in frequent_itemsets[1:]:
        for itemset in k_itemsets:
            for i in range(1, len(itemset)):
                for antecedent in combinations(itemset, i):
                    antecedent = frozenset(antecedent)
                    consequent = itemset - antecedent
                    if len(consequent) == 0:
                        continue
                    support_itemset = support_data[itemset]
                    support_antecedent = support_data[antecedent]
                    support_consequent = support_data[consequent]
                    confidence = support_itemset / support_antecedent
                    lift = support_itemset / (support_antecedent * support_consequent)
                    if confidence >= min_confidence and lift >= min_lift:
                        rules.append((antecedent, consequent, confidence, lift))
    return rules

if __name__ == "__main__":
    filepath = "data/fake_grocery_dataset.csv"
    transactions = load_data(filepath)
    frequent_itemsets, support_data = apriori(transactions, min_support=0.05)
    rules = generate_rules(frequent_itemsets, support_data, min_confidence=0.5, min_lift=1.2)

    with open("results/apriori_results.txt", "w") as f:
        for i, level in enumerate(frequent_itemsets):
            f.write(f"\nFrequent {i+1}-itemsets:\n")
            for itemset in level:
                f.write(f"{set(itemset)}: support = {support_data[itemset]:.2f}\n")
        
        f.write("\nAssociation Rules:\n")
        for antecedent, consequent, confidence, lift in rules:
            f.write(f"{set(antecedent)} => {set(consequent)} (confidence = {confidence:.2f}), lift={lift:.2f}\n")
        
        f.write(f"Number of transactions: {len(transactions)}\n")
        f.write(f"\nItemset level sizes: {[len(level) for level in frequent_itemsets]}\n")
    
    print(f"Results saved to results/apriori_results.txt")

 