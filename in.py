import pandas as pd
import matplotlib.pyplot as plt

# Define the data
data = {
    "Authors": [
        "V. Jeyanthi & S. Kanimozhi",
        "Purnima & Pooja Singh",
        "Priyanka Thakur & Neha Thakur",
        "Ben Lugtenberg & Faina Kamilova",
        "Kenneth, O. C., et al.",
        "Not specified"
    ],
    "Journal Name": [
        "Journal of Pure and Applied Microbiology",
        "Asian Journal of Advances in Agricultural Research",
        "International Journal of Plant & Soil Science",
        "Annual Review of Microbiology",
        "American Journal of Agricultural and Biological Sciences",
        "PubMed"
    ],
    "Title": [
        "Plant Growth Promoting Rhizobacteria (PGPR) – Prospective and Mechanisms: A Review",
        "PGPR: Their Potential as Biofertilizer and Biopesticide Agents: A Review",
        "Role and Importance of PGPR in Modern Day Agriculture by Improving Soil Rhizosphere: Review",
        "Plant-Growth-Promoting Rhizobacteria",
        "PGPR: A Novel Agent for Sustainable Food Production",
        "Plant growth-promoting yeasts (PGPY) in sustainable agriculture: a review"
    ],
    "Year": [2018, 2023, 2023, 2009, 2019, 2022],
    "Objectives": [
        "To elucidate mechanisms by which PGPR promote sustainable agriculture.",
        "To explore PGPR as biofertilizers and biopesticides enhancing productivity.",
        "To highlight PGPR's role in improving soil health and plant growth.",
        "To review PGPR functions and plant growth promotion mechanisms.",
        "To promote understanding of PGPR in sustainable food production.",
        "To analyze PGPY traits and use in sustainable agriculture."
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Plot the table
fig, ax = plt.subplots(figsize=(20, 8))
ax.axis('off')
table = ax.table(cellText=df.values, colLabels=df.columns, cellLoc='left', loc='center')
table.auto_set_font_size(False)
table.set_fontsize(8)
table.scale(1.2, 2.0)

# Save the image to desktop
image_path = r"C:\Users\H P\OneDrive\Desktop\Literature_Survey_Table_Image.png"
plt.savefig(image_path, bbox_inches='tight', dpi=300)
print(f"Image saved at: {image_path}")
