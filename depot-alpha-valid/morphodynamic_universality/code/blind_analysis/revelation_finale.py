import pandas as pd
import numpy as np

def reveal_key_constants():
    """Révèle l'identité réelle des constantes du sous-ensemble scaling"""
    
    print("🔓 RÉVÉLATION DES CONSTANTES CLÉS")
    print("=" * 50)
    
    # Chargement des résultats précédents
    key_constants = pd.read_csv("key_constants_scaling.csv")
    
    # MAPPING D'ANONYMISATION (secrètement conservé)
    anonymization_map = {
        'PAR_6450': 'feigenbaum_alpha',
        'INV_2899': 'lorenz_dimension', 
        'CRT_6592': 'percolation3d_df',
        'EXP_8392': 'xy3d_nu',
        'CST_8513': 'ising3d_delta',
        'SYM_1206': 'orthogonal_beta',
        'INV_7736': 'wigner_dyson_2',
        'TOP_4104': 'lorenz_dimension',
        'INV_6056': 'percolation3d_tau',
        'INV_3731': 'feigenbaum_alpha',
        'TOP_8555': 'sierpinski_dimension',
        'EXP_5426': 'heisenberg3d_gamma',
        'CRT_8721': 'percolation3d_nu',
        'INV_9110': 'kt_temperature',
        'TOP_6892': 'cantor_dimension',
        'CST_1878': 'ising3d_gamma',
        'PAR_6116': 'feigenbaum_delta',
        'PAR_8629': 'choptuik_gamma',
        'CRT_1466': 'percolation3d_betap',
        'PAR_2585': 'feigenbaum_delta',
        'PAR_2757': 'choptuik_gamma',
        'SYM_4556': 'symplectic_beta'
    }
    
    # Révélation des identités
    revealed_constants = []
    
    for _, row in key_constants.iterrows():
        anon_id = row['anonymous_id']
        true_name = anonymization_map.get(anon_id, "INCONNU")
        
        revealed_constants.append({
            'anonymous_id': anon_id,
            'true_name': true_name,
            'value': row['true_value'],
            'distance_to_alpha': row['distance_to_alpha'],
            'contribution': row['contribution']
        })
    
    # Création du DataFrame révélé
    revealed_df = pd.DataFrame(revealed_constants)
    revealed_df = revealed_df.sort_values('distance_to_alpha')
    
    return revealed_df

def analyze_physical_categories(revealed_df):
    """Analyse par catégories physiques des constantes révélées"""
    
    print("\n🔬 ANALYSE PAR CATÉGORIES PHYSIQUES")
    print("-" * 45)
    
    # Classification manuelle par domaine physique
    domain_mapping = {
        'feigenbaum_alpha': 'Chaos',
        'feigenbaum_delta': 'Chaos', 
        'lorenz_dimension': 'Attracteurs',
        'percolation3d_df': 'Percolation',
        'percolation3d_tau': 'Percolation',
        'percolation3d_nu': 'Percolation',
        'percolation3d_betap': 'Percolation',
        'xy3d_nu': 'Critique',
        'ising3d_delta': 'Critique',
        'ising3d_gamma': 'Critique',
        'heisenberg3d_gamma': 'Critique',
        'orthogonal_beta': 'Symétrie',
        'wigner_dyson_2': 'Symétrie',
        'symplectic_beta': 'Symétrie',
        'sierpinski_dimension': 'Fractale',
        'cantor_dimension': 'Fractale',
        'kt_temperature': 'KT',
        'choptuik_gamma': 'Gravitation'
    }
    
    revealed_df['domain'] = revealed_df['true_name'].map(domain_mapping)
    
    # Analyse par domaine
    domain_analysis = revealed_df.groupby('domain').agg({
        'value': ['count', 'mean', 'std'],
        'distance_to_alpha': 'mean'
    }).round(4)
    
    print("📊 Distribution par domaine physique:")
    print(domain_analysis)
    
    # Constantes les plus proches de α_dyn
    closest_constants = revealed_df[revealed_df['distance_to_alpha'] < 0.1]
    
    print(f"\n🎯 CONSTANTES TRÈS PROCHE DE α_dyn (distance < 0.1):")
    for _, const in closest_constants.iterrows():
        print(f"   • {const['true_name']}: {const['value']:.4f} "
              f"(distance: {const['distance_to_alpha']:.4f})")
    
    return revealed_df

# Exécution principale
if __name__ == "__main__":
    # Révélation
    revealed_df = reveal_key_constants()
    
    print("🔍 CONSTANTES CLÉS RÉVÉLÉES:")
    print("=" * 40)
    for i, row in revealed_df.iterrows():
        print(f"{i+1:2d}. {row['true_name']:25s} = {row['value']:.4f} "
              f"(dist: {row['distance_to_alpha']:.4f})")
    
    # Analyse approfondie
    detailed_analysis = analyze_physical_categories(revealed_df)
    
    # Sauvegarde finale
    detailed_analysis.to_csv("revealed_key_constants.csv", index=False)
    print(f"\n💾 Révélation sauvegardée: revealed_key_constants.csv")