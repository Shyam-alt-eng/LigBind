import os
import uuid
from rdkit import Chem
from rdkit.Chem import AllChem

def smiles_to_ligand(smiles):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise Exception("Invalid SMILES")

    # Add hydrogens
    mol = Chem.AddHs(mol)

    # Generate 3D conformer
    if AllChem.EmbedMolecule(mol, randomSeed=42) != 0:
        raise Exception("3D embedding failed")

    AllChem.MMFFOptimizeMolecule(mol)

    # Ensure ligands folder exists
    os.makedirs("ligands", exist_ok=True)

    # Create unique filenames
    uid = str(uuid.uuid4())
    pdb_path = f"ligands/{uid}.pdb"
    pdbqt_path = f"ligands/{uid}.pdbqt"

    # Save PDB
    Chem.MolToPDBFile(mol, pdb_path)

    # Convert PDB → PDBQT using OpenBabel
    import subprocess
    result = subprocess.run(
        ["obabel", pdb_path, "-O", pdbqt_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    if result.returncode != 0:
        raise Exception("OpenBabel conversion failed: " + result.stderr)

    return {"pdb": pdb_path, "pdbqt": pdbqt_path}
