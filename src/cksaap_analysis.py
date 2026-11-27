# Transcribed from Appendix 8.8, printed pp. 50–51, Ghosh (2024).
# Illustrative historical code; limitations are documented in docs/source_notes.md.

from itertools import product

def calculate_cksaap(sequence, k):
    amino_acids = 'ABCDEFGHIKLMNPQRSTUVWXYZ'
    pairs = [''.join(pair) for pair in product(amino_acids, repeat=2)]

    cksaap_counts = {pair: 0 for pair in pairs}

    for i in range(len(sequence) - k - 1):
        pair = sequence[i] + sequence[i + k + 1]
        cksaap_counts[pair] += 1

    total_pairs = sum(cksaap_counts.values())
    cksaap_composition = {pair: count / total_pairs for pair, count in cksaap_counts.items()}

    return cksaap_composition

def calculate_all_cksaap_combinations(sequences, k):
    all_cksaap = []

    for sequence in sequences:
        cksaap = calculate_cksaap(sequence, k)
        all_cksaap.append(cksaap)

    return all_cksaap

def calculate_average_cksaap(all_cksaap):
    # Initialize the sum of CKSAAP values
    sum_cksaap = {pair: 0 for pair in all_cksaap[0]}

    # Calculate the sum of CKSAAP values across all sequences
    for cksaap in all_cksaap:
        for pair, value in cksaap.items():
            sum_cksaap[pair] += value

    # Calculate the average CKSAAP values, handling zero division
    total_sequences = len(all_cksaap)
    average_cksaap = {pair: sum_value / total_sequences if total_sequences != 0 else 0 for pair, sum_value in sum_cksaap.items()}

    return average_cksaap

# Example Usage:
protein_sequences = ["GLWSKIKEVGKEAAKAAAKAAGKAALGAVSEAV",
"YVPLPNVPQPGRRPFPTFPGQGPFNPKIKWPQGY",
"DGVKLCDVPSGTWSGHCGSSSKCSQQCKDREHFAYGGACHYQFPSVKCFCKRQC",
"NLCERASLTWTGNCGNTGHCDTQCRNWESAKHGACHKRGNWKCFCYFDC",
"VFIDILDKVENAIHNAAQVGIGFAKPFEKLINPK", "GNNRPVYIPQPRPPHPRI",
"GNNRPVYIPQPRPPHPRL", "RLCRIVVIRVCR",
"RFRPPIRRPPIRPPFYPPFRPPIRPPIFPPIRPPFRPPLGPFP"]
k_value = 2

# Filter out empty sequences
non_empty_sequences = [sequence for sequence in protein_sequences if len(sequence) > k_value + 1]

result = calculate_all_cksaap_combinations(non_empty_sequences, k_value)
average_cksaap_values = calculate_average_cksaap(result)

# Display the result
print("Average CKSAAP values across all sequences:\n", average_cksaap_values)
