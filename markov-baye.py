# import numpy as np
# from pgmpy.models import MarkovChain, BayesianNetwork
# from pgmpy.factors.discrete import TabularCPD, State
# from pgmpy.inference import VariableElimination
# from pgmpy.sampling import BayesianModelSampling

# def print_section(title):
#     """Helper function to print section headers"""
#     print("\n" + "=" * 70)
#     print(f"  {title}")
#     print("=" * 70)

# def markov_chain_weather_example():
#     print_section("MARKOV CHAIN: Weather Prediction")
#     model = MarkovChain()
    
#     # Add variables (states) - time steps
#     model.add_variables_from(['Day0', 'Day1', 'Day2', 'Day3'])
    
#     # Define transition model (CPD)
#     # If today is Sunny, tomorrow has 80% chance of Sunny, 20% chance of Rainy
#     # If today is Rainy, tomorrow has 40% chance of Sunny, 60% chance of Rainy
#     transition_model = {
#         'Day0': {
#             'Sunny': 0.5,  # Initial probability
#             'Rainy': 0.5
#         },
#         'Day1': {
#             ('Sunny', 'Sunny'): 0.8,
#             ('Sunny', 'Rainy'): 0.2,
#             ('Rainy', 'Sunny'): 0.4,
#             ('Rainy', 'Rainy'): 0.6
#         }
#     }
    
#     # Add edges (temporal dependencies)
#     model.add_edges_from([('Day0', 'Day1'), ('Day1', 'Day2'), ('Day2', 'Day3')])
    
#     print("\nMarkov Chain Structure:")
#     print("Day0 -> Day1 -> Day2 -> Day3")
    
#     print("\nTransition Probabilities:")
#     print("P(Tomorrow=Sunny | Today=Sunny) = 0.8")
#     print("P(Tomorrow=Rainy | Today=Sunny) = 0.2")
#     print("P(Tomorrow=Sunny | Today=Rainy) = 0.4")
#     print("P(Tomorrow=Rainy | Today=Rainy) = 0.6")
    
#     # Generate a sample sequence
#     print("\nSimulating a 4-day weather sequence:")
#     np.random.seed(42)
    
#     # Manual simulation for clarity
#     states = ['Sunny', 'Rainy']
#     current_state = np.random.choice(states)
#     sequence = [current_state]
    
#     for i in range(3):
#         if current_state == 'Sunny':
#             current_state = np.random.choice(states, p=[0.8, 0.2])
#         else:
#             current_state = np.random.choice(states, p=[0.4, 0.6])
#         sequence.append(current_state)
    
#     for i, state in enumerate(sequence):
#         print(f"  Day {i}: {state}")
    
#     # Calculate probability of a specific sequence
#     print("\nCalculating probability of sequence: [Sunny, Sunny, Rainy, Rainy]")
#     prob = 0.5 * 0.8 * 0.2 * 0.6  # P(Sunny) * P(S|S) * P(R|S) * P(R|R)
#     print(f"  P(Sunny -> Sunny -> Rainy -> Rainy) = {prob:.4f}")


# def markov_chain_text_generation():
#     print_section("MARKOV CHAIN: Text Generation (Character Level)")
    
#     text = "hello world, hello there"
    
#     # Build transition matrix
#     transitions = {}
#     for i in range(len(text) - 1):
#         current = text[i]
#         next_char = text[i + 1]
#         if current not in transitions:
#             transitions[current] = {}
#         if next_char not in transitions[current]:
#             transitions[current][next_char] = 0
#         transitions[current][next_char] += 1
    
#     # Convert counts to probabilities
#     for current in transitions:
#         total = sum(transitions[current].values())
#         for next_char in transitions[current]:
#             transitions[current][next_char] /= total
    
#     print(f"\nTraining text: '{text}'")
#     print("\nSample transition probabilities:")
#     for char in ['h', 'l', 'o', ' ']:
#         if char in transitions:
#             print(f"  After '{char}': {transitions[char]}")
    
#     # Generate text
#     print("\nGenerating text (20 characters):")
#     np.random.seed(42)
#     current = 'h'
#     generated = current
    
#     for _ in range(19):
#         if current in transitions:
#             next_chars = list(transitions[current].keys())
#             probs = list(transitions[current].values())
#             current = np.random.choice(next_chars, p=probs)
#             generated += current
#         else:
#             break
    
#     print(f"  Generated: '{generated}'")



# def bayesian_network_medical_diagnosis():
#     print_section("BAYESIAN NETWORK: Medical Diagnosis")
    
#     # Define the network structure
#     model = BayesianNetwork([
#         ('Disease', 'Test'),
#         ('Disease', 'Symptom1'),
#         ('Disease', 'Symptom2')
#     ])
    
#     print("\nNetwork Structure:")
#     print("       Disease")
#     print("      /   |   \\")
#     print("     /    |    \\")
#     print("  Test Symptom1 Symptom2")
    
#     # Define CPDs (Conditional Probability Distributions)
    
#     # Prior probability of disease
#     cpd_disease = TabularCPD(
#         variable='Disease',
#         variable_card=2,
#         values=[[0.99], [0.01]],  # 1% of population has disease
#         state_names={'Disease': ['No', 'Yes']}
#     )
    
#     # Test accuracy
#     # If disease: 95% positive, 5% false negative
#     # If no disease: 90% negative, 10% false positive
#     cpd_test = TabularCPD(
#         variable='Test',
#         variable_card=2,
#         values=[
#             [0.90, 0.05],  # Negative
#             [0.10, 0.95]   # Positive
#         ],
#         evidence=['Disease'],
#         evidence_card=[2],
#         state_names={
#             'Test': ['Negative', 'Positive'],
#             'Disease': ['No', 'Yes']
#         }
#     )
    
#     # Symptom 1 probability
#     cpd_symptom1 = TabularCPD(
#         variable='Symptom1',
#         variable_card=2,
#         values=[
#             [0.95, 0.20],  # No symptom
#             [0.05, 0.80]   # Has symptom
#         ],
#         evidence=['Disease'],
#         evidence_card=[2],
#         state_names={
#             'Symptom1': ['No', 'Yes'],
#             'Disease': ['No', 'Yes']
#         }
#     )
    
#     # Symptom 2 probability
#     cpd_symptom2 = TabularCPD(
#         variable='Symptom2',
#         variable_card=2,
#         values=[
#             [0.98, 0.30],  # No symptom
#             [0.02, 0.70]   # Has symptom
#         ],
#         evidence=['Disease'],
#         evidence_card=[2],
#         state_names={
#             'Symptom2': ['No', 'Yes'],
#             'Disease': ['No', 'Yes']
#         }
#     )
    
#     # Add CPDs to model
#     model.add_cpds(cpd_disease, cpd_test, cpd_symptom1, cpd_symptom2)
    
#     # Check if model is valid
#     assert model.check_model()
#     print("\n✓ Model structure is valid")
    
#     # Print CPDs
#     print("\nConditional Probability Tables:")
#     print("\n1. Prior probability of Disease:")
#     print(cpd_disease)
    
#     print("\n2. Test Result given Disease:")
#     print(cpd_test)
    
#     # Inference
#     inference = VariableElimination(model)
    
#     print("\n" + "-" * 70)
#     print("INFERENCE EXAMPLES")
#     print("-" * 70)
    
#     # Query 1: Probability of disease given positive test
#     print("\nQuery 1: What if the test is positive?")
#     result = inference.query(variables=['Disease'], evidence={'Test': 'Positive'})
#     print(result)
    
#     # Query 2: Probability of disease given symptoms
#     print("\nQuery 2: What if patient has both symptoms?")
#     result = inference.query(
#         variables=['Disease'],
#         evidence={'Symptom1': 'Yes', 'Symptom2': 'Yes'}
#     )
#     print(result)
    
#     # Query 3: Probability of disease given positive test AND symptoms
#     print("\nQuery 3: What if test is positive AND patient has both symptoms?")
#     result = inference.query(
#         variables=['Disease'],
#         evidence={
#             'Test': 'Positive',
#             'Symptom1': 'Yes',
#             'Symptom2': 'Yes'
#         }
#     )
#     print(result)
    
#     # Query 4: Probability of test result given symptoms but no disease info
#     print("\nQuery 4: If patient has Symptom1, what's probability of positive test?")
#     result = inference.query(
#         variables=['Test'],
#         evidence={'Symptom1': 'Yes'}
#     )
#     print(result)


# def bayesian_network_alarm_example():
#     print_section("BAYESIAN NETWORK: Alarm System")
    
#     # Define network structure
#     model = BayesianNetwork([
#         ('Burglary', 'Alarm'),
#         ('Earthquake', 'Alarm'),
#         ('Alarm', 'JohnCalls'),
#         ('Alarm', 'MaryCalls')
#     ])
    
#     print("\nNetwork Structure:")
#     print("  Burglary   Earthquake")
#     print("       \\       /")
#     print("        \\     /")
#     print("         Alarm")
#     print("        /     \\")
#     print("       /       \\")
#     print("  JohnCalls  MaryCalls")
    
#     # Define CPDs
#     cpd_burglary = TabularCPD(
#         variable='Burglary',
#         variable_card=2,
#         values=[[0.999], [0.001]],
#         state_names={'Burglary': [False, True]}
#     )
    
#     cpd_earthquake = TabularCPD(
#         variable='Earthquake',
#         variable_card=2,
#         values=[[0.998], [0.002]],
#         state_names={'Earthquake': [False, True]}
#     )
    
#     # Alarm goes off based on burglary and earthquake
#     cpd_alarm = TabularCPD(
#         variable='Alarm',
#         variable_card=2,
#         values=[
#             [0.999, 0.71, 0.06, 0.05],  # Alarm doesn't go off
#             [0.001, 0.29, 0.94, 0.95]   # Alarm goes off
#         ],
#         evidence=['Burglary', 'Earthquake'],
#         evidence_card=[2, 2],
#         state_names={
#             'Alarm': [False, True],
#             'Burglary': [False, True],
#             'Earthquake': [False, True]
#         }
#     )
    
#     # John calls if alarm goes off (but sometimes makes mistakes)
#     cpd_john = TabularCPD(
#         variable='JohnCalls',
#         variable_card=2,
#         values=[
#             [0.95, 0.10],  # John doesn't call
#             [0.05, 0.90]   # John calls
#         ],
#         evidence=['Alarm'],
#         evidence_card=[2],
#         state_names={
#             'JohnCalls': [False, True],
#             'Alarm': [False, True]
#         }
#     )
    
#     # Mary calls if alarm goes off
#     cpd_mary = TabularCPD(
#         variable='MaryCalls',
#         variable_card=2,
#         values=[
#             [0.99, 0.30],  # Mary doesn't call
#             [0.01, 0.70]   # Mary calls
#         ],
#         evidence=['Alarm'],
#         evidence_card=[2],
#         state_names={
#             'MaryCalls': [False, True],
#             'Alarm': [False, True]
#         }
#     )
    
#     # Add CPDs to model
#     model.add_cpds(cpd_burglary, cpd_earthquake, cpd_alarm, cpd_john, cpd_mary)
    
#     # Validate model
#     assert model.check_model()
#     print("\n✓ Model structure is valid")
    
#     # Inference
#     inference = VariableElimination(model)
    
#     print("\n" + "-" * 70)
#     print("INFERENCE EXAMPLES")
#     print("-" * 70)
    
#     # Query 1: Prior probability of burglary
#     print("\nQuery 1: Prior probability of burglary")
#     result = inference.query(variables=['Burglary'])
#     print(result)
    
#     # Query 2: John calls - is there a burglary?
#     print("\nQuery 2: John calls - what's the probability of burglary?")
#     result = inference.query(
#         variables=['Burglary'],
#         evidence={'JohnCalls': True}
#     )
#     print(result)
    
#     # Query 3: Both John and Mary call
#     print("\nQuery 3: Both John AND Mary call - probability of burglary?")
#     result = inference.query(
#         variables=['Burglary'],
#         evidence={'JohnCalls': True, 'MaryCalls': True}
#     )
#     print(result)
    
#     # Query 4: Earthquake explanation
#     print("\nQuery 4: Both call but there's an earthquake - prob. of burglary?")
#     result = inference.query(
#         variables=['Burglary'],
#         evidence={'JohnCalls': True, 'MaryCalls': True, 'Earthquake': True}
#     )
#     print(result)
    
#     # Query 5: Probability of alarm
#     print("\nQuery 5: Given John calls, what's probability alarm actually went off?")
#     result = inference.query(
#         variables=['Alarm'],
#         evidence={'JohnCalls': True}
#     )
#     print(result)


# def bayesian_network_sampling_demo():
#     print_section("BAYESIAN NETWORK: Sampling Demonstration")
    
#     # Use the simpler alarm model
#     model = BayesianNetwork([
#         ('Burglary', 'Alarm'),
#         ('Earthquake', 'Alarm'),
#         ('Alarm', 'JohnCalls')
#     ])
    
#     cpd_burglary = TabularCPD('Burglary', 2, [[0.999], [0.001]])
#     cpd_earthquake = TabularCPD('Earthquake', 2, [[0.998], [0.002]])
#     cpd_alarm = TabularCPD(
#         'Alarm', 2,
#         [[0.999, 0.71, 0.06, 0.05],
#          [0.001, 0.29, 0.94, 0.95]],
#         evidence=['Burglary', 'Earthquake'],
#         evidence_card=[2, 2]
#     )
#     cpd_john = TabularCPD(
#         'JohnCalls', 2,
#         [[0.95, 0.10],
#          [0.05, 0.90]],
#         evidence=['Alarm'],
#         evidence_card=[2]
#     )
    
#     model.add_cpds(cpd_burglary, cpd_earthquake, cpd_alarm, cpd_john)
    
#     # Generate samples
#     sampler = BayesianModelSampling(model)
#     samples = sampler.forward_sample(size=10, return_type='dataframe')
    
#     print("\nGenerated 10 samples from the network:")
#     print(samples)
    
#     print("\nSample statistics (from 10000 samples):")
#     large_samples = sampler.forward_sample(size=10000, return_type='dataframe')
#     print(f"Burglary occurred in {large_samples['Burglary'].sum()/100:.2f}% of samples")
#     print(f"Earthquake occurred in {large_samples['Earthquake'].sum()/100:.2f}% of samples")
#     print(f"Alarm went off in {large_samples['Alarm'].sum()/100:.2f}% of samples")
#     print(f"John called in {large_samples['JohnCalls'].sum()/100:.2f}% of samples")


# def main():
#     print("\n")
#     print("=" * 70)
#     print("  MARKOV CHAINS AND BAYESIAN NETWORKS")
#     print("  Probabilistic Graphical Models with pgmpy")
#     print("=" * 70)
    
#     markov_chain_weather_example()
#     markov_chain_text_generation()
    
#     bayesian_network_medical_diagnosis()
#     bayesian_network_alarm_example()
#     bayesian_network_sampling_demo()
    
#     print("\n" + "=" * 70)
#     print("  DEMONSTRATION COMPLETE")
#     print("=" * 70)
#     print("\nKey Takeaways:")
#     print("• Markov Chains model sequences where future depends only on present")
#     print("• Bayesian Networks model dependencies between multiple variables")
#     print("• Both use probability to reason under uncertainty")
#     print("• Inference allows us to answer questions given evidence")
#     print("=" * 70 + "\n")


# if __name__ == "__main__":
#     main()












# import numpy as np
# from pgmpy.models import MarkovChain, BayesianNetwork
# from pgmpy.factors.discrete import TabularCPD, State
# from pgmpy.inference import VariableElimination
# from pgmpy.sampling import BayesianModelSampling

# def print_section(title):
#     """Helper function to print section headers"""
#     print("\n" + "=" * 70)
#     print(f"  {title}")
#     print("=" * 70)

# def markov_chain_weather_example():
#     print_section("MARKOV CHAIN: Weather Prediction")
    
#     # Create Markov Chain with one variable 'weather' that has 2 states (Sunny=0, Rainy=1)
#     model = MarkovChain(['weather'], [2])
    
#     # Define transition probabilities as a matrix or dict
#     # State 0 = Sunny, State 1 = Rainy
#     # If today is Sunny (0), tomorrow has 80% chance of Sunny (0), 20% chance of Rainy (1)
#     # If today is Rainy (1), tomorrow has 40% chance of Sunny (0), 60% chance of Rainy (1)
    
#     # Using dict format: {current_state: {next_state: probability}}
#     transition_model = {
#         0: {0: 0.8, 1: 0.2},  # From Sunny: 80% stay Sunny, 20% go Rainy
#         1: {0: 0.4, 1: 0.6}   # From Rainy: 40% go Sunny, 60% stay Rainy
#     }
    
#     # Alternative: using numpy matrix
#     # transition_matrix = np.array([[0.8, 0.2],   # From Sunny
#     #                                [0.4, 0.6]])  # From Rainy
    
#     model.add_transition_model('weather', transition_model)
    
#     # Set initial state (optional)
#     from pgmpy.factors.discrete import State
#     model.set_start_state([State('weather', 0)])  # Start with Sunny
    
#     print("\nMarkov Chain Structure:")
#     print("Single variable 'weather' with temporal evolution")
#     print("States: 0=Sunny, 1=Rainy")
    
#     print("\nTransition Probability Matrix:")
#     print("               To: Sunny  Rainy")
#     print("From Sunny:      0.8     0.2")
#     print("From Rainy:      0.4     0.6")
    
#     print("\nIn words:")
#     print("P(Tomorrow=Sunny | Today=Sunny) = 0.8")
#     print("P(Tomorrow=Rainy | Today=Sunny) = 0.2")
#     print("P(Tomorrow=Sunny | Today=Rainy) = 0.4")
#     print("P(Tomorrow=Rainy | Today=Rainy) = 0.6")
    
#     # Generate sample sequences using the model
#     print("\nSimulating 4-day weather sequences using the model:")
#     samples = model.sample(size=5)
#     print("\nFirst 5 sample sequences:")
#     state_names = {0: 'Sunny', 1: 'Rainy'}
#     for i, row in samples.head(5).iterrows():
#         weather_code = row['weather']
#         weather_name = state_names[weather_code]
#         print(f"  Sequence {i}: {weather_name} (state {weather_code})")
    
#     # Manual simulation for better illustration
#     print("\nManual simulation showing day-by-day evolution:")
#     np.random.seed(42)
#     states = ['Sunny', 'Rainy']
#     state_codes = [0, 1]
#     current_state = 0  # Start with Sunny
#     sequence = [states[current_state]]
    
#     for day in range(3):
#         # Get transition probabilities for current state
#         if current_state == 0:  # Sunny
#             next_state = np.random.choice(state_codes, p=[0.8, 0.2])
#         else:  # Rainy
#             next_state = np.random.choice(state_codes, p=[0.4, 0.6])
        
#         sequence.append(states[next_state])
#         current_state = next_state
    
#     for day, state in enumerate(sequence):
#         print(f"  Day {day}: {state}")
    
#     # Calculate probability of a specific sequence
#     print("\nCalculating probability of sequence: [Sunny, Sunny, Rainy, Rainy]")
#     prob = 1.0 * 0.8 * 0.2 * 0.6  # Start Sunny * P(S|S) * P(R|S) * P(R|R)
#     print(f"  P(Sunny -> Sunny -> Rainy -> Rainy) = {prob:.4f}")


# def markov_chain_text_generation():
#     print_section("MARKOV CHAIN: Text Generation (Character Level)")
    
#     text = "hello world, hello there"
    
#     # Build transition matrix
#     transitions = {}
#     for i in range(len(text) - 1):
#         current = text[i]
#         next_char = text[i + 1]
#         if current not in transitions:
#             transitions[current] = {}
#         if next_char not in transitions[current]:
#             transitions[current][next_char] = 0
#         transitions[current][next_char] += 1
    
#     # Convert counts to probabilities
#     for current in transitions:
#         total = sum(transitions[current].values())
#         for next_char in transitions[current]:
#             transitions[current][next_char] /= total
    
#     print(f"\nTraining text: '{text}'")
#     print("\nSample transition probabilities:")
#     for char in ['h', 'l', 'o', ' ']:
#         if char in transitions:
#             print(f"  After '{char}': {transitions[char]}")
    
#     # Generate text
#     print("\nGenerating text (20 characters):")
#     np.random.seed(42)
#     current = 'h'
#     generated = current
    
#     for _ in range(19):
#         if current in transitions:
#             next_chars = list(transitions[current].keys())
#             probs = list(transitions[current].values())
#             current = np.random.choice(next_chars, p=probs)
#             generated += current
#         else:
#             break
    
#     print(f"  Generated: '{generated}'")



# def bayesian_network_medical_diagnosis():
#     print_section("BAYESIAN NETWORK: Medical Diagnosis")
    
#     # Define the network structure
#     model = BayesianNetwork([
#         ('Disease', 'Test'),
#         ('Disease', 'Symptom1'),
#         ('Disease', 'Symptom2')
#     ])
    
#     print("\nNetwork Structure:")
#     print("       Disease")
#     print("      /   |   \\")
#     print("     /    |    \\")
#     print("  Test Symptom1 Symptom2")
    
#     # Define CPDs (Conditional Probability Distributions)
    
#     # Prior probability of disease
#     cpd_disease = TabularCPD(
#         variable='Disease',
#         variable_card=2,
#         values=[[0.99], [0.01]],  # 1% of population has disease
#         state_names={'Disease': ['No', 'Yes']}
#     )
    
#     # Test accuracy
#     # If disease: 95% positive, 5% false negative
#     # If no disease: 90% negative, 10% false positive
#     cpd_test = TabularCPD(
#         variable='Test',
#         variable_card=2,
#         values=[
#             [0.90, 0.05],  # Negative
#             [0.10, 0.95]   # Positive
#         ],
#         evidence=['Disease'],
#         evidence_card=[2],
#         state_names={
#             'Test': ['Negative', 'Positive'],
#             'Disease': ['No', 'Yes']
#         }
#     )
    
#     # Symptom 1 probability
#     cpd_symptom1 = TabularCPD(
#         variable='Symptom1',
#         variable_card=2,
#         values=[
#             [0.95, 0.20],  # No symptom
#             [0.05, 0.80]   # Has symptom
#         ],
#         evidence=['Disease'],
#         evidence_card=[2],
#         state_names={
#             'Symptom1': ['No', 'Yes'],
#             'Disease': ['No', 'Yes']
#         }
#     )
    
#     # Symptom 2 probability
#     cpd_symptom2 = TabularCPD(
#         variable='Symptom2',
#         variable_card=2,
#         values=[
#             [0.98, 0.30],  # No symptom
#             [0.02, 0.70]   # Has symptom
#         ],
#         evidence=['Disease'],
#         evidence_card=[2],
#         state_names={
#             'Symptom2': ['No', 'Yes'],
#             'Disease': ['No', 'Yes']
#         }
#     )
    
#     # Add CPDs to model
#     model.add_cpds(cpd_disease, cpd_test, cpd_symptom1, cpd_symptom2)
    
#     # Check if model is valid
#     assert model.check_model()
#     print("\n✓ Model structure is valid")
    
#     # Print CPDs
#     print("\nConditional Probability Tables:")
#     print("\n1. Prior probability of Disease:")
#     print(cpd_disease)
    
#     print("\n2. Test Result given Disease:")
#     print(cpd_test)
    
#     # Inference
#     inference = VariableElimination(model)
    
#     print("\n" + "-" * 70)
#     print("INFERENCE EXAMPLES")
#     print("-" * 70)
    
#     # Query 1: Probability of disease given positive test
#     print("\nQuery 1: What if the test is positive?")
#     result = inference.query(variables=['Disease'], evidence={'Test': 'Positive'})
#     print(result)
    
#     # Query 2: Probability of disease given symptoms
#     print("\nQuery 2: What if patient has both symptoms?")
#     result = inference.query(
#         variables=['Disease'],
#         evidence={'Symptom1': 'Yes', 'Symptom2': 'Yes'}
#     )
#     print(result)
    
#     # Query 3: Probability of disease given positive test AND symptoms
#     print("\nQuery 3: What if test is positive AND patient has both symptoms?")
#     result = inference.query(
#         variables=['Disease'],
#         evidence={
#             'Test': 'Positive',
#             'Symptom1': 'Yes',
#             'Symptom2': 'Yes'
#         }
#     )
#     print(result)
    
#     # Query 4: Probability of test result given symptoms but no disease info
#     print("\nQuery 4: If patient has Symptom1, what's probability of positive test?")
#     result = inference.query(
#         variables=['Test'],
#         evidence={'Symptom1': 'Yes'}
#     )
#     print(result)


# def bayesian_network_alarm_example():
#     print_section("BAYESIAN NETWORK: Alarm System")
    
#     # Define network structure
#     model = BayesianNetwork([
#         ('Burglary', 'Alarm'),
#         ('Earthquake', 'Alarm'),
#         ('Alarm', 'JohnCalls'),
#         ('Alarm', 'MaryCalls')
#     ])
    
#     print("\nNetwork Structure:")
#     print("  Burglary   Earthquake")
#     print("       \\       /")
#     print("        \\     /")
#     print("         Alarm")
#     print("        /     \\")
#     print("       /       \\")
#     print("  JohnCalls  MaryCalls")
    
#     # Define CPDs
#     cpd_burglary = TabularCPD(
#         variable='Burglary',
#         variable_card=2,
#         values=[[0.999], [0.001]],
#         state_names={'Burglary': [False, True]}
#     )
    
#     cpd_earthquake = TabularCPD(
#         variable='Earthquake',
#         variable_card=2,
#         values=[[0.998], [0.002]],
#         state_names={'Earthquake': [False, True]}
#     )
    
#     # Alarm goes off based on burglary and earthquake
#     cpd_alarm = TabularCPD(
#         variable='Alarm',
#         variable_card=2,
#         values=[
#             [0.999, 0.71, 0.06, 0.05],  # Alarm doesn't go off
#             [0.001, 0.29, 0.94, 0.95]   # Alarm goes off
#         ],
#         evidence=['Burglary', 'Earthquake'],
#         evidence_card=[2, 2],
#         state_names={
#             'Alarm': [False, True],
#             'Burglary': [False, True],
#             'Earthquake': [False, True]
#         }
#     )
    
#     # John calls if alarm goes off (but sometimes makes mistakes)
#     cpd_john = TabularCPD(
#         variable='JohnCalls',
#         variable_card=2,
#         values=[
#             [0.95, 0.10],  # John doesn't call
#             [0.05, 0.90]   # John calls
#         ],
#         evidence=['Alarm'],
#         evidence_card=[2],
#         state_names={
#             'JohnCalls': [False, True],
#             'Alarm': [False, True]
#         }
#     )
    
#     # Mary calls if alarm goes off
#     cpd_mary = TabularCPD(
#         variable='MaryCalls',
#         variable_card=2,
#         values=[
#             [0.99, 0.30],  # Mary doesn't call
#             [0.01, 0.70]   # Mary calls
#         ],
#         evidence=['Alarm'],
#         evidence_card=[2],
#         state_names={
#             'MaryCalls': [False, True],
#             'Alarm': [False, True]
#         }
#     )
    
#     # Add CPDs to model
#     model.add_cpds(cpd_burglary, cpd_earthquake, cpd_alarm, cpd_john, cpd_mary)
    
#     # Validate model
#     assert model.check_model()
#     print("\n✓ Model structure is valid")
    
#     # Inference
#     inference = VariableElimination(model)
    
#     print("\n" + "-" * 70)
#     print("INFERENCE EXAMPLES")
#     print("-" * 70)
    
#     # Query 1: Prior probability of burglary
#     print("\nQuery 1: Prior probability of burglary")
#     result = inference.query(variables=['Burglary'])
#     print(result)
    
#     # Query 2: John calls - is there a burglary?
#     print("\nQuery 2: John calls - what's the probability of burglary?")
#     result = inference.query(
#         variables=['Burglary'],
#         evidence={'JohnCalls': True}
#     )
#     print(result)
    
#     # Query 3: Both John and Mary call
#     print("\nQuery 3: Both John AND Mary call - probability of burglary?")
#     result = inference.query(
#         variables=['Burglary'],
#         evidence={'JohnCalls': True, 'MaryCalls': True}
#     )
#     print(result)
    
#     # Query 4: Earthquake explanation
#     print("\nQuery 4: Both call but there's an earthquake - prob. of burglary?")
#     result = inference.query(
#         variables=['Burglary'],
#         evidence={'JohnCalls': True, 'MaryCalls': True, 'Earthquake': True}
#     )
#     print(result)
    
#     # Query 5: Probability of alarm
#     print("\nQuery 5: Given John calls, what's probability alarm actually went off?")
#     result = inference.query(
#         variables=['Alarm'],
#         evidence={'JohnCalls': True}
#     )
#     print(result)


# def bayesian_network_sampling_demo():
#     print_section("BAYESIAN NETWORK: Sampling Demonstration")
    
#     # Use the simpler alarm model
#     model = BayesianNetwork([
#         ('Burglary', 'Alarm'),
#         ('Earthquake', 'Alarm'),
#         ('Alarm', 'JohnCalls')
#     ])
    
#     cpd_burglary = TabularCPD('Burglary', 2, [[0.999], [0.001]])
#     cpd_earthquake = TabularCPD('Earthquake', 2, [[0.998], [0.002]])
#     cpd_alarm = TabularCPD(
#         'Alarm', 2,
#         [[0.999, 0.71, 0.06, 0.05],
#          [0.001, 0.29, 0.94, 0.95]],
#         evidence=['Burglary', 'Earthquake'],
#         evidence_card=[2, 2]
#     )
#     cpd_john = TabularCPD(
#         'JohnCalls', 2,
#         [[0.95, 0.10],
#          [0.05, 0.90]],
#         evidence=['Alarm'],
#         evidence_card=[2]
#     )
    
#     model.add_cpds(cpd_burglary, cpd_earthquake, cpd_alarm, cpd_john)
    
#     # Generate samples
#     sampler = BayesianModelSampling(model)
#     samples = sampler.forward_sample(size=10, return_type='dataframe')
    
#     print("\nGenerated 10 samples from the network:")
#     print(samples)
    
#     print("\nSample statistics (from 10000 samples):")
#     large_samples = sampler.forward_sample(size=10000, return_type='dataframe')
#     print(f"Burglary occurred in {large_samples['Burglary'].sum()/100:.2f}% of samples")
#     print(f"Earthquake occurred in {large_samples['Earthquake'].sum()/100:.2f}% of samples")
#     print(f"Alarm went off in {large_samples['Alarm'].sum()/100:.2f}% of samples")
#     print(f"John called in {large_samples['JohnCalls'].sum()/100:.2f}% of samples")


# def main():
#     print("\n")
#     print("=" * 70)
#     print("  MARKOV CHAINS AND BAYESIAN NETWORKS")
#     print("  Probabilistic Graphical Models with pgmpy")
#     print("=" * 70)
    
#     markov_chain_weather_example()
#     markov_chain_text_generation()
    
#     bayesian_network_medical_diagnosis()
#     bayesian_network_alarm_example()
#     bayesian_network_sampling_demo()
    
#     print("\n" + "=" * 70)
#     print("  DEMONSTRATION COMPLETE")
#     print("=" * 70)
#     print("\nKey Takeaways:")
#     print("• Markov Chains model sequences where future depends only on present")
#     print("• Bayesian Networks model dependencies between multiple variables")
#     print("• Both use probability to reason under uncertainty")
#     print("• Inference allows us to answer questions given evidence")
#     print("=" * 70 + "\n")


# if __name__ == "__main__":
#     main()




import numpy as np
import warnings
from pgmpy.models import MarkovChain, BayesianNetwork
from pgmpy.factors.discrete import TabularCPD, State
from pgmpy.inference import VariableElimination
from pgmpy.sampling import BayesianModelSampling

# Suppress NumPy deprecation warnings from pgmpy
warnings.filterwarnings('ignore', category=DeprecationWarning)

def print_section(title):
    """Helper function to print section headers"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def markov_chain_weather_example():
    print_section("MARKOV CHAIN: Weather Prediction")
    
    # Create Markov Chain with one variable 'weather' that has 2 states (Sunny=0, Rainy=1)
    model = MarkovChain(['weather'], [2])
    
    # Define transition probabilities as a matrix or dict
    # State 0 = Sunny, State 1 = Rainy
    # If today is Sunny (0), tomorrow has 80% chance of Sunny (0), 20% chance of Rainy (1)
    # If today is Rainy (1), tomorrow has 40% chance of Sunny (0), 60% chance of Rainy (1)
    
    # Using dict format: {current_state: {next_state: probability}}
    transition_model = {
        0: {0: 0.8, 1: 0.2},  # From Sunny: 80% stay Sunny, 20% go Rainy
        1: {0: 0.4, 1: 0.6}   # From Rainy: 40% go Sunny, 60% stay Rainy
    }
    
    # Alternative: using numpy matrix
    # transition_matrix = np.array([[0.8, 0.2],   # From Sunny
    #                                [0.4, 0.6]])  # From Rainy
    
    model.add_transition_model('weather', transition_model)
    
    # Set initial state (optional)
    from pgmpy.factors.discrete import State
    model.set_start_state([State('weather', 0)])  # Start with Sunny
    
    print("\nMarkov Chain Structure:")
    print("Single variable 'weather' with temporal evolution")
    print("States: 0=Sunny, 1=Rainy")
    
    print("\nTransition Probability Matrix:")
    print("               To: Sunny  Rainy")
    print("From Sunny:      0.8     0.2")
    print("From Rainy:      0.4     0.6")
    
    print("\nIn words:")
    print("P(Tomorrow=Sunny | Today=Sunny) = 0.8")
    print("P(Tomorrow=Rainy | Today=Sunny) = 0.2")
    print("P(Tomorrow=Sunny | Today=Rainy) = 0.4")
    print("P(Tomorrow=Rainy | Today=Rainy) = 0.6")
    
    # Generate sample sequences using the model
    print("\nSimulating 4-day weather sequences using the model:")
    samples = model.sample(size=5)
    print("\nFirst 5 sample sequences:")
    state_names = {0: 'Sunny', 1: 'Rainy'}
    for i, row in samples.head(5).iterrows():
        weather_code = row['weather']
        weather_name = state_names[weather_code]
        print(f"  Sequence {i}: {weather_name} (state {weather_code})")
    
    # Manual simulation for better illustration
    print("\nManual simulation showing day-by-day evolution:")
    np.random.seed(42)
    states = ['Sunny', 'Rainy']
    state_codes = [0, 1]
    current_state = 0  # Start with Sunny
    sequence = [states[current_state]]
    
    for day in range(3):
        # Get transition probabilities for current state
        if current_state == 0:  # Sunny
            next_state = np.random.choice(state_codes, p=[0.8, 0.2])
        else:  # Rainy
            next_state = np.random.choice(state_codes, p=[0.4, 0.6])
        
        sequence.append(states[next_state])
        current_state = next_state
    
    for day, state in enumerate(sequence):
        print(f"  Day {day}: {state}")
    
    # Calculate probability of a specific sequence
    print("\nCalculating probability of sequence: [Sunny, Sunny, Rainy, Rainy]")
    prob = 1.0 * 0.8 * 0.2 * 0.6  # Start Sunny * P(S|S) * P(R|S) * P(R|R)
    print(f"  P(Sunny -> Sunny -> Rainy -> Rainy) = {prob:.4f}")


def markov_chain_text_generation():
    print_section("MARKOV CHAIN: Text Generation (Character Level)")
    
    text = "hello world, hello there"
    
    # Build transition matrix
    transitions = {}
    for i in range(len(text) - 1):
        current = text[i]
        next_char = text[i + 1]
        if current not in transitions:
            transitions[current] = {}
        if next_char not in transitions[current]:
            transitions[current][next_char] = 0
        transitions[current][next_char] += 1
    
    # Convert counts to probabilities
    for current in transitions:
        total = sum(transitions[current].values())
        for next_char in transitions[current]:
            transitions[current][next_char] /= total
    
    print(f"\nTraining text: '{text}'")
    print("\nSample transition probabilities:")
    for char in ['h', 'l', 'o', ' ']:
        if char in transitions:
            print(f"  After '{char}': {transitions[char]}")
    
    # Generate text
    print("\nGenerating text (20 characters):")
    np.random.seed(42)
    current = 'h'
    generated = current
    
    for _ in range(19):
        if current in transitions:
            next_chars = list(transitions[current].keys())
            probs = list(transitions[current].values())
            current = np.random.choice(next_chars, p=probs)
            generated += current
        else:
            break
    
    print(f"  Generated: '{generated}'")



def bayesian_network_medical_diagnosis():
    print_section("BAYESIAN NETWORK: Medical Diagnosis")
    
    # Define the network structure
    model = BayesianNetwork([
        ('Disease', 'Test'),
        ('Disease', 'Symptom1'),
        ('Disease', 'Symptom2')
    ])
    
    print("\nNetwork Structure:")
    print("       Disease")
    print("      /   |   \\")
    print("     /    |    \\")
    print("  Test Symptom1 Symptom2")
    
    # Define CPDs (Conditional Probability Distributions)
    
    # Prior probability of disease
    cpd_disease = TabularCPD(
        variable='Disease',
        variable_card=2,
        values=[[0.99], [0.01]],  # 1% of population has disease
        state_names={'Disease': ['No', 'Yes']}
    )
    
    # Test accuracy
    # If disease: 95% positive, 5% false negative
    # If no disease: 90% negative, 10% false positive
    cpd_test = TabularCPD(
        variable='Test',
        variable_card=2,
        values=[
            [0.90, 0.05],  # Negative
            [0.10, 0.95]   # Positive
        ],
        evidence=['Disease'],
        evidence_card=[2],
        state_names={
            'Test': ['Negative', 'Positive'],
            'Disease': ['No', 'Yes']
        }
    )
    
    # Symptom 1 probability
    cpd_symptom1 = TabularCPD(
        variable='Symptom1',
        variable_card=2,
        values=[
            [0.95, 0.20],  # No symptom
            [0.05, 0.80]   # Has symptom
        ],
        evidence=['Disease'],
        evidence_card=[2],
        state_names={
            'Symptom1': ['No', 'Yes'],
            'Disease': ['No', 'Yes']
        }
    )
    
    # Symptom 2 probability
    cpd_symptom2 = TabularCPD(
        variable='Symptom2',
        variable_card=2,
        values=[
            [0.98, 0.30],  # No symptom
            [0.02, 0.70]   # Has symptom
        ],
        evidence=['Disease'],
        evidence_card=[2],
        state_names={
            'Symptom2': ['No', 'Yes'],
            'Disease': ['No', 'Yes']
        }
    )
    
    # Add CPDs to model
    model.add_cpds(cpd_disease, cpd_test, cpd_symptom1, cpd_symptom2)
    
    # Check if model is valid
    assert model.check_model()
    print("\n✓ Model structure is valid")
    
    # Print CPDs
    print("\nConditional Probability Tables:")
    print("\n1. Prior probability of Disease:")
    print(cpd_disease)
    
    print("\n2. Test Result given Disease:")
    print(cpd_test)
    
    # Inference
    inference = VariableElimination(model)
    
    print("\n" + "-" * 70)
    print("INFERENCE EXAMPLES")
    print("-" * 70)
    
    # Query 1: Probability of disease given positive test
    print("\nQuery 1: What if the test is positive?")
    result = inference.query(variables=['Disease'], evidence={'Test': 'Positive'})
    print(result)
    
    # Query 2: Probability of disease given symptoms
    print("\nQuery 2: What if patient has both symptoms?")
    result = inference.query(
        variables=['Disease'],
        evidence={'Symptom1': 'Yes', 'Symptom2': 'Yes'}
    )
    print(result)
    
    # Query 3: Probability of disease given positive test AND symptoms
    print("\nQuery 3: What if test is positive AND patient has both symptoms?")
    result = inference.query(
        variables=['Disease'],
        evidence={
            'Test': 'Positive',
            'Symptom1': 'Yes',
            'Symptom2': 'Yes'
        }
    )
    print(result)
    
    # Query 4: Probability of test result given symptoms but no disease info
    print("\nQuery 4: If patient has Symptom1, what's probability of positive test?")
    result = inference.query(
        variables=['Test'],
        evidence={'Symptom1': 'Yes'}
    )
    print(result)


def bayesian_network_alarm_example():
    print_section("BAYESIAN NETWORK: Alarm System")
    
    # Define network structure
    model = BayesianNetwork([
        ('Burglary', 'Alarm'),
        ('Earthquake', 'Alarm'),
        ('Alarm', 'JohnCalls'),
        ('Alarm', 'MaryCalls')
    ])
    
    print("\nNetwork Structure:")
    print("  Burglary   Earthquake")
    print("       \\       /")
    print("        \\     /")
    print("         Alarm")
    print("        /     \\")
    print("       /       \\")
    print("  JohnCalls  MaryCalls")
    
    # Define CPDs
    cpd_burglary = TabularCPD(
        variable='Burglary',
        variable_card=2,
        values=[[0.999], [0.001]],
        state_names={'Burglary': [False, True]}
    )
    
    cpd_earthquake = TabularCPD(
        variable='Earthquake',
        variable_card=2,
        values=[[0.998], [0.002]],
        state_names={'Earthquake': [False, True]}
    )
    
    # Alarm goes off based on burglary and earthquake
    cpd_alarm = TabularCPD(
        variable='Alarm',
        variable_card=2,
        values=[
            [0.999, 0.71, 0.06, 0.05],  # Alarm doesn't go off
            [0.001, 0.29, 0.94, 0.95]   # Alarm goes off
        ],
        evidence=['Burglary', 'Earthquake'],
        evidence_card=[2, 2],
        state_names={
            'Alarm': [False, True],
            'Burglary': [False, True],
            'Earthquake': [False, True]
        }
    )
    
    # John calls if alarm goes off (but sometimes makes mistakes)
    cpd_john = TabularCPD(
        variable='JohnCalls',
        variable_card=2,
        values=[
            [0.95, 0.10],  # John doesn't call
            [0.05, 0.90]   # John calls
        ],
        evidence=['Alarm'],
        evidence_card=[2],
        state_names={
            'JohnCalls': [False, True],
            'Alarm': [False, True]
        }
    )
    
    # Mary calls if alarm goes off
    cpd_mary = TabularCPD(
        variable='MaryCalls',
        variable_card=2,
        values=[
            [0.99, 0.30],  # Mary doesn't call
            [0.01, 0.70]   # Mary calls
        ],
        evidence=['Alarm'],
        evidence_card=[2],
        state_names={
            'MaryCalls': [False, True],
            'Alarm': [False, True]
        }
    )
    
    # Add CPDs to model
    model.add_cpds(cpd_burglary, cpd_earthquake, cpd_alarm, cpd_john, cpd_mary)
    
    # Validate model
    assert model.check_model()
    print("\n✓ Model structure is valid")
    
    # Inference
    inference = VariableElimination(model)
    
    print("\n" + "-" * 70)
    print("INFERENCE EXAMPLES")
    print("-" * 70)
    
    # Query 1: Prior probability of burglary
    print("\nQuery 1: Prior probability of burglary")
    result = inference.query(variables=['Burglary'])
    print(result)
    
    # Query 2: John calls - is there a burglary?
    print("\nQuery 2: John calls - what's the probability of burglary?")
    result = inference.query(
        variables=['Burglary'],
        evidence={'JohnCalls': True}
    )
    print(result)
    
    # Query 3: Both John and Mary call
    print("\nQuery 3: Both John AND Mary call - probability of burglary?")
    result = inference.query(
        variables=['Burglary'],
        evidence={'JohnCalls': True, 'MaryCalls': True}
    )
    print(result)
    
    # Query 4: Earthquake explanation
    print("\nQuery 4: Both call but there's an earthquake - prob. of burglary?")
    result = inference.query(
        variables=['Burglary'],
        evidence={'JohnCalls': True, 'MaryCalls': True, 'Earthquake': True}
    )
    print(result)
    
    # Query 5: Probability of alarm
    print("\nQuery 5: Given John calls, what's probability alarm actually went off?")
    result = inference.query(
        variables=['Alarm'],
        evidence={'JohnCalls': True}
    )
    print(result)


def bayesian_network_sampling_demo():
    print_section("BAYESIAN NETWORK: Sampling Demonstration")
    
    # Use the simpler alarm model
    model = BayesianNetwork([
        ('Burglary', 'Alarm'),
        ('Earthquake', 'Alarm'),
        ('Alarm', 'JohnCalls')
    ])
    
    cpd_burglary = TabularCPD('Burglary', 2, [[0.999], [0.001]])
    cpd_earthquake = TabularCPD('Earthquake', 2, [[0.998], [0.002]])
    cpd_alarm = TabularCPD(
        'Alarm', 2,
        [[0.999, 0.71, 0.06, 0.05],
         [0.001, 0.29, 0.94, 0.95]],
        evidence=['Burglary', 'Earthquake'],
        evidence_card=[2, 2]
    )
    cpd_john = TabularCPD(
        'JohnCalls', 2,
        [[0.95, 0.10],
         [0.05, 0.90]],
        evidence=['Alarm'],
        evidence_card=[2]
    )
    
    model.add_cpds(cpd_burglary, cpd_earthquake, cpd_alarm, cpd_john)
    
    # Generate samples
    sampler = BayesianModelSampling(model)
    samples = sampler.forward_sample(size=10)
    
    print("\nGenerated 10 samples from the network:")
    print(samples)
    
    print("\nSample statistics (from 10000 samples):")
    large_samples = sampler.forward_sample(size=10000)
    print(f"Burglary occurred in {large_samples['Burglary'].sum()/100:.2f}% of samples")
    print(f"Earthquake occurred in {large_samples['Earthquake'].sum()/100:.2f}% of samples")
    print(f"Alarm went off in {large_samples['Alarm'].sum()/100:.2f}% of samples")
    print(f"John called in {large_samples['JohnCalls'].sum()/100:.2f}% of samples")


def main():
    print("\n")
    print("=" * 70)
    print("  MARKOV CHAINS AND BAYESIAN NETWORKS")
    print("  Probabilistic Graphical Models with pgmpy")
    print("=" * 70)
    
    markov_chain_weather_example()
    markov_chain_text_generation()
    
    bayesian_network_medical_diagnosis()
    bayesian_network_alarm_example()
    bayesian_network_sampling_demo()
    
    print("\n" + "=" * 70)
    print("  DEMONSTRATION COMPLETE")
    print("=" * 70)
    print("\nKey Takeaways:")
    print("• Markov Chains model sequences where future depends only on present")
    print("• Bayesian Networks model dependencies between multiple variables")
    print("• Both use probability to reason under uncertainty")
    print("• Inference allows us to answer questions given evidence")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()