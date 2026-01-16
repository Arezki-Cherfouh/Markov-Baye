from pgmpy.models import BayesianModel
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

def main():
    # Define Bayesian Network structure
    # Marriage depends on these traits
    model = BayesianModel([
        ("Muslim", "Marriage"),
        ("SWE_AI", "Marriage"),
        ("Athletic", "Marriage"),
        ("Smart_Knowledge", "Marriage"),
        ("Beauty", "Marriage")
    ])

    # PRIOR PROBABILITIES (rough real-world estimates)
    # Each variable is binary: 0 = no, 1 = yes
    cpd_muslim = TabularCPD("Muslim", 2, [[0.2], [0.8]])        # 80% of population Muslim
    cpd_swe_ai = TabularCPD("SWE_AI", 2, [[0.9], [0.1]])        # 10% women in SWE/AI
    cpd_athletic = TabularCPD("Athletic", 2, [[0.5], [0.5]])    # 50% athletic
    cpd_smart = TabularCPD("Smart_Knowledge", 2, [[0.4], [0.6]])# 60% smart/general knowledge
    cpd_beauty = TabularCPD("Beauty", 2, [[0.5], [0.5]])        # 50% considered attractive

    # PRIORITY WEIGHTS (your preferences)
    # 1 = highest priority, lower numbers = lower priority
    priorities = {
        "Muslim": 1.0,
        "SWE_AI": 1.0,
        "Athletic": 0.8,
        "Smart_Knowledge": 0.8,
        "Beauty": 0.5
    }

    # AUTOMATICLY COMPUTE MARRIAGE CPD
    # We'll generate P(Marriage=1 | traits) based on sum of priorities for traits present
    def marriage_prob(muslim, swe_ai, athletic, smart, beauty):
        # Sum the priorities for traits that are 1
        score = (muslim*priorities["Muslim"] +
                 swe_ai*priorities["SWE_AI"] +
                 athletic*priorities["Athletic"] +
                 smart*priorities["Smart_Knowledge"] +
                 beauty*priorities["Beauty"])
        max_score = sum(priorities.values())  # maximum possible score
        return score / max_score  # normalized probability between 0 and 1
    # Generate values for all combinations of parent traits
    values_marriage = [[], []]  # first row = P(Marriage=0), second row = P(Marriage=1)
    print(f"{'Muslim':>6} {'SWE_AI':>6} {'Athletic':>8} {'Smart':>6} {'Beauty':>6} {'P(Marriage)':>12}")
    print("-"*50)
    # There are 5 parents, each 0 or 1 → 2^5 = 32 combinations
    for muslim in [0,1]:
        for swe_ai in [0,1]:
            for athletic in [0,1]:
                for smart in [0,1]:
                    for beauty in [0,1]:
                        p = marriage_prob(muslim, swe_ai, athletic, smart, beauty)
                        values_marriage[1].append(p)        # Marriage=1
                        values_marriage[0].append(1-p)      # Marriage=0 (complement)
                        print(f"{muslim:>6} {swe_ai:>6} {athletic:>8} {smart:>6} {beauty:>6} {p:>12}")

    cpd_marriage = TabularCPD(
        "Marriage", 2, 
        values_marriage,
        evidence=["Muslim", "SWE_AI", "Athletic", "Smart_Knowledge", "Beauty"],
        evidence_card=[2,2,2,2,2]
    )
    model.add_cpds(cpd_muslim, cpd_swe_ai, cpd_athletic, cpd_smart, cpd_beauty, cpd_marriage)
    assert model.check_model()
    infer = VariableElimination(model)
    q = infer.query(
        variables=["Marriage"],
        evidence={
            "Muslim": 1,
            "SWE_AI": 1,
            "Athletic": 1,
            "Smart_Knowledge": 1,
            "Beauty": 1
        }
    )
    print("Posterior probability of getting married given your preferences:")
    # print(q["Marriage"])
    print(q)

if __name__ == "__main__":
    main()






# from pomegranate import BayesianNetwork, DiscreteDistribution, ConditionalProbabilityTable, Node

# def main():
#     # PRIOR PROBABILITIES
#     dist_muslim = DiscreteDistribution({0: 0.2, 1: 0.8})
#     dist_swe_ai = DiscreteDistribution({0: 0.9, 1: 0.1})
#     dist_athletic = DiscreteDistribution({0: 0.5, 1: 0.5})
#     dist_smart = DiscreteDistribution({0: 0.4, 1: 0.6})
#     dist_beauty = DiscreteDistribution({0: 0.5, 1: 0.5})

#     priorities = {
#         "Muslim": 1.0,
#         "SWE_AI": 1.0,
#         "Athletic": 0.8,
#         "Smart_Knowledge": 0.8,
#         "Beauty": 0.5
#     }

#     # Generate all combinations for Marriage CPD
#     cpt_marriage = []
#     print(f"{'Muslim':>6} {'SWE_AI':>6} {'Athletic':>8} {'Smart':>6} {'Beauty':>6} {'P(Marriage)':>12}")
#     print("-"*50)
#     for muslim in [0,1]:
#         for swe_ai in [0,1]:
#             for athletic in [0,1]:
#                 for smart in [0,1]:
#                     for beauty in [0,1]:
#                         score = (muslim*priorities["Muslim"] +
#                                  swe_ai*priorities["SWE_AI"] +
#                                  athletic*priorities["Athletic"] +
#                                  smart*priorities["Smart_Knowledge"] +
#                                  beauty*priorities["Beauty"])
#                         max_score = sum(priorities.values())
#                         p = score / max_score
#                         print(f"{muslim:>6} {swe_ai:>6} {athletic:>8} {smart:>6} {beauty:>6} {p:>12}")
#                         cpt_marriage.append([muslim, swe_ai, athletic, smart, beauty, 0, 1-p])
#                         cpt_marriage.append([muslim, swe_ai, athletic, smart, beauty, 1, p])

#     # Conditional Probability Table
#     cpt = ConditionalProbabilityTable(
#         cpt_marriage,
#         [dist_muslim, dist_swe_ai, dist_athletic, dist_smart, dist_beauty]
#     )

#     # Create Nodes
#     n_muslim = Node(dist_muslim, name="Muslim")
#     n_swe_ai = Node(dist_swe_ai, name="SWE_AI")
#     n_athletic = Node(dist_athletic, name="Athletic")
#     n_smart = Node(dist_smart, name="Smart_Knowledge")
#     n_beauty = Node(dist_beauty, name="Beauty")
#     n_marriage = Node(cpt, name="Marriage")

#     # Build Bayesian Network
#     model = BayesianNetwork("Marriage Prediction")
#     model.add_nodes(n_muslim, n_swe_ai, n_athletic, n_smart, n_beauty, n_marriage)
#     model.add_edge(n_muslim, n_marriage)
#     model.add_edge(n_swe_ai, n_marriage)
#     model.add_edge(n_athletic, n_marriage)
#     model.add_edge(n_smart, n_marriage)
#     model.add_edge(n_beauty, n_marriage)
#     model.bake()

#     # Query posterior probability
#     beliefs = model.predict_proba({
#         "Muslim": 1,
#         "SWE_AI": 1,
#         "Athletic": 1,
#         "Smart_Knowledge": 1,
#         "Beauty": 1
#     })

#     print("\nPosterior probability of getting married given your preferences:")
#     for node, belief in zip(model.states, beliefs):
#         if node.name == "Marriage":
#             print(f"Marriage=0: {belief.parameters[0][0]:.4f}, Marriage=1: {belief.parameters[0][1]:.4f}")

# if __name__ == "__main__":
#     main()










# from pgmpy.models import BayesianModel
# from pgmpy.factors.discrete import TabularCPD
# from pgmpy.inference import VariableElimination

# def main():
#     model = BayesianModel([
#         ("Muslim", "Marriage"),
#         ("SWE_AI", "Marriage"),
#         ("Athletic", "Marriage"),
#         ("Smart_Knowledge", "Marriage"),
#         ("Beauty", "Marriage")
#     ])
#     cpd_muslim = TabularCPD(
#         variable="Muslim",
#         variable_card=2,
#         values=[[0.8], [0.2]]
#     )
#     cpd_swe_ai = TabularCPD(
#         variable="SWE_AI",
#         variable_card=2,
#         values=[[0.9], [0.1]]
#     )
#     cpd_athletic = TabularCPD(
#         variable="Athletic",
#         variable_card=2,
#         values=[[0.5], [0.5]]
#     )
#     cpd_smart = TabularCPD(
#         variable="Smart_Knowledge",
#         variable_card=2,
#         values=[[0.4], [0.6]]
#     )
#     cpd_beauty = TabularCPD(
#         variable="Beauty",
#         variable_card=2,
#         values=[[0.5], [0.5]]
#     )
#     cpd_marriage = TabularCPD(
#         variable="Marriage",
#         variable_card=2,
#         values=[
#             [
#                 0.99, 0.95, 0.97, 0.96,
#                 0.90, 0.85, 0.88, 0.80,
#                 0.85, 0.80, 0.82, 0.77,
#                 0.75, 0.70, 0.72, 0.65,
#                 0.60, 0.55, 0.58, 0.50,
#                 0.55, 0.50, 0.52, 0.45,
#                 0.40, 0.35, 0.38, 0.30,
#                 0.25, 0.20, 0.22, 0.15
#             ],
#             [
#                 0.01, 0.05, 0.03, 0.04,
#                 0.10, 0.15, 0.12, 0.20,
#                 0.15, 0.20, 0.18, 0.23,
#                 0.25, 0.30, 0.28, 0.35,
#                 0.40, 0.45, 0.42, 0.50,
#                 0.45, 0.50, 0.48, 0.55,
#                 0.60, 0.65, 0.62, 0.70,
#                 0.75, 0.80, 0.78, 0.85
#             ]
#         ],
#         evidence=["Muslim", "SWE_AI", "Athletic", "Smart_Knowledge", "Beauty"],
#         evidence_card=[2, 2, 2, 2, 2]
#     )
#     model.add_cpds(
#         cpd_muslim,
#         cpd_swe_ai,
#         cpd_athletic,
#         cpd_smart,
#         cpd_beauty,
#         cpd_marriage
#     )
#     assert model.check_model()
#     infer = VariableElimination(model)
#     q = infer.query(
#         variables=["Marriage"],
#         evidence={
#             "Muslim": 1,
#             "SWE_AI": 1,
#             "Athletic": 1,
#             "Smart_Knowledge": 1,
#             "Beauty": 1
#         }
#     )

#     print("Posterior probability of getting married given preferences:")
#     print(q["Marriage"])
# if __name__ == "__main__":
#     main()
