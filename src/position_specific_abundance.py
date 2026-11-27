# Transcribed from Appendix 8.9, printed pp. 51–52, Ghosh (2024).
# The historical amino_acid_pairs.txt input is unavailable.

# Define the input file name
input_file = 'amino_acid_pairs.txt'

# Define the amino acid residue of interest
target_amino_acid = 'A'

# Create a dictionary to store the frequencies of amino acid pairs starting with the target amino acid
pair_frequencies = {}

# Read the input file
with open(input_file, 'r') as file:
    # Iterate through each line in the file
    for line in file:
        # Split the line to extract the amino acid pair and its frequency
        pair, frequency = line.strip().split('\t')
        # Check if the amino acid pair starts with the target amino acid
        if pair[0] == target_amino_acid:
            # Update the dictionary with the frequency
            pair_frequencies[pair] = float(frequency)

# Calculate the total frequency of pairs starting with the target amino acid
total_frequency = sum(pair_frequencies.values())

# Print the frequencies of amino acid pairs starting with the target amino acid
print(f"Frequencies of amino acid pairs starting with '{target_amino_acid}':")
for pair, frequency in pair_frequencies.items():
    print(f"{pair}: {frequency / total_frequency:.6f}")
