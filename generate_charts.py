"""
Generate charts and table images for transaction analysis
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle
import numpy as np

# Transaction data
deployment = {
    'hash': '0xe69dc73115b20eac07d3799a2aa2affd0deae12de0e7339b51b558b42b69b1c4',
    'gas_fee': 0.00236008,
    'type': 'Contract Deployment'
}

registrations = [
    {'hash': '0x1e73b0a2a2dc9e4a9972e6285adfa3827416dc888418e03b85d1b11bccf3a4ce', 'gas': 0.00012354, 'block': 10064710},
    {'hash': '0xb25f33276737617f2951c3ab0aecb9587d00224e084c46210722229c88d20f1b', 'gas': 0.00010748, 'block': 10064716},
    {'hash': '0xebbe3dd65bbab3178b1f5bd43c0f9e334dffe8c047aeebc8181594ad95da7328', 'gas': 0.00012235, 'block': 10064731},
    {'hash': '0x1d48d2f9dcee11932b99641b9bd8d2bb08f34625521c465ab8886878e10285ac', 'gas': 0.00010199, 'block': 10064765}
]

verifications = [
    {'hash': '0x9f8c3bb4ff315b67f04fa7d4637d38296c2b8a057faccfe70968502cb38a7b34', 'gas': 0.00003749, 'block': 10064713},
    {'hash': '0x4e48e138a2a6c283b59f90b7250029b5bdf5cef344d6494c4936d2d27a078c17', 'gas': 0.00003973, 'block': 10064718},
    {'hash': '0x48e138a2a6c283b59f90b7250029b5bdf5cef344d6494c4936d2d27a078c17', 'gas': 0.00003978, 'block': 10064762},
    {'hash': '0xeeae6072d2f513bd540e61e8d60b3a5b203d60b57a07cbaf703d7e4de24fe82f', 'gas': 0.00003942, 'block': 10064766},
    {'hash': '0x87de0313366888c1e33cb46d5ec7f10e933fe420daa8bdf6250c1a4e3b5f689b', 'gas': 0.00003598, 'block': 10064767}
]

failed = {
    'hash': '0x3f44598226ebb2d90e7b0cbb10e2c33055cf56af8883069e2e7607e6251f3c23',
    'gas': 0.00002548,
    'block': 10064693
}

# Calculate totals
total_registration_gas = sum(r['gas'] for r in registrations)
total_verification_gas = sum(v['gas'] for v in verifications)
total_gas = deployment['gas_fee'] + total_registration_gas + total_verification_gas + failed['gas']

# 1. Create Transaction Table Image
def create_transaction_table():
    fig, ax = plt.subplots(figsize=(16, 10))
    ax.axis('tight')
    ax.axis('off')
    
    # Table data
    table_data = []
    headers = ['Transaction Hash', 'Type', 'Method', 'Block', 'Gas Fee (SepoliaETH)', 'Status']
    
    # Deployment
    table_data.append([
        deployment['hash'][:20] + '...',
        'Contract Creation',
        'Constructor',
        '10064607',
        f"{deployment['gas_fee']:.8f}",
        'Success'
    ])
    
    # Registrations
    for reg in registrations:
        table_data.append([
            reg['hash'][:20] + '...',
            'Contract Call',
            'registerFirmware',
            str(reg['block']),
            f"{reg['gas']:.8f}",
            'Success'
        ])
    
    # Verifications
    for ver in verifications:
        table_data.append([
            ver['hash'][:20] + '...',
            'Contract Call',
            'verifyFirmwareTx',
            str(ver['block']),
            f"{ver['gas']:.8f}",
            'Success'
        ])
    
    # Failed
    table_data.append([
        failed['hash'][:20] + '...',
        'Contract Call',
        '0xc7e3e73d',
        str(failed['block']),
        f"{failed['gas']:.8f}",
        'Failed'
    ])
    
    table = ax.table(cellText=table_data, colLabels=headers, cellLoc='center', loc='center')
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1, 2)
    
    # Style header
    for i in range(len(headers)):
        table[(0, i)].set_facecolor('#4CAF50')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    # Style rows
    for i in range(1, len(table_data) + 1):
        if i == len(table_data):  # Failed transaction
            for j in range(len(headers)):
                table[(i, j)].set_facecolor('#ffcccc')
        else:
            for j in range(len(headers)):
                if i % 2 == 0:
                    table[(i, j)].set_facecolor('#f0f0f0')
    
    plt.title('FirmwareRegistry Contract Transaction History', fontsize=16, fontweight='bold', pad=20)
    plt.savefig('transaction_table.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Created: transaction_table.png")
    plt.close()

# 2. Create Bar Chart for Gas Costs
def create_gas_cost_bar_chart():
    fig, ax = plt.subplots(figsize=(12, 8))
    
    categories = ['Deployment', 'Registration\n(Avg)', 'Verification\n(Avg)', 'Failed']
    avg_registration = total_registration_gas / len(registrations)
    avg_verification = total_verification_gas / len(verifications)
    values = [deployment['gas_fee'], avg_registration, avg_verification, failed['gas']]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    
    bars = ax.bar(categories, values, color=colors, edgecolor='black', linewidth=1.5)
    
    # Add value labels on bars
    for bar, value in zip(bars, values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{value:.8f}',
                ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    ax.set_ylabel('Gas Fee (SepoliaETH)', fontsize=12, fontweight='bold')
    ax.set_xlabel('Operation Type', fontsize=12, fontweight='bold')
    ax.set_title('Gas Cost Comparison by Operation Type', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    plt.savefig('gas_cost_bar_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Created: gas_cost_bar_chart.png")
    plt.close()

# 3. Create Pie Chart for Gas Distribution
def create_gas_distribution_pie_chart():
    fig, ax = plt.subplots(figsize=(10, 10))
    
    labels = ['Contract Deployment', 'Registration Operations', 'Verification Operations', 'Failed Transaction']
    sizes = [deployment['gas_fee'], total_registration_gas, total_verification_gas, failed['gas']]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    explode = (0.1, 0, 0, 0)  # Explode deployment slice
    
    wedges, texts, autotexts = ax.pie(sizes, explode=explode, labels=labels, colors=colors,
                                       autopct='%1.1f%%', shadow=True, startangle=90,
                                       textprops={'fontsize': 11, 'fontweight': 'bold'})
    
    # Format percentage text
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(12)
    
    ax.set_title('Gas Cost Distribution by Operation Type', fontsize=14, fontweight='bold', pad=20)
    
    # Add legend with values
    legend_labels = [f'{label}: {size:.8f} SepoliaETH' for label, size in zip(labels, sizes)]
    ax.legend(wedges, legend_labels, title="Gas Costs", loc="center left", bbox_to_anchor=(1, 0, 0.5, 1))
    
    plt.tight_layout()
    plt.savefig('gas_distribution_pie_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Created: gas_distribution_pie_chart.png")
    plt.close()

# 4. Create Detailed Bar Chart (Individual Transactions)
def create_detailed_transaction_chart():
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Prepare data
    all_txns = []
    all_labels = []
    all_colors = []
    
    # Deployment
    all_txns.append(deployment['gas_fee'])
    all_labels.append('Deployment\n(0xe69d...)')
    all_colors.append('#FF6B6B')
    
    # Registrations
    for i, reg in enumerate(registrations):
        all_txns.append(reg['gas'])
        all_labels.append(f'Reg {i+1}\n({reg["hash"][:6]}...)')
        all_colors.append('#4ECDC4')
    
    # Verifications
    for i, ver in enumerate(verifications):
        all_txns.append(ver['gas'])
        all_labels.append(f'Ver {i+1}\n({ver["hash"][:6]}...)')
        all_colors.append('#45B7D1')
    
    # Failed
    all_txns.append(failed['gas'])
    all_labels.append('Failed\n(0x3f44...)')
    all_colors.append('#FFA07A')
    
    x_pos = np.arange(len(all_labels))
    bars = ax.bar(x_pos, all_txns, color=all_colors, edgecolor='black', linewidth=1)
    
    # Add value labels
    for bar, value in zip(bars, all_txns):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{value:.6f}',
                ha='center', va='bottom', fontsize=8, rotation=90)
    
    ax.set_ylabel('Gas Fee (SepoliaETH)', fontsize=12, fontweight='bold')
    ax.set_xlabel('Transaction', fontsize=12, fontweight='bold')
    ax.set_title('Individual Transaction Gas Costs', fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(x_pos)
    ax.set_xticklabels(all_labels, rotation=45, ha='right', fontsize=9)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)
    
    # Add legend
    legend_elements = [
        mpatches.Patch(facecolor='#FF6B6B', label='Deployment'),
        mpatches.Patch(facecolor='#4ECDC4', label='Registration'),
        mpatches.Patch(facecolor='#45B7D1', label='Verification'),
        mpatches.Patch(facecolor='#FFA07A', label='Failed')
    ]
    ax.legend(handles=legend_elements, loc='upper right')
    
    plt.tight_layout()
    plt.savefig('detailed_transaction_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Created: detailed_transaction_chart.png")
    plt.close()

if __name__ == '__main__':
    print("Generating charts and tables...")
    print("=" * 50)
    
    create_transaction_table()
    create_gas_cost_bar_chart()
    create_gas_distribution_pie_chart()
    create_detailed_transaction_chart()
    
    print("=" * 50)
    print("All charts generated successfully!")
    print("\nGenerated files:")
    print("  - transaction_table.png")
    print("  - gas_cost_bar_chart.png")
    print("  - gas_distribution_pie_chart.png")
    print("  - detailed_transaction_chart.png")
