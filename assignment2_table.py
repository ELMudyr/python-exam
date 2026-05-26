import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


amino_acids = [
    'Alanine (A)',        'Arginine (R)',       'Asparagine (N)',
    'Aspartic acid (D)', 'Cysteine (C)',        'Glutamine (Q)',
    'Glutamic acid (E)', 'Glycine (G)',         'Histidine (H)',
    'Isoleucine (I)',     'Leucine (L)',         'Lysine (K)',
    'Methionine (M)',     'Phenylalanine (F)',   'Serine (S)',
    'Threonine (T)',      'Tryptophan (W)',      'Tyrosine (Y)',
    'Valine (V)',
]


table_data = [
    ['N.A.',          'N.A.',          'N.A.',                'Down (p < 0.0001)', 'N.A.',             'N.A.'          ],  # Alanine
    ['N.A.',          'N.A.',          'N.A.',                'Down (p < 0.0001)', 'N.A.',             'N.A.'          ],  # Arginine
    ['N.A.',          'N.A.',          'Down (p = 0.0162)',   'Down (p < 0.0001)', 'N.A.',             'N.A.'          ],  # Asparagine
    ['Up (p < 0.05)', 'N.A.',          'N.A.',                'N.A.',              'N.A.',             'N.A.'          ],  # Aspartic acid
    ['N.A.',          'N.A.',          'N.A.',                'N.A.',              'N.A.',             'N.A.'          ],  # Cysteine
    ['Up (p < 0.05)', 'N.A.',          'Down (p = 0.0072)',   'N.A.',              'N.A.',             'N.A.'          ],  # Glutamine
    ['Up (p < 0.05)', 'N.A.',          'N.A.',                'N.A.',              'N.A.',             'N.A.'          ],  # Glutamic acid
    ['N.A.',          'N.A.',          'N.A.',                'N.A.',              'N.A.',             'N.A.'          ],  # Glycine
    ['N.A.',          'N.A.',          'Down (p < 0.0001)',   'Down (p < 0.0001)', 'N.A.',             'N.A.'          ],  # Histidine
    ['Up (p < 0.05)', 'N.A.',          'N.A.',                'N.A.',              'Up (p = 0.0005)',  'Up (p < 0.05)' ],  # Isoleucine
    ['Up (p < 0.05)', 'N.A.',          'N.A.',                'Down (p < 0.01)',   'Up (p = 0.002)',   'N.A.'          ],  # Leucine
    ['N.A.',          'N.A.',          'Down (p = 0.0005)',   'Down (p < 0.0001)', 'N.A.',             'N.A.'          ],  # Lysine
    ['N.A.',          'N.A.',          'Down (p = 0.0056)',   'Down (p < 0.0001)', 'N.A.',             'N.A.'          ],  # Methionine
    ['Up (p < 0.05)', 'N.A.',          'N.A.',                'Down (p < 0.01)',   'N.A.',             'N.A.'          ],  # Phenylalanine
    ['N.A.',          'N.A.',          'N.A.',                'Up (p < 0.0001)',   'N.A.',             'N.A.'          ],  # Serine
    ['N.A.',          'Up (p < 0.01)', 'Down (p = 0.0385)',   'Down (p < 0.001)',  'N.A.',             'N.A.'          ],  # Threonine
    ['Up (p < 0.05)', 'Up (p < 0.01)', 'N.A.',                'Down (p < 0.0001)', 'N.A.',             'N.A.'          ],  # Tryptophan
    ['N.A.',          'N.A.',          'N.A.',                'Down (p < 0.0001)', 'N.A.',             'N.A.'          ],  # Tyrosine
    ['Up (p < 0.05)', 'N.A.',          'Down (p = 0.0009)',   'Down (p < 0.0001)', 'Up (p = 0.003)',   'N.A.'          ],  # Valine
]

col_headers = ['[30]', '[36]', '[37]', '[43]', '[45]', '[46]']

cell_text = [[aa] + row for aa, row in zip(amino_acids, table_data)]
col_labels = ['Amino Acid'] + col_headers

fig, ax = plt.subplots(figsize=(14, 10))
ax.axis('off')

tbl = ax.table(
    cellText=cell_text,
    colLabels=col_labels,
    loc='center',
    cellLoc='left',
)

tbl.auto_set_font_size(False)
tbl.set_fontsize(8.5)
tbl.auto_set_column_width(col=list(range(len(col_labels))))

for col in range(len(col_labels)):
    cell = tbl[0, col]
    cell.set_facecolor('#f0f0f0')
    cell.set_text_props(fontweight='bold')
    cell.set_edgecolor('black')

for row in range(1, len(amino_acids) + 1):
    for col in range(len(col_labels)):
        cell = tbl[row, col]
        cell.set_edgecolor('#aaaaaa')
        text = cell.get_text().get_text()
        if text.startswith('Up'):
            cell.set_facecolor('#d4edda')  
        elif text.startswith('Down'):
            cell.set_facecolor('#f8d7da')  
        else:
            cell.set_facecolor('white')

 
tbl.scale(1, 1.35)

fig.text(
    0.5, 0.97,
    'Table 1  Amino acids in pancreatic cancer.\n'
    'The difference in amino acid amounts between cancer patients and healthy individuals',
    ha='center', va='top', fontsize=9, fontstyle='italic', fontweight='bold'
)
fig.text(
    0.07, 0.02,
    'Up increase in amino acid amount,  Down decrease,  N.A. not applicable '
    '(no significant difference or not analyzed)\n'
    'p value in brackets shows significance',
    ha='left', va='bottom', fontsize=7.5, fontstyle='italic'
)

plt.tight_layout(rect=[0, 0.04, 1, 0.93])
out = r'.\table1_amino_acids.png'
plt.savefig(out, dpi=150, bbox_inches='tight')
print(f'Saved: {out}')
plt.show()
